"""Stress structure-preserving chunking for synthetic and compiled DITA content."""

from __future__ import annotations

from pathlib import Path

import pytest

from gateway.chunker import chunk_markdown
from gateway.verify_gateway import TrustDecision, VerificationGateway


REPO_ROOT = Path(__file__).resolve().parent.parent
COMPLEX_PDF = REPO_ROOT / "out" / "02-complex-cals-tables-footnotes" / "complex_audit.pdf"


def test_every_chunk_has_a_breadcrumb_across_heading_boundaries() -> None:
    markdown = "\n\n".join(
        f"# Section {section}\n\n## Topic {section}.{topic}\n\n"
        + " ".join(f"detail{word}" for word in range(24))
        for section in range(1, 4)
        for topic in range(1, 3)
    )
    chunks = chunk_markdown(markdown, max_words=24)

    assert len(chunks) > 3
    assert all(chunk["text"].startswith("[Context: ") for chunk in chunks)
    assert all(chunk["breadcrumb"] != "Document" for chunk in chunks)
    assert any("Section 2 > Topic 2.1" in chunk["breadcrumb"] for chunk in chunks)


def test_large_table_repeats_header_and_separator_after_splitting() -> None:
    header = "| Control | Requirement |"
    separator = "| --- | --- |"
    rows = "\n".join(f"| Control {index} | Requirement {index} |" for index in range(40))
    chunks = chunk_markdown(f"# Controls\n\n{header}\n{separator}\n{rows}", max_words=20)
    table_chunks = [chunk for chunk in chunks if "| Control " in chunk["text"]]

    assert len(table_chunks) > 1
    for chunk in table_chunks:
        body = chunk["text"].split("\n\n", 1)[1]
        assert header in body
        assert separator in body


def test_fenced_code_block_and_internal_blank_lines_stay_atomic() -> None:
    code = "```python\n" + "\n".join(
        ["def verify() -> bool:", "    first_step()", "", "    second_step()"] +
        [f"    operation_{index}()" for index in range(30)]
    ) + "\n```"
    markdown = "# Implementation\n\n" + ("preface " * 30) + "\n\n" + code + "\n\n" + ("closing " * 30)
    chunks = chunk_markdown(markdown, max_words=20)
    code_chunks = [chunk for chunk in chunks if "def verify()" in chunk["text"]]

    assert len(code_chunks) == 1
    assert code in code_chunks[0]["text"]
    assert code_chunks[0]["text"].count("```") == 2
    assert "    first_step()\n\n    second_step()" in code_chunks[0]["text"]
    assert all(chunk["text"].startswith("[Context: ") for chunk in chunks)


def test_referenced_footnotes_are_colocated_with_their_chunk() -> None:
    markdown = (
        "# Audit\n\n"
        "The control threshold is enforced [^threshold].\n\n"
        + "\n\n".join(f"## Section {index}\n\n" + ("supporting evidence " * 12) for index in range(5))
        + "\n\n[^threshold]: The threshold is exactly 64 bytes."
    )
    chunks = chunk_markdown(markdown, max_words=20)
    referencing_chunks = [chunk for chunk in chunks if chunk["footnote_refs"]]

    assert len(referencing_chunks) == 1
    assert "[Co-located Footnotes]" in referencing_chunks[0]["text"]
    assert "[^threshold]: The threshold is exactly 64 bytes." in referencing_chunks[0]["text"]


def test_footnote_like_line_inside_code_fence_is_preserved() -> None:
    code = "```text\n[^1]: example\n```"
    chunks = chunk_markdown(f"# Example\n\n{code}", max_words=20)

    assert any(code in chunk["text"] for chunk in chunks)
    assert all("[Co-located Footnotes]" not in chunk["text"] for chunk in chunks)


def test_tilde_fence_preserves_code_and_extracts_later_footnote() -> None:
    code = "~~~text\n[^code]: example\n~~~"
    markdown = f"# Example\n\n{code}\n\nSee [^real].\n\n[^real]: real definition"
    chunks = chunk_markdown(markdown, max_words=20)
    referencing_chunks = [chunk for chunk in chunks if "See [^real]." in chunk["text"]]

    assert any(code in chunk["text"] for chunk in chunks)
    assert len(referencing_chunks) == 1
    assert referencing_chunks[0]["footnote_refs"] == ["real"]
    assert "[^real]: real definition" in referencing_chunks[0]["text"]


def test_real_complex_dita_pdf_preserves_chunk_structure() -> None:
    if not COMPLEX_PDF.is_file():
        pytest.skip("02-complex-cals-tables-footnotes/complex_audit.pdf not compiled yet")
    result = VerificationGateway().verify(COMPLEX_PDF)
    assert result.status == TrustDecision.TRUSTED, result.reason
    assert result.payload_for_llm is not None

    chunks = chunk_markdown(result.payload_for_llm, max_words=60)
    assert len(chunks) > 1
    assert all(chunk["text"].startswith("[Context: ") for chunk in chunks)
    footnote_chunks = [chunk for chunk in chunks if chunk["footnote_refs"]]
    assert footnote_chunks
    assert all("[Co-located Footnotes]" in chunk["text"] for chunk in footnote_chunks)
    code_chunks = [chunk for chunk in chunks if "```python" in chunk["text"]]
    assert len(code_chunks) == 1
    assert code_chunks[0]["text"].count("```") == 2
