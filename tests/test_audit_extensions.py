"""Extended QA, Cryptography, and DITA-OT Audit Tests (Phase 3)."""

from __future__ import annotations

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject

from gateway.chunker import chunk_markdown
from gateway.verify_gateway import TrustDecision, VerificationGateway, rfc8785_canonicalize


REPO_ROOT = Path(__file__).resolve().parent.parent
SMOKE_PDF = REPO_ROOT / "out" / "01-simple-narrative" / "policy.pdf"
COMPLEX_CALS_PDF = REPO_ROOT / "out" / "02-complex-cals-tables-footnotes" / "complex_audit.pdf"


def test_jcs_utf16_key_sorting_and_control_escaping() -> None:
    """Verify RFC 8785 UTF-16 code-unit key sorting and minimal control-character escaping."""
    # U+1F600 (UTF-16BE: D8 3D DE 00) sorts BEFORE U+FF01 (UTF-16BE: FF 01)
    obj = {"\uff01": 1, "\U0001f600": 2, "a\x01\b\f\n\r\t\"\\": "ok"}
    jcs = rfc8785_canonicalize(obj)
    assert jcs.index('"\U0001f600"') < jcs.index('"\uff01"')
    assert '"a\\u0001\\b\\f\\n\\r\\t\\"\\\\":"ok"' in jcs


def test_jcs_float_es6_formatting() -> None:
    assert rfc8785_canonicalize(1e-5) == "0.00001"


def test_xref_table_offset_tampering_rejected(tmp_path: Path) -> None:
    """Adversarial PDF structural attack: corrupting xref offset for integrity-record.json must fail closed."""
    if not SMOKE_PDF.is_file():
        pytest.skip("Primary smoke PDF not built")

    raw = bytearray(SMOKE_PDF.read_bytes())
    import re

    m = re.search(rb"startxref\s+(\d+)", raw)
    assert m is not None
    xref_off = int(m.group(1))
    # Corrupt a byte inside the /Type /XRef stream object
    corrupt_pos = min(len(raw) - 1, xref_off + 20)
    raw[corrupt_pos] ^= 0xFF

    tampered = tmp_path / "xref_corrupted.pdf"
    tampered.write_bytes(bytes(raw))

    res = VerificationGateway().verify(tampered)
    assert res.status == TrustDecision.REJECTED


def test_public_key_url_blocks_http_redirect() -> None:
    if not SMOKE_PDF.is_file():
        pytest.skip("Primary smoke PDF not built")

    class RedirectHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/redirect":
                self.send_response(302)
                self.send_header("Location", "http://169.254.169.254/latest/meta-data/")
                self.end_headers()
                return
            self.send_response(404)
            self.end_headers()

        def log_message(self, format: str, *args: object) -> None:
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), RedirectHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        gw = VerificationGateway(
            trusted_public_key_url=f"http://127.0.0.1:{port}/redirect",
            allow_insecure_local=True,
        )
        with pytest.raises(ValueError, match="redirect"):
            gw.verify(SMOKE_PDF)
    finally:
        server.shutdown()
        server.server_close()


def test_public_key_url_empty_pem_does_not_fallback_to_local_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    if not SMOKE_PDF.is_file():
        pytest.skip("Primary smoke PDF not built")

    # Simulate CI environment where AI_TRUST_PUBLIC_KEY is exported globally
    dev_pub = REPO_ROOT / "keys" / "ai-trust-mldsa65-public.pem"
    if not dev_pub.is_file():
        dev_pub = REPO_ROOT / "keys" / "ai-trust-public.pem"
    if dev_pub.is_file():
        monkeypatch.setenv("AI_TRUST_PUBLIC_KEY", str(dev_pub))

    class EmptyPemHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            body = b"not a pem"
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), EmptyPemHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        gw = VerificationGateway(
            trusted_public_key_url=f"http://127.0.0.1:{port}/bad.pem",
            allow_insecure_local=True,
        )
        res = gw.verify(SMOKE_PDF)
        assert res.status == TrustDecision.TRUST_REVOKED
    finally:
        server.shutdown()
        server.server_close()


def test_complex_cals_tables_footnotes_and_chunker() -> None:
    """Verify compiled 02-complex-cals-tables-footnotes PDF and stress-test gateway/chunker.py."""
    if not COMPLEX_CALS_PDF.is_file():
        pytest.skip("02-complex-cals-tables-footnotes/complex_audit.pdf not compiled yet")

    res = VerificationGateway().verify(COMPLEX_CALS_PDF)
    assert res.status == TrustDecision.TRUSTED, res.reason
    assert res.payload_for_llm is not None

    md = res.payload_for_llm
    # Literal pipes inside CALS table cells must be escaped as \|
    assert "TRUSTED \\| REJECTED" in md
    assert "SHA256 \\| Ed25519" in md
    # Footnote references and definitions must be present
    assert "[^1]" in md and "[^2]" in md and "[^3]" in md
    assert "[^1]:" in md and "[^2]:" in md and "[^3]:" in md

    chunks = chunk_markdown(md, max_words=60)
    assert len(chunks) >= 2
    assert all(c["text"].startswith("[Context: ") for c in chunks)
    # Footnotes referenced in chunks must be co-located
    fn_chunks = [c for c in chunks if c["footnote_refs"]]
    assert len(fn_chunks) >= 1
    assert any("[Co-located Footnotes]" in c["text"] for c in fn_chunks)
    # Code block must remain atomic (opening and closing fences in same chunk)
    code_chunks = [c for c in chunks if "```python" in c["text"]]
    assert len(code_chunks) == 1
    assert code_chunks[0]["text"].count("```") == 2


def test_xsl_preserves_blank_lines_inside_codeblock() -> None:
    if not COMPLEX_CALS_PDF.is_file():
        pytest.skip("02-complex-cals-tables-footnotes/complex_audit.pdf not compiled yet")

    res = VerificationGateway().verify(COMPLEX_CALS_PDF)
    assert res.status == TrustDecision.TRUSTED
    assert res.payload_for_llm is not None
    assert "return False\n\n    return True" in res.payload_for_llm


def test_chunker_supports_h4_headings() -> None:
    sample = "# H1\n\n## H2\n\n### H3\n\n#### H4\n\nBody under H4."
    chunks = chunk_markdown(sample, max_words=100)
    assert any("H4" in c["breadcrumb"] for c in chunks)
