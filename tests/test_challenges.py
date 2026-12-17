"""Challenge-Response Security & Negotiation Test Suite for pdf-ai-trust Verification Gateway."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Dict

import pymupdf
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject, NumberObject

from gateway.verify_gateway import TrustDecision, VerificationGateway


REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "out"

CORPORA_PDFS = [
    OUT_DIR / "01-simple-narrative" / "policy.pdf",
    OUT_DIR / "02-complex-tables" / "manual.pdf",
    OUT_DIR / "03-figures-footnotes" / "compliance.pdf",
    OUT_DIR / "04-enterprise-mixed" / "spec.pdf",
]


def _replace_af_files(src_pdf: Path, dst_pdf: Path, updates: Dict[str, bytes]) -> None:
    """Clone a PDF while replacing bytes of specified /AF Associated Files in place."""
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
        for key in ("/F", "/UF"):
            if key not in ef_dict:
                continue
            old_stream = ef_dict[key].get_object()
            new_stream = DecodedStreamObject()
            for k, v in old_stream.items():
                if k not in ("/Length", "/Filter", "/DecodeParms"):
                    new_stream[k] = v
            if "/Params" in new_stream:
                params = new_stream["/Params"].get_object()
                params[NameObject("/Size")] = NumberObject(len(payload))
            new_stream.set_data(payload)
            ef_dict[NameObject(key)] = writer._add_object(new_stream)

    with open(dst_pdf, "wb") as f:
        writer.write(f)


def _extract_af_bytes(pdf_path: Path) -> Dict[str, bytes]:
    gw = VerificationGateway()
    af = gw.extract_associated_files(pdf_path)
    return {k: v[0] for k, v in af.items()}


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def test_happy_path_valid_pdfs() -> None:
    """Scenario 1 (Happy Path): Verifies Ed25519 signature, SHA-256 bindings, schema, and capabilities."""
    gw = VerificationGateway()
    for pdf_path in CORPORA_PDFS:
        assert pdf_path.is_file(), f"Missing compiled PDF: {pdf_path}"

        # Ensure private key material is never embedded inside the PDF
        raw_bytes = pdf_path.read_bytes()
        assert b"BEGIN PRIVATE KEY" not in raw_bytes

        res = gw.verify(pdf_path)
        assert res.status == TrustDecision.TRUSTED, f"{pdf_path.name} failed: {res.reason}"
        assert res.canonical_markdown is not None
        assert res.canonical_markdown.startswith("---\n")
        assert "schema_version: \"1.0.0\"" in res.canonical_markdown
        assert "dita_ot_version: \"4.4.2\"" in res.canonical_markdown
        assert res.payload_for_llm is not None
        assert not res.payload_for_llm.startswith("---")
        assert res.payload_for_llm.startswith("# ")
        assert len(res.payload_for_llm) < len(res.canonical_markdown)


def test_challenge_1_visible_content_tampered(tmp_path: Path) -> None:
    """Scenario 2 (Challenge 1): Alter text in Human-Visible Layer -> Equivalence hash mismatch -> REJECTED."""
    src_pdf = CORPORA_PDFS[0]
    tampered_pdf = tmp_path / "challenge1_visible_tampered.pdf"

    # Mutate visible page layer while preserving /AF catalog entries
    doc = pymupdf.open(str(src_pdf))
    page = doc[0]
    page.insert_text((72, 720), "UNAUTHORIZED VISIBLE LAYER MUTATION 9999", fontsize=10)
    doc.save(str(tampered_pdf))
    doc.close()

    gw = VerificationGateway()
    res = gw.verify(tampered_pdf)
    assert res.status == TrustDecision.REJECTED, f"Expected REJECTED, got {res.status} ({res.reason})"
    assert "visible" in res.reason.lower() or "mismatch" in res.reason.lower()
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_2_canonical_layer_tampered_without_key(tmp_path: Path) -> None:
    """Scenario 3 (Challenge 2): Alter numeric value in canonical-ai.md & recompute SHA-256 without private key -> TRUST_REVOKED."""
    src_pdf = CORPORA_PDFS[1]  # 02-complex-tables/manual.pdf
    tampered_pdf = tmp_path / "challenge2_canonical_tampered.pdf"

    af = _extract_af_bytes(src_pdf)
    canonical_text = af["canonical-ai.md"].decode("utf-8")
    assert "340.0" in canonical_text
    mutated_canonical = canonical_text.replace("340.0", "999.9", 1).encode("utf-8")

    # Attacker tries to update integrity-record.json hashes without possessing the Ed25519 private key
    record = json.loads(af["integrity-record.json"].decode("utf-8"))
    new_can_sha = _sha256_hex(mutated_canonical)
    new_bind_sha = _sha256_hex(
        (record["visible_text_sha256"] + new_can_sha + record["manifest_sha256"]).encode("utf-8")
    )
    record["canonical_layer_sha256"] = new_can_sha
    record["whole_document_binding_sha256"] = new_bind_sha
    mutated_record_bytes = (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")

    _replace_af_files(
        src_pdf,
        tampered_pdf,
        {
            "canonical-ai.md": mutated_canonical,
            "integrity-record.json": mutated_record_bytes,
        },
    )

    gw = VerificationGateway()
    res = gw.verify(tampered_pdf)
    assert res.status == TrustDecision.TRUST_REVOKED, f"Expected TRUST_REVOKED, got {res.status} ({res.reason})"
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_3_unsupported_schema_version(tmp_path: Path) -> None:
    """Scenario 4 (Challenge 3): Validly signed manifest with schema_version 9.9.0 -> CONTROLLED_FALLBACK."""
    src_pdf = CORPORA_PDFS[2]  # 03-figures-footnotes/compliance.pdf
    upgraded_pdf = tmp_path / "challenge3_schema_9_9_0.pdf"

    # Generate isolated publisher keypair so test signs modified manifest deterministically
    priv_key = Ed25519PrivateKey.generate()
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
    mutated_manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")

    record = json.loads(af["integrity-record.json"].decode("utf-8"))
    new_man_sha = _sha256_hex(mutated_manifest_bytes)
    new_bind_sha = _sha256_hex(
        (record["visible_text_sha256"] + record["canonical_layer_sha256"] + new_man_sha).encode("utf-8")
    )
    record["manifest_sha256"] = new_man_sha
    record["whole_document_binding_sha256"] = new_bind_sha
    record["key_id"] = key_id
    mutated_record_bytes = (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")
    mutated_sig_bytes = priv_key.sign(mutated_record_bytes)

    _replace_af_files(
        src_pdf,
        upgraded_pdf,
        {
            "negotiation-manifest.json": mutated_manifest_bytes,
            "integrity-record.json": mutated_record_bytes,
            "integrity-record.sig": mutated_sig_bytes,
        },
    )

    gw = VerificationGateway(trusted_public_key_pem=pub_pem)
    res = gw.verify(upgraded_pdf)
    assert res.status == TrustDecision.CONTROLLED_FALLBACK, f"Expected CONTROLLED_FALLBACK, got {res.status} ({res.reason})"
    assert "9.9.0" in res.reason
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None


def test_challenge_4_missing_required_capabilities() -> None:
    """Scenario 5 (Challenge 4): Consumer lacks 'gfm_tables' -> deterministic CONTROLLED_FALLBACK."""
    src_pdf = CORPORA_PDFS[1]  # 02-complex-tables/manual.pdf
    gw = VerificationGateway(capabilities={"bound_captions", "semantic_footnotes"})
    res = gw.verify(src_pdf)
    assert res.status == TrustDecision.CONTROLLED_FALLBACK, f"Expected CONTROLLED_FALLBACK, got {res.status} ({res.reason})"
    assert "gfm_tables" in res.reason
    assert res.canonical_markdown is None
    assert res.payload_for_llm is None
