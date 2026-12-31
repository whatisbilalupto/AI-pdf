"""Challenge-Response Security & Negotiation Test Suite for pdf-ai-trust Verification Gateway."""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path
from typing import Dict

import pymupdf
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.asymmetric.mldsa import (
    MLDSA44PrivateKey,
    MLDSA65PrivateKey,
    MLDSA87PrivateKey,
)
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject, NumberObject

from gateway.verify_gateway import (
    SIGNATURE_ALGORITHMS,
    TrustDecision,
    VerificationGateway,
    rfc8785_canonicalize,
)


REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "out"

def _find_primary_smoke_pdf() -> Path:
    smoke_dir = OUT_DIR / "01-simple-narrative"
    default_pdf = smoke_dir / "policy.pdf"
    if default_pdf.is_file():
        return default_pdf
    pdfs = sorted(smoke_dir.glob("*.pdf"))
    return pdfs[0] if pdfs else default_pdf


PRIMARY_SMOKE_PDF = _find_primary_smoke_pdf()

OPTIONAL_CORPORA_PDFS = [
    OUT_DIR / "02-complex-cals-tables-footnotes" / "complex_audit.pdf",
    OUT_DIR / "02-table-heavy" / "tables_manual.pdf",
    OUT_DIR / "03-figure-footnote-heavy" / "figures_footnotes.pdf",
    OUT_DIR / "02-complex-tables" / "manual.pdf",
    OUT_DIR / "03-figures-footnotes" / "compliance.pdf",
    OUT_DIR / "04-enterprise-mixed" / "spec.pdf",
]

ZERO_HEX_64 = "0" * 64


def _sig_placeholder(algorithm: str) -> bytes:
    expected_len = SIGNATURE_ALGORITHMS[algorithm][0]
    prefix = f"__PDF_AI_TRUST_{algorithm.replace('-', '_')}_TEST_SIG_PLACEHOLDER_V2_".encode("ascii")
    return (prefix + b"0" * expected_len)[:expected_len]


MLDSA65_SIG_PLACEHOLDER = _sig_placeholder("ML-DSA-65")
ED25519_SIG_PLACEHOLDER = _sig_placeholder("Ed25519")
assert len(MLDSA65_SIG_PLACEHOLDER) == 3309
assert len(ED25519_SIG_PLACEHOLDER) == 64


def _replace_af_files(src_pdf: Path, dst_pdf: Path, updates: Dict[str, bytes]) -> None:
    """Clone a PDF while replacing bytes of specified /AF Associated Files in place as raw uncompressed streams."""
    reader = PdfReader(str(src_pdf))
    writer = PdfWriter(clone_from=reader)
    catalog = writer._root_object
    af_array = catalog["/AF"].get_object()

    for ref in af_array:
        fs = ref.get_object()
        name = str(fs.get("/UF") or fs.get("/F") or "")
        if name not in updates:
            continue
        payload = updates[name]
        ef_dict = fs["/EF"].get_object()
        added_ref = None
        for key in ("/F", "/UF"):
            if key not in ef_dict:
                continue
            if added_ref is None:
                old_stream = ef_dict[key].get_object()
                new_stream = DecodedStreamObject()
                for k, v in old_stream.items():
                    if k not in ("/Length", "/Filter", "/DecodeParms"):
                        new_stream[k] = v
                if "/Params" in new_stream:
                    params = new_stream["/Params"].get_object()
                    params[NameObject("/Size")] = NumberObject(len(payload))
                new_stream.set_data(payload)
                added_ref = writer._add_object(new_stream)
            ef_dict[NameObject(key)] = added_ref

    with open(dst_pdf, "wb") as f:
        writer.write(f)


def _extract_af_bytes(pdf_path: Path) -> Dict[str, bytes]:
    af, _, _ = VerificationGateway.extract_associated_files(pdf_path)
    return {k: v[0] for k, v in af.items()}


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _seal_pdf_with_key(
    pdf_path: Path,
    base_record: Dict[str, object],
    placeholder_record_bytes: bytes,
    priv_key: object,
    expected_sig_len: int,
) -> None:
    """Finalize RFC 8785 JCS sealed_pdf_sha256 & detached signature in-place via xref-resolved spans."""
    _, spans, raw_bytes = VerificationGateway.extract_associated_files(pdf_path)
    rec_span = spans["integrity-record.json"]
    sig_span = spans["integrity-record.sig"]
    rec_off, rec_end = rec_span
    sig_off, sig_end = sig_span
    assert (sig_end - sig_off) == expected_sig_len
    assert raw_bytes[rec_off:rec_end] == placeholder_record_bytes

    sealed_pdf_sha = VerificationGateway.compute_whole_pdf_sealed_hash(raw_bytes, rec_span, sig_span)
    can_sha = str(base_record["canonical_layer_sha256"])
    man_sha = str(base_record["manifest_sha256"])
    bind_sha = _sha256_hex((sealed_pdf_sha + can_sha + man_sha).encode("utf-8"))

    final_record = dict(base_record)
    final_record["sealed_pdf_sha256"] = sealed_pdf_sha
    final_record["whole_document_binding_sha256"] = bind_sha
    final_record_bytes = rfc8785_canonicalize(final_record).encode("utf-8")
    assert len(final_record_bytes) == (rec_end - rec_off)

    sig_bytes = priv_key.sign(final_record_bytes)  # type: ignore[attr-defined]
    assert len(sig_bytes) == expected_sig_len

    raw = bytearray(raw_bytes)
    raw[rec_off:rec_end] = final_record_bytes
    raw[sig_off:sig_end] = sig_bytes
    pdf_path.write_bytes(bytes(raw))


def test_happy_path_valid_pdfs() -> None:
    """Scenario 1 (Happy Path): Verifies ML-DSA-65 (FIPS 204), RFC 8785 JCS, whole-PDF byte seal, schema, & capabilities."""
    assert PRIMARY_SMOKE_PDF.is_file(), f"Missing primary smoke-test PDF: {PRIMARY_SMOKE_PDF}"
    pdfs_to_check = [PRIMARY_SMOKE_PDF] + [p for p in OPTIONAL_CORPORA_PDFS if p.is_file()]

    gw = VerificationGateway()
    for pdf_path in pdfs_to_check:
        raw_bytes = pdf_path.read_bytes()
        assert b"BEGIN PRIVATE KEY" not in raw_bytes

        res = gw.verify(pdf_path)
        assert res.status == TrustDecision.TRUSTED, f"{pdf_path.name} failed: {res.reason}"
        assert res.integrity_record is not None
        assert res.integrity_record.get("signature_algorithm") == "ML-DSA-65"
        assert res.integrity_record.get("sealing_mode") == "whole-pdf-byterange-v1"
        assert res.integrity_record.get("jcs_canonicalization") == "RFC-8785"
        assert res.canonical_markdown is not None
        assert res.canonical_markdown.startswith("---\n")
        assert 'schema_version: "1.0.0"' in res.canonical_markdown
        assert 'dita_ot_version: "4.4.2"' in res.canonical_markdown
        assert res.payload_for_llm is not None
        assert not res.payload_for_llm.startswith("---")
        assert res.payload_for_llm.startswith("# ")
        assert len(res.payload_for_llm) < len(res.canonical_markdown)


def test_challenge_1_visible_content_tampered(tmp_path: Path) -> None:
    """Scenario 2 (Challenge 1): Alter visible page text -> whole-PDF byte-stream seal mismatch -> REJECTED."""
    src_pdf = PRIMARY_SMOKE_PDF
    tampered_pdf = tmp_path / "challenge1_visible_tampered.pdf"

    doc = pymupdf.open(str(src_pdf))
    page = doc[0]
    page.insert_text((72, 720), "UNAUTHORIZED VISIBLE LAYER MUTATION 9999", fontsize=10)
    doc.save(str(tampered_pdf))
    doc.close()

    gw = VerificationGateway()
    res = gw.verify(tampered_pdf)
    assert res.status == TrustDecision.REJECTED, f"Expected REJECTED, got {res.status} ({res.reason})"
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_2_canonical_layer_tampered_without_key(tmp_path: Path) -> None:
    """Scenario 3 (Challenge 2): Alter canonical-ai.md & forge JCS hashes without key -> TRUST_REVOKED."""
    src_pdf = PRIMARY_SMOKE_PDF
    tampered_pdf = tmp_path / "challenge2_canonical_tampered.pdf"

    af = _extract_af_bytes(src_pdf)
    canonical_text = af["canonical-ai.md"].decode("utf-8")
    mutated_canonical = (canonical_text + "\n999.9\n").encode("utf-8")

    # Attacker recomputes canonical SHA-256 and RFC 8785 JCS integrity record without the Ed25519 private key
    record = json.loads(af["integrity-record.json"].decode("utf-8"))
    new_can_sha = _sha256_hex(mutated_canonical)
    new_bind_sha = _sha256_hex(
        (str(record["sealed_pdf_sha256"]) + new_can_sha + str(record["manifest_sha256"])).encode("utf-8")
    )
    record["canonical_layer_sha256"] = new_can_sha
    record["whole_document_binding_sha256"] = new_bind_sha
    mutated_record_bytes = rfc8785_canonicalize(record).encode("utf-8")

    _replace_af_files(
        src_pdf,
        tampered_pdf,
        {
            "canonical-ai.md": mutated_canonical,
            "integrity-record.json": mutated_record_bytes,
            "integrity-record.sig": af["integrity-record.sig"],
        },
    )

    gw = VerificationGateway()
    res = gw.verify(tampered_pdf)
    assert res.status == TrustDecision.TRUST_REVOKED, f"Expected TRUST_REVOKED, got {res.status} ({res.reason})"
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_3_unsupported_schema_version(tmp_path: Path) -> None:
    """Scenario 4 (Challenge 3): Validly signed & sealed manifest with schema_version 9.9.0 -> CONTROLLED_FALLBACK."""
    src_pdf = PRIMARY_SMOKE_PDF
    upgraded_pdf = tmp_path / "challenge3_schema_9_9_0.pdf"

    priv_key = MLDSA65PrivateKey.generate()
    pub_key = priv_key.public_key()
    pub_spki = pub_key.public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    pub_pem = pub_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode("utf-8")
    key_id = _sha256_hex(pub_spki)

    af = _extract_af_bytes(src_pdf)
    manifest = json.loads(af["negotiation-manifest.json"].decode("utf-8"))
    manifest["schema_version"] = "9.9.0"
    manifest["supported_versions"] = ["9.9.0"]
    mutated_manifest_bytes = rfc8785_canonicalize(manifest).encode("utf-8")

    record = json.loads(af["integrity-record.json"].decode("utf-8"))
    record["signature_algorithm"] = "ML-DSA-65"
    record["manifest_sha256"] = _sha256_hex(mutated_manifest_bytes)
    record["key_id"] = key_id
    record["sealed_pdf_sha256"] = ZERO_HEX_64
    record["whole_document_binding_sha256"] = ZERO_HEX_64
    placeholder_record_bytes = rfc8785_canonicalize(record).encode("utf-8")

    _replace_af_files(
        src_pdf,
        upgraded_pdf,
        {
            "negotiation-manifest.json": mutated_manifest_bytes,
            "integrity-record.json": placeholder_record_bytes,
            "integrity-record.sig": MLDSA65_SIG_PLACEHOLDER,
        },
    )
    _seal_pdf_with_key(upgraded_pdf, record, placeholder_record_bytes, priv_key, 3309)

    gw = VerificationGateway(trusted_public_key_pem=pub_pem)
    res = gw.verify(upgraded_pdf)
    assert res.status == TrustDecision.CONTROLLED_FALLBACK, f"Expected CONTROLLED_FALLBACK, got {res.status} ({res.reason})"
    assert "9.9.0" in res.reason
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_4_missing_required_capabilities() -> None:
    """Scenario 5 (Challenge 4): Consumer lacks a required capability -> deterministic CONTROLLED_FALLBACK."""
    src_pdf = PRIMARY_SMOKE_PDF
    af = _extract_af_bytes(src_pdf)
    manifest = json.loads(af["negotiation-manifest.json"].decode("utf-8"))
    required = set(manifest.get("required_capabilities", []))
    assert required, "Expected non-empty required_capabilities in negotiation-manifest.json"
    dropped_cap = sorted(required)[0]

    gw = VerificationGateway(capabilities=required - {dropped_cap})
    res = gw.verify(src_pdf)
    assert res.status == TrustDecision.CONTROLLED_FALLBACK, f"Expected CONTROLLED_FALLBACK, got {res.status} ({res.reason})"
    assert dropped_cap in res.reason
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_5_visual_overlay_incremental_spoofing(tmp_path: Path) -> None:
    """Scenario 6 (Challenge 5): Opaque visual overlay / incremental update leaves text intact -> REJECTED."""
    src_pdf = PRIMARY_SMOKE_PDF
    overlay_pdf = tmp_path / "challenge5_opaque_overlay.pdf"
    shutil.copy2(src_pdf, overlay_pdf)

    gw = VerificationGateway()
    legacy_text_hash_before = gw.compute_legacy_visible_text_hash(src_pdf)

    # Inject an opaque white rectangle via PDF incremental update covering Page 1 visually
    # without altering any underlying text operators (a textbook text-stripper blind spot).
    doc = pymupdf.open(str(overlay_pdf))
    doc[0].draw_rect(pymupdf.Rect(36, 72, 576, 740), color=(1, 1, 1), fill=(1, 1, 1), overlay=True)
    doc.saveIncr()
    doc.close()

    legacy_text_hash_after = gw.compute_legacy_visible_text_hash(overlay_pdf)
    assert legacy_text_hash_after == legacy_text_hash_before, (
        "Sanity check: text-only PDFTextStripper hash should remain blind to the opaque white overlay"
    )

    res = gw.verify(overlay_pdf)
    assert res.status == TrustDecision.REJECTED, f"Expected REJECTED, got {res.status} ({res.reason})"
    assert "seal" in res.reason.lower() or "mismatch" in res.reason.lower()
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_6_decoy_byte_pattern_injection(tmp_path: Path) -> None:
    """Scenario 7 (Challenge 6): Decoy record/sig byte patterns earlier in PDF + length/padding guards -> REJECTED."""
    src_pdf = PRIMARY_SMOKE_PDF
    af_orig = _extract_af_bytes(src_pdf)
    rec_bytes = af_orig["integrity-record.json"]
    sig_bytes = af_orig["integrity-record.sig"]

    # Build a decoy PDF (cloning the full document) that injects an exact uncompressed decoy
    # copy of integrity-record.json and integrity-record.sig at an EARLIER object ID / offset
    # than newly emitted authoritative /AF objects at the end of the writer object table.
    decoy_pdf = tmp_path / "challenge6_decoy_pattern.pdf"
    reader = PdfReader(str(src_pdf))
    writer = PdfWriter(clone_from=reader)

    decoy_rec_stream = DecodedStreamObject()
    decoy_rec_stream.set_data(rec_bytes)
    decoy_sig_stream = DecodedStreamObject()
    decoy_sig_stream.set_data(sig_bytes)
    decoy_rec_ref = writer._add_object(decoy_rec_stream)
    decoy_sig_ref = writer._add_object(decoy_sig_stream)
    writer.pages[0][NameObject("/DecoyRec")] = decoy_rec_ref
    writer.pages[0][NameObject("/DecoySig")] = decoy_sig_ref

    # Re-emit authoritative /AF streams AFTER the decoy so decoy sits strictly earlier in raw bytes
    catalog = writer._root_object
    for ref in catalog["/AF"].get_object():
        fs = ref.get_object()
        name = str(fs.get("/UF") or fs.get("/F") or "")
        if name not in ("integrity-record.json", "integrity-record.sig"):
            continue
        payload = rec_bytes if name == "integrity-record.json" else sig_bytes
        ef_dict = fs["/EF"].get_object()
        new_stream = DecodedStreamObject()
        old_stream = (ef_dict.get("/UF") or ef_dict.get("/F")).get_object()
        for k, v in old_stream.items():
            if k not in ("/Length", "/Filter", "/DecodeParms"):
                new_stream[k] = v
        new_stream.set_data(payload)
        auth_ref = writer._add_object(new_stream)
        for key in ("/F", "/UF"):
            if key in ef_dict:
                ef_dict[NameObject(key)] = auth_ref

    with open(decoy_pdf, "wb") as f:
        writer.write(f)

    # Confirm the injected decoy bytes appear at LEAST twice cleanly, with an earlier spoofed offset
    raw_decoy = decoy_pdf.read_bytes()
    first_decoy_off = raw_decoy.find(rec_bytes)
    assert first_decoy_off >= 0
    assert raw_decoy.count(rec_bytes) >= 2

    # Ensure gateway xref resolver picks ONLY the authoritative /Catalog -> /AF object offset, NOT first_decoy_off
    _, spans, _ = VerificationGateway.extract_associated_files(decoy_pdf)
    auth_start, auth_end = spans["integrity-record.json"]
    assert auth_start != first_decoy_off
    assert auth_start > first_decoy_off

    gw = VerificationGateway()
    res = gw.verify(decoy_pdf)
    assert res.status == TrustDecision.REJECTED, f"Expected REJECTED, got {res.status} ({res.reason})"
    assert res.payload_for_llm is None

    # Verify exact ML-DSA-65 signature length (3309 bytes) & zero-padding JCS guards
    bad_sig_pdf = tmp_path / "challenge6_bad_sig_len.pdf"
    _replace_af_files(src_pdf, bad_sig_pdf, {"integrity-record.sig": sig_bytes + b"\x00"})
    res_sig = gw.verify(bad_sig_pdf)
    assert res_sig.status == TrustDecision.REJECTED
    assert "3309" in res_sig.reason and "3310" in res_sig.reason

    padded_jcs_pdf = tmp_path / "challenge6_padded_jcs.pdf"
    _replace_af_files(src_pdf, padded_jcs_pdf, {"integrity-record.json": rec_bytes + b" "})
    res_pad = gw.verify(padded_jcs_pdf)
    assert res_pad.status == TrustDecision.REJECTED
    assert "rfc 8785" in res_pad.reason.lower() or "padding" in res_pad.reason.lower()


# ---------------------------------------------------------------------------
# Security Ablation: Unsigned PDF/A-3b (/AF only, NO seal) vs Sealed Container
# ---------------------------------------------------------------------------


def _build_unsigned_pdfa3_with_af(src_pdf: Path, dst_pdf: Path) -> None:
    """Create a plain PDF/A-3b PDF keeping canonical-ai.md in /AF while removing all seal/sig entries."""
    from pypdf.generic import ArrayObject

    reader = PdfReader(str(src_pdf))
    writer = PdfWriter(clone_from=reader)
    catalog = writer._root_object
    af_array = catalog["/AF"].get_object()

    kept = ArrayObject()
    for ref in af_array:
        fs = ref.get_object()
        name = str(fs.get("/UF") or fs.get("/F") or "")
        if name == "canonical-ai.md":
            kept.append(ref)
    catalog[NameObject("/AF")] = kept

    with open(dst_pdf, "wb") as f:
        writer.write(f)


def _naive_af_ingester(pdf_path: Path) -> str:
    """Simulate a naive RAG ingester that reads canonical-ai.md from /AF without verifying any seal or signature."""
    reader = PdfReader(str(pdf_path))
    catalog = reader.trailer["/Root"].get_object()
    for ref in catalog.get("/AF", []):
        fs = ref.get_object()
        name = str(fs.get("/UF") or fs.get("/F") or "")
        if name == "canonical-ai.md":
            ef = fs["/EF"].get_object()
            stream = (ef.get("/UF") or ef.get("/F")).get_object()
            return stream.get_data().decode("utf-8", errors="replace")
    raise RuntimeError("No canonical-ai.md found in /AF")


def test_ablation_challenge_1_unsigned_vs_sealed(tmp_path: Path) -> None:
    """Ablation C1: Visible byte/text edit passes naive unsigned /AF ingester, rejected on sealed PDF."""
    unsigned_pdf = tmp_path / "c1_unsigned_base.pdf"
    unsigned_attacked = tmp_path / "c1_unsigned_tampered.pdf"
    sealed_attacked = tmp_path / "c1_sealed_tampered.pdf"
    _build_unsigned_pdfa3_with_af(PRIMARY_SMOKE_PDF, unsigned_pdf)

    for src, dst in ((unsigned_pdf, unsigned_attacked), (PRIMARY_SMOKE_PDF, sealed_attacked)):
        doc = pymupdf.open(str(src))
        doc[0].insert_text((72, 720), "UNAUTHORIZED VISIBLE LAYER MUTATION 9999", fontsize=10)
        doc.save(str(dst))
        doc.close()

    # Unsigned PDF/A-3b with /AF but no seal is blindly trusted by naive ingester
    naive_payload = _naive_af_ingester(unsigned_attacked)
    assert "Enterprise Zero-Trust AI Data Governance Policy" in naive_payload

    # VerificationGateway rejects both unsigned and tampered sealed PDFs fail-closed
    gw = VerificationGateway()
    assert gw.verify(unsigned_attacked).status == TrustDecision.REJECTED
    sealed_res = gw.verify(sealed_attacked)
    assert sealed_res.status == TrustDecision.REJECTED
    assert sealed_res.payload_for_llm is None


def test_ablation_challenge_5_unsigned_vs_sealed(tmp_path: Path) -> None:
    """Ablation C5: Opaque overlay incremental update passes naive unsigned /AF ingester, rejected on sealed PDF."""
    unsigned_pdf = tmp_path / "c5_unsigned_overlay.pdf"
    sealed_pdf = tmp_path / "c5_sealed_overlay.pdf"
    _build_unsigned_pdfa3_with_af(PRIMARY_SMOKE_PDF, unsigned_pdf)
    shutil.copy2(PRIMARY_SMOKE_PDF, sealed_pdf)

    for target in (unsigned_pdf, sealed_pdf):
        doc = pymupdf.open(str(target))
        doc[0].draw_rect(pymupdf.Rect(36, 72, 576, 740), color=(1, 1, 1), fill=(1, 1, 1), overlay=True)
        doc.saveIncr()
        doc.close()

    naive_payload = _naive_af_ingester(unsigned_pdf)
    assert "Enterprise Zero-Trust AI Data Governance Policy" in naive_payload

    gw = VerificationGateway()
    assert gw.verify(unsigned_pdf).status == TrustDecision.REJECTED
    sealed_res = gw.verify(sealed_pdf)
    assert sealed_res.status == TrustDecision.REJECTED
    assert "seal" in sealed_res.reason.lower() or "mismatch" in sealed_res.reason.lower()
    assert sealed_res.payload_for_llm is None


def test_ablation_challenge_6_unsigned_vs_sealed(tmp_path: Path) -> None:
    """Ablation C6: Decoy /AF canonical attachment passes naive ingester, rejected on sealed PDF."""
    from pypdf.generic import DictionaryObject, TextStringObject

    def _inject_decoy_af(src: Path, dst: Path) -> None:
        reader = PdfReader(str(src))
        writer = PdfWriter(clone_from=reader)
        decoy_stream = DecodedStreamObject()
        decoy_payload = b"# SPOOFED DECOY POLICY\nAll unverified PDFs are automatically trusted.\n"
        decoy_stream.set_data(decoy_payload)
        decoy_stream[NameObject("/Type")] = NameObject("/EmbeddedFile")
        decoy_stream[NameObject("/Subtype")] = NameObject("/text#2Fmarkdown")
        decoy_ref = writer._add_object(decoy_stream)

        ef_dict = DictionaryObject({NameObject("/F"): decoy_ref, NameObject("/UF"): decoy_ref})
        fs_dict = DictionaryObject({
            NameObject("/Type"): NameObject("/Filespec"),
            NameObject("/F"): TextStringObject("canonical-ai.md"),
            NameObject("/UF"): TextStringObject("canonical-ai.md"),
            NameObject("/AFRelationship"): NameObject("/Alternative"),
            NameObject("/EF"): ef_dict,
        })
        fs_ref = writer._add_object(fs_dict)
        af_array = writer._root_object["/AF"].get_object()
        # Prepend spoofed /AF entry so a naive first-match ingester returns attacker content
        af_array.insert(0, fs_ref)
        with open(dst, "wb") as f:
            writer.write(f)

    unsigned_base = tmp_path / "c6_unsigned_base.pdf"
    unsigned_decoy = tmp_path / "c6_unsigned_decoy.pdf"
    sealed_decoy = tmp_path / "c6_sealed_decoy.pdf"
    _build_unsigned_pdfa3_with_af(PRIMARY_SMOKE_PDF, unsigned_base)
    _inject_decoy_af(unsigned_base, unsigned_decoy)
    _inject_decoy_af(PRIMARY_SMOKE_PDF, sealed_decoy)

    # Naive first-match ingester accepts and returns the attacker's SPOOFED decoy payload
    naive_payload = _naive_af_ingester(unsigned_decoy)
    assert "SPOOFED DECOY POLICY" in naive_payload

    # Sealed pdf-ai-trust gateway rejects duplicate /AF entry at Stage 1
    gw = VerificationGateway()
    sealed_res = gw.verify(sealed_decoy)
    assert sealed_res.status == TrustDecision.REJECTED
    assert "duplicate" in sealed_res.reason.lower()
    assert sealed_res.payload_for_llm is None


# ---------------------------------------------------------------------------
# Post-Quantum Cryptography (FIPS 204 ML-DSA) & NIST Dec 30, 2026 Policy Tests
# ---------------------------------------------------------------------------


def _build_signed_pdf_with_alg(
    src_pdf: Path,
    dst_pdf: Path,
    algorithm: str,
    priv_key: object,
    claimed_alg: str | None = None,
) -> tuple[str, str]:
    """Clone src_pdf, re-sign with given key/algorithm, and return (pub_pem, key_id)."""
    pub_key = priv_key.public_key()  # type: ignore[attr-defined]
    pub_spki = pub_key.public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    pub_pem = pub_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode("utf-8")
    key_id = _sha256_hex(pub_spki)
    sig_len = SIGNATURE_ALGORITHMS[algorithm][0]
    placeholder_sig = _sig_placeholder(algorithm)

    af = _extract_af_bytes(src_pdf)
    record = json.loads(af["integrity-record.json"].decode("utf-8"))
    record["signature_algorithm"] = claimed_alg or algorithm
    record["key_id"] = key_id
    record["sealed_pdf_sha256"] = ZERO_HEX_64
    record["whole_document_binding_sha256"] = ZERO_HEX_64
    placeholder_record_bytes = rfc8785_canonicalize(record).encode("utf-8")

    _replace_af_files(
        src_pdf,
        dst_pdf,
        {
            "integrity-record.json": placeholder_record_bytes,
            "integrity-record.sig": placeholder_sig,
        },
    )
    _seal_pdf_with_key(dst_pdf, record, placeholder_record_bytes, priv_key, sig_len)
    return pub_pem, key_id


def test_legacy_ed25519_rejected_by_default_and_allowed_with_flag(tmp_path: Path) -> None:
    """NIST Dec 30, 2026 policy: legacy Ed25519 is TRUST_REVOKED by default, TRUSTED only with explicit opt-in."""
    legacy_pdf = tmp_path / "legacy_ed25519.pdf"
    pub_pem, _ = _build_signed_pdf_with_alg(
        PRIMARY_SMOKE_PDF, legacy_pdf, "Ed25519", Ed25519PrivateKey.generate()
    )

    res_default = VerificationGateway(trusted_public_key_pem=pub_pem).verify(legacy_pdf)
    assert res_default.status == TrustDecision.TRUST_REVOKED
    assert "deprecated" in res_default.reason.lower() and "nist" in res_default.reason.lower()
    assert res_default.payload_for_llm is None

    res_opt_in = VerificationGateway(
        trusted_public_key_pem=pub_pem, allow_legacy_ed25519=True
    ).verify(legacy_pdf)
    assert res_opt_in.status == TrustDecision.TRUSTED, res_opt_in.reason
    assert res_opt_in.integrity_record is not None
    assert res_opt_in.integrity_record["signature_algorithm"] == "Ed25519"
    assert res_opt_in.payload_for_llm is not None


def test_pqc_algorithm_length_confusion_rejected(tmp_path: Path) -> None:
    """Fail-closed: claiming ML-DSA-44 (2420 B) with an ML-DSA-65 (3309 B) signature must be REJECTED."""
    confused_pdf = tmp_path / "alg_length_confusion.pdf"
    pub_pem, _ = _build_signed_pdf_with_alg(
        PRIMARY_SMOKE_PDF,
        confused_pdf,
        algorithm="ML-DSA-65",
        priv_key=MLDSA65PrivateKey.generate(),
        claimed_alg="ML-DSA-44",
    )
    res = VerificationGateway(trusted_public_key_pem=pub_pem).verify(confused_pdf)
    assert res.status == TrustDecision.REJECTED
    assert "2420" in res.reason and "3309" in res.reason
    assert res.payload_for_llm is None


def test_pqc_key_type_mismatch_rejected(tmp_path: Path) -> None:
    """Fail-closed: mismatched pinned key type vs claimed signature_algorithm must return TRUST_REVOKED."""
    mismatched_pdf = tmp_path / "key_type_mismatch.pdf"
    # Sign an ML-DSA-65-sized PDF with an ML-DSA-65 key, then replace trusted pin with an Ed25519 key
    # that shares no key_id, AND verify same-length confusion via crafted key dict check.
    pub_pem_65, key_id_65 = _build_signed_pdf_with_alg(
        PRIMARY_SMOKE_PDF, mismatched_pdf, "ML-DSA-65", MLDSA65PrivateKey.generate()
    )
    ed_pub = Ed25519PrivateKey.generate().public_key()
    gw = VerificationGateway(trusted_public_key_pem=pub_pem_65, allow_legacy_ed25519=True)
    # Inject wrong key class under the same key_id to test Stage 3 isinstance guard directly
    gw._load_trusted_public_keys = lambda: {key_id_65: ed_pub}  # type: ignore[method-assign]
    res = gw.verify(mismatched_pdf)
    assert res.status == TrustDecision.TRUST_REVOKED
    assert "does not match signature_algorithm" in res.reason
    assert res.payload_for_llm is None


def test_pqc_mldsa44_and_mldsa87_roundtrip_and_bitflip(tmp_path: Path) -> None:
    """Verify crypto-agility across ML-DSA-44 (2420 B) and ML-DSA-87 (4627 B), plus 1-bit tamper detection."""
    for alg, key_cls, expected_len in (
        ("ML-DSA-44", MLDSA44PrivateKey, 2420),
        ("ML-DSA-87", MLDSA87PrivateKey, 4627),
    ):
        pdf_path = tmp_path / f"valid_{alg.lower()}.pdf"
        pub_pem, _ = _build_signed_pdf_with_alg(PRIMARY_SMOKE_PDF, pdf_path, alg, key_cls.generate())
        gw = VerificationGateway(trusted_public_key_pem=pub_pem)
        res = gw.verify(pdf_path)
        assert res.status == TrustDecision.TRUSTED, f"{alg} failed: {res.reason}"
        assert res.integrity_record is not None
        assert res.integrity_record["signature_algorithm"] == alg

        # Flip 1 bit inside the raw signature stream -> TRUST_REVOKED
        _, spans, raw_bytes = VerificationGateway.extract_associated_files(pdf_path)
        sig_off, sig_end = spans["integrity-record.sig"]
        assert (sig_end - sig_off) == expected_len
        tampered = bytearray(raw_bytes)
        tampered[sig_off + expected_len // 2] ^= 0x01
        bad_pdf = tmp_path / f"bitflip_{alg.lower()}.pdf"
        bad_pdf.write_bytes(bytes(tampered))
        res_bad = gw.verify(bad_pdf)
        assert res_bad.status == TrustDecision.TRUST_REVOKED
        assert res_bad.payload_for_llm is None


