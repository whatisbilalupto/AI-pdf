"""Verification Gateway implementing VERIFY -> TRUST -> LLM INGEST for PDF/A-3 /AF documents."""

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
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Optional, Set, Tuple

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from pypdf import PdfReader


REQUIRED_AF_FILES = {
    "canonical-ai.md": "/Alternative",
    "integrity-record.json": "/Data",
    "integrity-record.sig": "/Data",
    "negotiation-manifest.json": "/Data",
}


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


class VerificationGateway:
    """Strict VERIFY -> TRUST -> LLM INGEST gateway for pdf-ai-trust PDF/A-3 documents."""

    def __init__(
        self,
        trusted_public_key_path: Optional[Path | str] = None,
        trusted_public_key_pem: Optional[str] = None,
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
            self.repo_root / "plugins" / "com.bilal.dita.pdf-ai-trust" / "lib" / "pdf-ai-trust-embedder.jar",
            self.repo_root / ".tools" / "dita-ot" / "plugins" / "com.bilal.dita.pdf-ai-trust" / "lib" / "pdf-ai-trust-embedder.jar",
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

    def _load_trusted_public_keys(self) -> Dict[str, Ed25519PublicKey]:
        """Load pinned Ed25519 public keys indexed by SHA-256(SPKI DER) key_id."""
        trusted: Dict[str, Ed25519PublicKey] = {}

        def _add_pem(pem_text: str) -> None:
            if "-----BEGIN PUBLIC KEY-----" not in pem_text:
                return
            key = serialization.load_pem_public_key(pem_text.encode("utf-8"))
            if isinstance(key, Ed25519PublicKey):
                spki = key.public_bytes(
                    encoding=serialization.Encoding.DER,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo,
                )
                trusted[self.sha256_hex(spki)] = key

        if self.trusted_public_key_pem:
            _add_pem(self.trusted_public_key_pem)

        if self.trusted_public_key_path and self.trusted_public_key_path.is_file():
            _add_pem(self.trusted_public_key_path.read_text(encoding="utf-8"))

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

    def extract_associated_files(self, pdf_path: Path) -> Dict[str, Tuple[bytes, str, str]]:
        """Extract all PDF/A-3 /AF Associated Files returning {name: (bytes, mime, af_relationship)}."""
        reader = PdfReader(str(pdf_path))
        catalog = reader.trailer["/Root"].get_object()
        if "/AF" not in catalog:
            raise ValueError("Missing PDF/A-3 /AF array in Document Catalog")

        af_entries = catalog["/AF"].get_object()
        extracted: Dict[str, Tuple[bytes, str, str]] = {}
        for ref in af_entries:
            fs = ref.get_object()
            name = str(fs.get("/UF") or fs.get("/F") or "")
            af_rel = str(fs.get("/AFRelationship") or "")
            ef_dict = fs.get("/EF")
            if not name or ef_dict is None:
                continue
            ef_obj = ef_dict.get_object()
            stream_ref = ef_obj.get("/UF") or ef_obj.get("/F")
            if stream_ref is None:
                continue
            stream = stream_ref.get_object()
            mime = str(stream.get("/Subtype") or "")
            extracted[name] = (stream.get_data(), mime, af_rel)
        return extracted

    def compute_visible_text_hash(self, pdf_path: Path) -> str:
        """Compute canonical SHA-256 of normalized visible layer text via PDFBox 3.0.8 canonicalizer."""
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

        # Stage 1: Extract PDF/A-3 /AF Associated Files
        try:
            af_files = self.extract_associated_files(path)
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

        # Stage 2: Parse Integrity Record metadata
        try:
            record = json.loads(record_bytes.decode("utf-8"))
        except Exception as exc:
            return _finish(VerificationResult(TrustDecision.REJECTED, f"Invalid integrity-record.json: {exc}"))

        doc_id = record.get("doc_id")
        key_id = record.get("key_id")

        # Stage 3: Verify Ed25519 signature against trusted public key BEFORE trusting hashes/payload
        if record.get("signature_algorithm") != "Ed25519":
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    f"Unsupported signature_algorithm: {record.get('signature_algorithm')}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        trusted_keys = self._load_trusted_public_keys()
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

        try:
            trusted_keys[key_id].verify(sig_bytes, record_bytes)
        except InvalidSignature:
            return _finish(
                VerificationResult(
                    TrustDecision.TRUST_REVOKED,
                    "Ed25519 signature verification failed over integrity-record.json",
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

        # Stage 4: Cross-layer SHA-256 equivalence checks
        actual_canonical_sha = self.sha256_hex(canonical_bytes)
        actual_manifest_sha = self.sha256_hex(manifest_bytes)
        try:
            actual_visible_sha = self.compute_visible_text_hash(path)
        except Exception as exc:
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    f"Visible text extraction failed: {exc}",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )

        actual_binding_sha = self.sha256_hex(
            (actual_visible_sha + actual_canonical_sha + actual_manifest_sha).encode("utf-8")
        )

        if actual_visible_sha != record.get("visible_text_sha256"):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Human-visible layer SHA-256 mismatch (visible content tampered or altered)",
                    integrity_record=record,
                    doc_id=doc_id,
                    key_id=key_id,
                )
            )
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
        if actual_binding_sha != record.get("whole_document_binding_sha256"):
            return _finish(
                VerificationResult(
                    TrustDecision.REJECTED,
                    "Whole-document equivalence binding SHA-256 mismatch",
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
                reason="Ed25519 signature, cross-layer SHA-256 bindings, schema, and capabilities verified.",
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
    parser.add_argument("--pubkey", type=Path, default=None, help="Trusted Ed25519 public key PEM path")
    parser.add_argument("--keys-dir", type=Path, default=None, help="Trusted keys directory")
    parser.add_argument("--capabilities", nargs="*", default=None, help="Consumer capabilities")
    args = parser.parse_args()

    gw = VerificationGateway(
        trusted_public_key_path=args.pubkey,
        keys_dir=args.keys_dir,
        capabilities=set(args.capabilities) if args.capabilities is not None else None,
    )
    res = gw.verify(args.pdf)
    summary = {
        "status": res.status.value,
        "reason": res.reason,
        "doc_id": res.doc_id,
        "key_id": res.key_id,
        "latency_ms": res.latency_ms,
        "canonical_bytes": len(res.canonical_markdown.encode("utf-8")) if res.canonical_markdown else 0,
        "payload_for_llm_bytes": len(res.payload_for_llm.encode("utf-8")) if res.payload_for_llm else 0,
    }
    print(json.dumps(summary, indent=2))
    return 0 if res.status == TrustDecision.TRUSTED else 1


if __name__ == "__main__":
    raise SystemExit(main())
