"""Fail-closed tests for adversarial mutations of DITA-generated PDF/A-3 files."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject

from gateway.verify_gateway import TrustDecision, VerificationGateway


REPO_ROOT = Path(__file__).resolve().parent.parent
SMOKE_PDF = REPO_ROOT / "out" / "01-simple-narrative" / "policy.pdf"


@pytest.fixture
def smoke_pdf() -> Path:
    if not SMOKE_PDF.is_file():
        pytest.skip("Primary smoke PDF not built")
    return SMOKE_PDF


def _replace_af_payloads(
    src_pdf: Path,
    dst_pdf: Path,
    updates: dict[str, bytes],
    *,
    compressed: frozenset[str] = frozenset(),
) -> None:
    reader = PdfReader(str(src_pdf))
    writer = PdfWriter(clone_from=reader)
    for ref in writer._root_object["/AF"].get_object():
        file_spec = ref.get_object()
        name = str(file_spec.get("/UF") or file_spec.get("/F") or "")
        if name not in updates:
            continue

        ef_dict = file_spec["/EF"].get_object()
        stream = DecodedStreamObject()
        old_stream = (ef_dict.get("/UF") or ef_dict.get("/F")).get_object()
        for key, value in old_stream.items():
            if key not in ("/Length", "/Filter", "/DecodeParms"):
                stream[key] = value
        stream.set_data(updates[name])
        if name in compressed:
            stream = stream.flate_encode()

        stream_ref = writer._add_object(stream)
        for key in ("/F", "/UF"):
            if key in ef_dict:
                ef_dict[NameObject(key)] = stream_ref

    with dst_pdf.open("wb") as output:
        writer.write(output)


def test_missing_af_is_rejected(smoke_pdf: Path, tmp_path: Path) -> None:
    writer = PdfWriter(clone_from=PdfReader(str(smoke_pdf)))
    del writer._root_object[NameObject("/AF")]
    tampered = tmp_path / "missing-af.pdf"
    with tampered.open("wb") as output:
        writer.write(output)

    result = VerificationGateway().verify(tampered)
    assert result.status == TrustDecision.REJECTED
    assert "/AF" in result.reason
    assert result.payload_for_llm is None


def test_duplicate_af_filename_is_rejected(smoke_pdf: Path, tmp_path: Path) -> None:
    writer = PdfWriter(clone_from=PdfReader(str(smoke_pdf)))
    af_entries = writer._root_object["/AF"].get_object()
    af_entries.append(af_entries[0])
    tampered = tmp_path / "duplicate-af-name.pdf"
    with tampered.open("wb") as output:
        writer.write(output)

    result = VerificationGateway().verify(tampered)
    assert result.status == TrustDecision.REJECTED
    assert "Duplicate /AF entry" in result.reason
    assert result.payload_for_llm is None


def test_integrity_record_byte_flip_revokes_trust(smoke_pdf: Path, tmp_path: Path) -> None:
    _, spans, raw_pdf = VerificationGateway.extract_associated_files(smoke_pdf)
    start, end = spans["integrity-record.json"]
    mutated = bytearray(raw_pdf)
    field = b'"canonical_layer_sha256":"'
    value_offset = raw_pdf.index(field, start, end) + len(field)
    mutated[value_offset] = ord("1") if mutated[value_offset] != ord("1") else ord("0")
    tampered = tmp_path / "record-byte-flip.pdf"
    tampered.write_bytes(mutated)

    result = VerificationGateway().verify(tampered)
    assert result.status == TrustDecision.TRUST_REVOKED
    assert result.payload_for_llm is None


def test_wrong_trusted_key_revokes_trust(smoke_pdf: Path) -> None:
    wrong_key = Ed25519PrivateKey.generate().public_key()
    wrong_pem = wrong_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode("ascii")

    result = VerificationGateway(trusted_public_key_pem=wrong_pem).verify(smoke_pdf)
    assert result.status == TrustDecision.TRUST_REVOKED
    assert result.payload_for_llm is None


@pytest.mark.parametrize("signature_size", [63, 65])
def test_signature_must_be_exactly_64_bytes(
    smoke_pdf: Path,
    tmp_path: Path,
    signature_size: int,
) -> None:
    af_files, _, _ = VerificationGateway.extract_associated_files(smoke_pdf)
    signature = af_files["integrity-record.sig"][0]
    replacement = signature[:signature_size].ljust(signature_size, b"\x00")
    tampered = tmp_path / f"signature-{signature_size}-bytes.pdf"
    _replace_af_payloads(smoke_pdf, tampered, {"integrity-record.sig": replacement})

    result = VerificationGateway().verify(tampered)
    assert result.status == TrustDecision.REJECTED
    assert "exactly 64 bytes" in result.reason
    assert result.payload_for_llm is None


def test_compressed_integrity_record_stream_is_rejected(smoke_pdf: Path, tmp_path: Path) -> None:
    af_files, _, _ = VerificationGateway.extract_associated_files(smoke_pdf)
    tampered = tmp_path / "compressed-integrity-record.pdf"
    _replace_af_payloads(
        smoke_pdf,
        tampered,
        {"integrity-record.json": af_files["integrity-record.json"][0]},
        compressed=frozenset({"integrity-record.json"}),
    )

    result = VerificationGateway().verify(tampered)
    assert result.status == TrustDecision.REJECTED
    assert "uncompressed" in result.reason
    assert result.payload_for_llm is None


def test_corrupt_startxref_is_rejected(smoke_pdf: Path, tmp_path: Path) -> None:
    raw_pdf = bytearray(smoke_pdf.read_bytes())
    match = re.search(rb"startxref\s+(\d+)", raw_pdf)
    assert match is not None
    offset = match.start(1)
    raw_pdf[offset] = ord("1") if raw_pdf[offset] != ord("1") else ord("2")
    tampered = tmp_path / "corrupt-startxref.pdf"
    tampered.write_bytes(raw_pdf)

    result = VerificationGateway().verify(tampered)
    assert result.status == TrustDecision.REJECTED
    assert result.payload_for_llm is None
