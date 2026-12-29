"""Check that trusted DITA corpus PDFs release clean, semantically faithful Markdown."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from gateway.verify_gateway import TrustDecision, VerificationGateway


REPO_ROOT = Path(__file__).resolve().parent.parent
CORPUS_PDFS = [
    REPO_ROOT / "out" / "01-simple-narrative" / "policy.pdf",
    REPO_ROOT / "out" / "02-complex-cals-tables-footnotes" / "complex_audit.pdf",
]
COMPLEX_PDF = CORPUS_PDFS[1]


def _trusted_payload(pdf_path: Path) -> str:
    if not pdf_path.is_file():
        pytest.skip(f"Compiled PDF not present: {pdf_path.relative_to(REPO_ROOT)}")
    result = VerificationGateway().verify(pdf_path)
    assert result.status == TrustDecision.TRUSTED, result.reason
    assert result.canonical_markdown is not None
    assert result.payload_for_llm is not None
    return result.payload_for_llm


@pytest.mark.parametrize("pdf_path", CORPUS_PDFS, ids=("simple-narrative", "complex-cals"))
def test_payload_strips_yaml_frontmatter(pdf_path: Path) -> None:
    payload = _trusted_payload(pdf_path)
    assert not payload.startswith("---")
    assert payload.startswith("# ")


def test_gfm_tables_use_compact_cell_padding() -> None:
    payload = _trusted_payload(COMPLEX_PDF)
    table_lines = [
        line for line in payload.splitlines()
        if line.startswith("|") and line.endswith("|")
    ]
    assert table_lines, "Expected the complex CALS corpus to produce a GFM table"
    for line in table_lines:
        assert not re.search(r"\|\s{2,}\S|\S\s{2,}\|", line), line


def test_footnote_references_are_bound_to_definitions() -> None:
    payload = _trusted_payload(COMPLEX_PDF)
    definitions = set(re.findall(r"^\[\^([^\]]+)\]:", payload, flags=re.MULTILINE))
    references = set(re.findall(r"\[\^([^\]]+)\](?!:)", payload))
    assert references
    assert references <= definitions


def test_code_blocks_preserve_internal_blank_lines() -> None:
    payload = _trusted_payload(COMPLEX_PDF)
    assert "return False\n\n    return True" in payload


@pytest.mark.parametrize("pdf_path", CORPUS_PDFS, ids=("simple-narrative", "complex-cals"))
def test_payload_excludes_running_headers_page_numbers_and_render_artifacts(pdf_path: Path) -> None:
    payload = _trusted_payload(pdf_path)
    assert "\f" not in payload
    assert "\ufffd" not in payload
    assert "\x00" not in payload
    assert re.search(r"(?im)^\s*page\s+\d+(?:\s+of\s+\d+)?\s*$", payload) is None
    assert re.search(r"(?m)^\s*\d+\s*$", payload) is None
    assert "policy.ditamap" not in payload
    assert "complex_audit.ditamap" not in payload
