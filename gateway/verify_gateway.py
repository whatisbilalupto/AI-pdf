"""Verification Gateway implementing VERIFY -> TRUST -> LLM INGEST for PDF/A-3 /AF documents.

Security features (v2.1 PQC hardening):
  - Defaults to post-quantum FIPS 204 ML-DSA-65 (also supports ML-DSA-44, ML-DSA-87)
  - Treats Ed25519 as deprecated legacy verify-only per NIST Dec 30, 2026 PQC transition
    timelines (rejected by default unless --allow-legacy-ed25519 is passed)
  - Enforces strict RFC 8785 JSON Canonicalization Scheme (JCS) on integrity-record.json
  - Verifies detached signature BEFORE trusting any digests or payloads
  - Pure-Python whole-PDF byte-stream sealing (seals 100% of PDF bytes outside the
    uncompressed integrity-record.json and integrity-record.sig streams), closing
    visual overlay spoofing and incremental-update attacks without spawning a JVM
  - Enforces schema version negotiation and required consumer capabilities
  - Strips YAML frontmatter post-verification to emit minimal-token payload_for_llm
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from pypdf import PdfReader

try:
    from cryptography.hazmat.primitives.asymmetric.mldsa import (
        MLDSA44PublicKey,
        MLDSA65PublicKey,
        MLDSA87PublicKey,
    )

    HAS_MLDSA = True
except ImportError:  # pragma: no cover - older cryptography builds without FIPS 204 ML-DSA
    MLDSA44PublicKey = None  # type: ignore[assignment,misc]
    MLDSA65PublicKey = None  # type: ignore[assignment,misc]
    MLDSA87PublicKey = None  # type: ignore[assignment,misc]
    HAS_MLDSA = False


REQUIRED_AF_FILES = {
    "canonical-ai.md": "/Alternative",
    "integrity-record.json": "/Data",
    "integrity-record.sig": "/Data",
    "negotiation-manifest.json": "/Data",
}

SUPPORTED_SEALING_MODE = "whole-pdf-byterange-v1"
DEFAULT_SIGNATURE_ALGORITHM = "ML-DSA-65"

SIGNATURE_ALGORITHMS: Dict[str, Tuple[int, Optional[type]]] = {
    "ML-DSA-44": (2420, MLDSA44PublicKey),
    "ML-DSA-65": (3309, MLDSA65PublicKey),
    "ML-DSA-87": (4627, MLDSA87PublicKey),
    "Ed25519": (64, Ed25519PublicKey),
}
ALLOWED_SIGNATURE_LENGTHS: Set[int] = {spec[0] for spec in SIGNATURE_ALGORITHMS.values()}
_SUPPORTED_PUBLIC_KEY_TYPES: Tuple[type, ...] = tuple(
    cls for _, cls in SIGNATURE_ALGORITHMS.values() if cls is not None
)


class TrustDecision(str, Enum):
    TRUSTED = "TRUSTED"
    REJECTED = "REJECTED"
    TRUST_REVOKED = "TRUST_REVOKED"
    CONTROLLED_FALLBACK = "CONTROLLED_FALLBACK"


@dataclass
class VerificationResult:
    status: TrustDecision
    reason: str
    canonical_markdown: Optional[str] = None
    payload_for_llm: Optional[str] = None
    integrity_record: Optional[Dict[str, Any]] = None
    negotiation_manifest: Optional[Dict[str, Any]] = None
    doc_id: Optional[str] = None
    key_id: Optional[str] = None
    latency_ms: float = 0.0


def _encode_jcs_string(s: str) -> str:
    out: List[str] = ['"']
    for ch in s:
        code = ord(ch)
        if ch == '"':
            out.append('\\"')
        elif ch == '\\':
            out.append('\\\\')
        elif ch == '\b':
            out.append('\\b')
        elif ch == '\f':
            out.append('\\f')
        elif ch == '\n':
            out.append('\\n')
        elif ch == '\r':
            out.append('\\r')
        elif ch == '\t':
            out.append('\\t')
        elif code < 0x20:
            out.append(f"\\u{code:04x}")
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def rfc8785_canonicalize(value: Any) -> str:
    """Strict RFC 8785 JSON Canonicalization Scheme (JCS) serializer matching Java output."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        if value != value or value in (float("inf"), float("-inf")):
            raise ValueError("RFC 8785 forbids NaN/Infinity")
        if value == 0.0:
            return "0"
        if value.is_integer() and abs(value) < 9e15:
            return str(int(value))
        if 1e-6 <= abs(value) < 1e21:
            d = Decimal(str(value)).normalize()
            s = format(d, "f")
            if "." in s:
                s = s.rstrip("0").rstrip(".")
            return s
        return json.dumps(value)
    if isinstance(value, str):
        return _encode_jcs_string(value)
    if isinstance(value, dict):
        # RFC 8785 Section 3.2.3: sort object keys by UTF-16 code units
        sorted_items = sorted(value.items(), key=lambda kv: str(kv[0]).encode("utf-16-be"))
        parts = [f"{_encode_jcs_string(str(k))}:{rfc8785_canonicalize(v)}" for k, v in sorted_items]
        return "{" + ",".join(parts) + "}"
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(rfc8785_canonicalize(item) for item in value) + "]"
    return _encode_jcs_string(str(value))


class VerificationGateway:
    """Strict VERIFY -> TRUST -> LLM INGEST gateway for pdf-ai-trust PDF/A-3 documents."""

    def __init__(
        self,
        trusted_public_key_path: Optional[Path | str] = None,
        trusted_public_key_pem: Optional[str] = None,
        trusted_public_key_url: Optional[str] = None,
        allow_insecure_local: bool = False,
        allow_legacy_ed25519: bool = False,
        keys_dir: Optional[Path | str] = None,
        supported_versions: Optional[Set[str]] = None,
        capabilities: Optional[Set[str]] = None,
        jar_path: Optional[Path | str] = None,
        java_bin: Optional[Path | str] = None,
    ) -> None:
        self.repo_root = Path(__file__).resolve().parent.parent
        self.keys_dir = Path(keys_dir) if keys_dir else (self.repo_root / "keys")
        self.trusted_public_key_path = Path(trusted_public_key_path) if trusted_public_key_path else None
        self.trusted_public_key_pem = trusted_public_key_pem
        self.trusted_public_key_url = trusted_public_key_url
        self.allow_insecure_local = allow_insecure_local
        self.allow_legacy_ed25519 = allow_legacy_ed25519
        self.supported_versions = set(supported_versions) if supported_versions is not None else {"1.0.0"}
        self.capabilities = (
            set(capabilities)
            if capabilities is not None
            else {"gfm_tables", "bound_captions", "semantic_footnotes"}
        )
        self.jar_path = self._resolve_jar(jar_path)
        self.java_bin = self._resolve_java(java_bin)

    def _resolve_jar(self, jar_path: Optional[Path | str]) -> Path:
        if jar_path:
            return Path(jar_path)
        candidates = [
            self.repo_root / "plugins" / "io.github.whatisbilalupto.pdf-ai-trust" / "lib" / "pdf-ai-trust-embedder.jar",
            self.repo_root / ".tools" / "dita-ot" / "plugins" / "io.github.whatisbilalupto.pdf-ai-trust" / "lib" / "pdf-ai-trust-embedder.jar",
        ]
        for cand in candidates:
            if cand.is_file():
                return cand
        return candidates[0]

    def _resolve_java(self, java_bin: Optional[Path | str]) -> str:
        if java_bin:
            return str(java_bin)
        for name in ("java.exe", "java"):
            local_java = self.repo_root / ".tools" / "jdk" / "bin" / name
            if local_java.is_file():
                return str(local_java)
        found = shutil.which("java")
        return found if found else "java"

    @staticmethod
    def sha256_hex(data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()

    @staticmethod
    def _fetch_public_key_from_url(url: str, allow_insecure_local: bool = False, timeout: float = 10.0) -> str:
        parsed = urlparse(url)
        scheme = (parsed.scheme or "").lower()
        hostname = (parsed.hostname or "").lower()
        if scheme == "https":
            pass
        elif scheme == "http" and allow_insecure_local and hostname in ("127.0.0.1", "localhost", "::1"):
            pass
        else:
            raise ValueError(
                f"Refusing insecure or unsupported public key URL '{url}'. "
                "Only https:// URLs are allowed (use --allow-insecure-local for localhost/127.0.0.1)."
            )

        class _NoRedirectHandler(HTTPRedirectHandler):
            def redirect_request(self, req: Request, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> None:
                raise ValueError(f"HTTP redirects are disallowed for --public-key-url (redirected to '{newurl}')")

        max_bytes = 65536
        opener = build_opener(_NoRedirectHandler())
        req = Request(url, headers={"Accept": "application/x-pem-file, text/plain;q=0.9"})
        with opener.open(req, timeout=timeout) as resp:
            raw = resp.read(max_bytes + 1)
        if len(raw) > max_bytes:
            raise ValueError(f"Public key response from '{url}' exceeds {max_bytes} byte limit")
        return raw.decode("utf-8")

    def _load_trusted_public_keys(self) -> Dict[str, Any]:
        """Load pinned ML-DSA / legacy Ed25519 public keys indexed by SHA-256(SPKI DER) key_id."""
        trusted: Dict[str, Any] = {}

        def _add_pem(pem_text: str) -> None:
            if "-----BEGIN PUBLIC KEY-----" not in pem_text:
                return
            key = serialization.load_pem_public_key(pem_text.encode("utf-8"))
            if isinstance(key, _SUPPORTED_PUBLIC_KEY_TYPES):
                spki = key.public_bytes(
                    encoding=serialization.Encoding.DER,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo,
                )
                trusted[self.sha256_hex(spki)] = key

        if self.trusted_public_key_pem:
            _add_pem(self.trusted_public_key_pem)

        if self.trusted_public_key_path and self.trusted_public_key_path.is_file():
            _add_pem(self.trusted_public_key_path.read_text(encoding="utf-8"))

        if self.trusted_public_key_url:
            _add_pem(self._fetch_public_key_from_url(self.trusted_public_key_url, self.allow_insecure_local))

        explicit_pin = bool(
            self.trusted_public_key_pem or self.trusted_public_key_path or self.trusted_public_key_url
        )
        if not explicit_pin:
            env_pub = os.environ.get("AI_TRUST_PUBLIC_KEY", "").strip()
            if env_pub:
                if "-----BEGIN PUBLIC KEY-----" in env_pub:
                    _add_pem(env_pub)
                elif Path(env_pub).is_file():
                    _add_pem(Path(env_pub).read_text(encoding="utf-8"))

            if not trusted and self.keys_dir.is_dir():
                for pem_file in sorted(self.keys_dir.glob("*.pem")):
                    text = pem_file.read_text(encoding="utf-8", errors="ignore")
                    if "-----BEGIN PUBLIC KEY-----" in text:
                        _add_pem(text)

        return trusted

    @classmethod
    def extract_associated_files(
        cls, pdf_path: Path
    ) -> Tuple[Dict[str, Tuple[bytes, str, str]], Dict[str, Tuple[int, int]], bytes]:
        """Extract PDF/A-3 /AF Associated Files and resolve authoritative stream byte spans via xref.

        Returns:
          (extracted_files, stream_spans, raw_pdf_bytes)
          where extracted_files maps filename -> (bytes, mime, af_relationship)
          and stream_spans maps integrity artifact filename -> (body_start, body_end)
          strictly via /Catalog -> /AF -> xref object offsets (no raw-byte search).
        """
        raw_pdf = pdf_path.read_bytes()
        reader = PdfReader(str(pdf_path))
        catalog = reader.trailer["/Root"].get_object()
        if "/AF" not in catalog:
            raise ValueError("Missing PDF/A-3 /AF array in Document Catalog")

        af_entries = catalog["/AF"].get_object()
        extracted: Dict[str, Tuple[bytes, str, str]] = {}
        stream_spans: Dict[str, Tuple[int, int]] = {}
        for ref in af_entries:
            fs = ref.get_object()
            name = str(fs.get("/UF") or fs.get("/F") or "")
            af_rel = str(fs.get("/AFRelationship") or "")
            ef_dict = fs.get("/EF")
            if not name or ef_dict is None:
                continue
            if name in extracted:
                raise ValueError(f"Duplicate /AF entry detected for '{name}' (possible shadow attack)")
            ef_obj = ef_dict.get_object()
            f_ref = ef_obj.get("/F")
            uf_ref = ef_obj.get("/UF")
            if f_ref is not None and uf_ref is not None:
                if (getattr(f_ref, "idnum", None), getattr(f_ref, "generation", 0)) != (
                    getattr(uf_ref, "idnum", None),
                    getattr(uf_ref, "generation", 0),
                ):
                    raise ValueError(f"/EF /F and /UF indirect references diverge for '{name}'")
            stream_ref = uf_ref or f_ref
            if stream_ref is None:
                continue
            stream = stream_ref.get_object()
            mime = str(stream.get("/Subtype") or "")
            data = stream.get_data()
            extracted[name] = (data, mime, af_rel)

            if name in ("integrity-record.json", "integrity-record.sig"):
                if stream.get("/Filter") is not None:
                    raise ValueError(f"{name} stream must be uncompressed for byte-range sealing")
                span = cls._resolve_indirect_stream_span(reader, raw_pdf, stream_ref, data, name)
                stream_spans[name] = span

        return extracted, stream_spans, raw_pdf

    @staticmethod
    def _resolve_indirect_stream_span(
        reader: PdfReader,
        raw_pdf: bytes,
        stream_ref: Any,
        expected_data: bytes,
        label: str,
    ) -> Tuple[int, int]:
        """Resolve exact raw byte interval [start, end) of an indirect PDF stream via xref table."""
        idnum = getattr(stream_ref, "idnum", None)
        gen = getattr(stream_ref, "generation", 0)
        if idnum is None:
            raise ValueError(f"{label} is not an indirect PDF object")

        xref_gen = reader.xref.get(gen)
        if not xref_gen or idnum not in xref_gen:
            raise ValueError(f"{label} object {idnum} {gen} not found in authoritative PDF xref table")
        obj_off = int(xref_gen[idnum])
        if obj_off < 0 or obj_off >= len(raw_pdf):
            raise ValueError(f"{label} invalid xref byte offset {obj_off}")

        header_slice = raw_pdf[obj_off : min(len(raw_pdf), obj_off + 64)]
        if not re.match(rf"\s*{idnum}\s+{gen}\s+obj\b".encode("ascii"), header_slice):
            raise ValueError(f"{label} xref offset {obj_off} does not point to object header '{idnum} {gen} obj'")

        endobj_rel = raw_pdf.find(b"endobj", obj_off)
        if endobj_rel < 0:
            raise ValueError(f"{label} missing closing endobj token after offset {obj_off}")
        obj_window = raw_pdf[obj_off:endobj_rel]

        # Locate the stream keyword strictly AFTER closing dictionary '>>' inside this indirect object
        m_stream = re.search(rb">>\s*stream(?:\r\n|\n)", obj_window)
        if not m_stream:
            raise ValueError(f"{label} missing '>> stream' delimiter inside object {idnum} {gen}")

        # Parse raw /Length directly from object dictionary slice (pypdf strips /Length on StreamObject)
        dict_slice = obj_window[: m_stream.start()]
        m_len = re.search(rb"/Length\s+(\d+)\b", dict_slice)
        declared_len = int(m_len.group(1)) if m_len else None
        if declared_len is None or declared_len != len(expected_data):
            raise ValueError(
                f"{label} /Length ({declared_len}) does not match decoded byte length ({len(expected_data)})"
            )

        body_start = obj_off + m_stream.end()
        body_end = body_start + declared_len
        if body_end > endobj_rel:
            raise ValueError(f"{label} stream length exceeds object boundary")

        if raw_pdf[body_start:body_end] != expected_data:
            raise ValueError(f"{label} raw PDF stream slice does not match decoded stream data")

        suffix = raw_pdf[body_end : min(len(raw_pdf), body_end + 16)]
        if not (suffix.startswith(b"\r\nendstream") or suffix.startswith(b"\nendstream") or suffix.startswith(b"endstream")):
            raise ValueError(f"{label} missing closing endstream delimiter at offset {body_end}")

        return body_start, body_end

    @classmethod
    def compute_whole_pdf_sealed_hash(
        cls,
        raw_pdf: bytes,
        rec_span: Tuple[int, int],
        sig_span: Tuple[int, int],
    ) -> str:
        """Hash 100% of PDF bytes outside the two xref-resolved excluded stream intervals [a0, a1), [b0, b1)."""
        spans = sorted([rec_span, sig_span])
        (a_start, a_end), (b_start, b_end) = spans[0], spans[1]
        if a_start < 0 or a_end > b_start or b_end > len(raw_pdf):
            raise ValueError(f"Invalid excluded integrity stream byte ranges: {spans}")

        hasher = hashlib.sha256()
        hasher.update(raw_pdf[:a_start])
        hasher.update(raw_pdf[a_end:b_start])
        hasher.update(raw_pdf[b_end:])
        return hasher.hexdigest()

    def compute_legacy_visible_text_hash(self, pdf_path: Path) -> str:
        """Legacy benchmark helper: invoke JVM PDFTextStripper visible-text hash."""
        if not self.jar_path.is_file():
            raise FileNotFoundError(f"Embedder JAR not found at {self.jar_path}")
        proc = subprocess.run(
            [self.java_bin, "-jar", str(self.jar_path), "--visible-hash", str(pdf_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        return proc.stdout.strip()

    def verify(self, pdf_path: Path | str) -> VerificationResult:
        t0 = time.perf_counter()
        path = Path(pdf_path)

        def _finish(res: VerificationResult) -> VerificationResult:
            res.latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return res

        if not path.is_file():
            return _finish(VerificationResult(TrustDecision.REJECTED, f"PDF file not found: {path}"))

        # Stage 1: Extract PDF/A-3 /AF Associated Files & resolve xref byte spans
        try:
            af_files, stream_spans, raw_pdf = self.extract_associated_files(path)
        except Exception as exc:
            return _finish(VerificationResult(TrustDecision.REJECTED, f"Associated Files extraction error: {exc}"))

        for req_name, req_rel in REQUIRED_AF_FILES.items():
            if req_name not in af_files:
                return _finish(VerificationResult(TrustDecision.REJECTED, f"Missing /AF entry: {req_name}"))
            _, _, actual_rel = af_files[req_name]
            if actual_rel != req_rel:
                return _finish(
                    VerificationResult(
                        TrustDecision.REJECTED,
                        f"Invalid /AFRelationship for {req_name}: expected {req_rel}, got {actual_rel}",
                    )
                )

        canonical_bytes = af_files["canonical-ai.md"][0]
        record_bytes = af_files["integrity-record.json"][0]
        sig_bytes = af_files["integrity-record.sig"][0]
        manifest_bytes = af_files["negotiation-manifest.json"][0]

        rec_span = stream_spans.get("integrity-record.json")
        sig_span = stream_spans.get("integrity-record.sig")
        if rec_span is None or sig_span is None:
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Failed to resolve /Catalog -> /AF -> xref stream spans for integrity metadata",
                )
            )

        # Enforce exact supported signature length span (prevents padding/trailing bytes)
        if len(sig_bytes) not in ALLOWED_SIGNATURE_LENGTHS or (sig_span[1] - sig_span[0]) != len(sig_bytes):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    f"Invalid integrity-record.sig length: expected one of {sorted(ALLOWED_SIGNATURE_LENGTHS)} bytes, got {len(sig_bytes)}",
                )
            )

        # Stage 2: Parse Integrity Record & enforce strict RFC 8785 (JCS) zero-padding byte equality
        try:
            raw_rec_slice = raw_pdf[rec_span[0] : rec_span[1]]
            record = json.loads(raw_rec_slice.decode("utf-8"))
            canonical_jcs_bytes = rfc8785_canonicalize(record).encode("utf-8")
            if raw_rec_slice != canonical_jcs_bytes or record_bytes != canonical_jcs_bytes:
                return _finish(
                    VerificationResult(
                        TrustDecision.REJECTED,
                        "integrity-record.json violates strict RFC 8785 JCS canonicalization or contains padding",
                    )
                )
        except Exception as exc:
            return _finish(VerificationResult(TrustDecision.REJECTED, f"Invalid integrity-record.json: {exc}"))

        doc_id = record.get("doc_id")
        key_id = record.get("key_id")

        # Stage 3: Verify detached signature against pinned public key BEFORE trusting hashes/payload
        sig_alg = record.get("signature_algorithm")
        alg_spec = SIGNATURE_ALGORITHMS.get(str(sig_alg)) if sig_alg is not None else None
        if alg_spec is None:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Unsupported signature_algorithm: {sig_alg}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        expected_sig_len, expected_key_cls = alg_spec
        if sig_alg == "Ed25519" and not self.allow_legacy_ed25519:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    "Legacy Ed25519 is deprecated per NIST Dec 30, 2026 PQC transition timelines; "
                    "pass --allow-legacy-ed25519 only for pre-migration archives (migrate to ML-DSA-65).",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        if len(sig_bytes) != expected_sig_len or (sig_span[1] - sig_span[0]) != expected_sig_len:
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    f"Invalid {sig_alg} signature length: expected exactly {expected_sig_len} bytes, got {len(sig_bytes)}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        if expected_key_cls is None:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Runtime cryptography library does not support {sig_alg}; upgrade cryptography >= 46 with OpenSSL 3.5+.",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        try:
            trusted_keys = self._load_trusted_public_keys()
        except ValueError:
            raise
        except Exception as exc:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Failed to load trusted public key: {exc}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )
        if not key_id or key_id not in trusted_keys:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Untrusted or unknown key_id: {key_id}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        pub_key = trusted_keys[key_id]
        if not isinstance(pub_key, expected_key_cls):
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Pinned public key type {type(pub_key).__name__} does not match signature_algorithm {sig_alg}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        try:
            pub_key.verify(sig_bytes, record_bytes)
        except InvalidSignature:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"{sig_alg} signature verification failed over integrity-record.json",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )
        except Exception as exc:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Signature verification error: {exc}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        # Stage 4: Whole-PDF byte-stream sealing & cross-layer SHA-256 verification (Pure Python)
        if record.get("sealing_mode") != SUPPORTED_SEALING_MODE:
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    f"Unsupported or legacy sealing_mode '{record.get('sealing_mode')}'",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        try:
            actual_sealed_pdf_sha = self.compute_whole_pdf_sealed_hash(raw_pdf, rec_span, sig_span)
        except Exception as exc:
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    f"Whole-PDF byte-stream seal check failed: {exc}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        if actual_sealed_pdf_sha != record.get("sealed_pdf_sha256"):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Whole-PDF byte-stream seal SHA-256 mismatch (visual overlay, byte edit, or incremental update detected)",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        actual_canonical_sha = self.sha256_hex(canonical_bytes)
        if actual_canonical_sha != record.get("canonical_layer_sha256"):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Canonical AI layer SHA-256 mismatch",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        actual_manifest_sha = self.sha256_hex(manifest_bytes)
        if actual_manifest_sha != record.get("manifest_sha256"):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Negotiation manifest SHA-256 mismatch",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        actual_binding_sha = self.sha256_hex(
            (actual_sealed_pdf_sha + actual_canonical_sha + actual_manifest_sha).encode("utf-8")
        )
        if actual_binding_sha != record.get("whole_document_binding_sha256"):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Whole-document co-binding SHA-256 mismatch",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        # Stage 5: Negotiation manifest schema & capability enforcement
        try:
            manifest = json.loads(manifest_bytes.decode("utf-8"))
        except Exception as exc:
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    f"Invalid negotiation-manifest.json: {exc}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        schema_ver = str(manifest.get("schema_version", ""))
        policy = str(manifest.get("fallback_policy", "REJECT_ON_MISMATCH"))
        if schema_ver not in self.supported_versions:
            return _finish(
                VerificationResult(
                    TrustDecision.CONTROLLED_FALLBACK,
                    f"Unsupported manifest schema_version '{schema_ver}' (policy={policy})",
                    integrity_record=record,
                    negotiation_manifest=manifest,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        required_caps = set(manifest.get("required_capabilities", []))
        missing_caps = sorted(required_caps - self.capabilities)
        if missing_caps:
            return _finish(
                VerificationResult(
                    TrustDecision.CONTROLLED_FALLBACK,
                    f"Consumer missing required capabilities {missing_caps} (policy={policy})",
                    integrity_record=record,
                    negotiation_manifest=manifest,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        # Stage 6: Trusted -> release Canonical AI Layer & frontmatter-stripped payload_for_llm
        full_canonical = canonical_bytes.decode("utf-8")
        return _finish(
            VerificationResult(
                status=TrustDecision.TRUSTED,
                reason=f"{sig_alg} signature, whole-PDF byte seal, RFC 8785 JCS, schema, and capabilities verified.",
                canonical_markdown=full_canonical,
                payload_for_llm=self.strip_yaml_frontmatter(full_canonical),
                integrity_record=record,
                negotiation_manifest=manifest,
                doc_id=doc_id,
                key_id=key_id,
            )
        )

    @staticmethod
    def strip_yaml_frontmatter(markdown: str) -> str:
        """Strip leading YAML frontmatter block (--- ... ---) so LLM ingestion consumes pure document content."""
        normalized = markdown.replace("\r\n", "\n")
        stripped = re.sub(r"^---\n.*?\n---\n*", "", normalized, count=1, flags=re.DOTALL)
        return stripped.lstrip("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a pdf-ai-trust PDF/A-3 document.")
    parser.add_argument("pdf", type=Path, help="Path to PDF file")
    parser.add_argument("--pubkey", type=Path, default=None, help="Trusted ML-DSA-44/65/87 (or legacy Ed25519) public key PEM path")
    parser.add_argument("--public-key-url", type=str, default=None, help="HTTPS URL to X.509 SPKI ML-DSA (or legacy Ed25519) public key PEM")
    parser.add_argument("--allow-insecure-local", action="store_true", help="Allow http://localhost or http://127.0.0.1 for --public-key-url")
    parser.add_argument("--allow-legacy-ed25519", action="store_true", help="Allow legacy verify-only Ed25519 signatures (deprecated per NIST Dec 2026)")
    parser.add_argument("--keys-dir", type=Path, default=None, help="Trusted keys directory")
    parser.add_argument("--capabilities", nargs="*", default=None, help="Consumer capabilities")
    args = parser.parse_args()

    gw = VerificationGateway(
        trusted_public_key_path=args.pubkey,
        trusted_public_key_url=args.public_key_url,
        allow_insecure_local=args.allow_insecure_local,
        allow_legacy_ed25519=args.allow_legacy_ed25519,
        keys_dir=args.keys_dir,
        capabilities=set(args.capabilities) if args.capabilities is not None else None,
    )
    res = gw.verify(args.pdf)
    summary = {
        "status": res.status.value,
        "reason": res.reason,
        "doc_id": res.doc_id,
        "key_id": res.key_id,
        "signature_algorithm": res.integrity_record.get("signature_algorithm") if res.integrity_record else None,
        "latency_ms": res.latency_ms,
        "canonical_bytes": len(res.canonical_markdown.encode("utf-8")) if res.canonical_markdown else 0,
        "payload_for_llm_bytes": len(res.payload_for_llm.encode("utf-8")) if res.payload_for_llm else 0,
    }
    print(json.dumps(summary, indent=2))
    return 0 if res.status == TrustDecision.TRUSTED else 1


if __name__ == "__main__":
    raise SystemExit(main())
