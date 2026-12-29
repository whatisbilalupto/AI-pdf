"""Tests for evaluation harness, expanded corpora, and benchmark contracts."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from evaluation.performance import _percentile
from evaluation.rag_benchmark import (
    _load_expected_tables_and_footnotes,
    _mock_llm_answer_and_score,
    normalized_levenshtein,
    score_footnote_binding,
    score_table_cell_accuracy,
)
from gateway.chunker import chunk_markdown
from gateway.verify_gateway import TrustDecision, VerificationGateway


REPO_ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_PATH = REPO_ROOT / "evaluation" / "questions.jsonl"
TABLE_HEAVY_PDF = REPO_ROOT / "out" / "02-table-heavy" / "tables_manual.pdf"
FIG_FN_HEAVY_PDF = REPO_ROOT / "out" / "03-figure-footnote-heavy" / "figures_footnotes.pdf"


def test_questions_jsonl_schema_and_coverage() -> None:
    assert QUESTIONS_PATH.is_file()
    items = [json.loads(line) for line in QUESTIONS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(items) >= 52, f"Expected >= 52 questions, found {len(items)}"
    ids = [q["id"] for q in items]
    assert len(ids) == len(set(ids)), "Duplicate question IDs in questions.jsonl"

    categories = {q["category"] for q in items}
    assert {"factoid", "table_lookup", "footnote", "figure_caption"} <= categories
    docs = {q["doc"] for q in items}
    assert {"01-simple-narrative", "02-complex-cals-tables-footnotes", "02-table-heavy", "03-figure-footnote-heavy"} <= docs

    for q in items:
        assert q.get("question") and q.get("answer") and q.get("required_terms")


def test_table_heavy_corpus_spans_and_chunk_splitting() -> None:
    if not TABLE_HEAVY_PDF.is_file():
        pytest.skip("02-table-heavy/tables_manual.pdf not compiled")

    res = VerificationGateway().verify(TABLE_HEAVY_PDF)
    assert res.status == TrustDecision.TRUSTED, res.reason
    md = res.payload_for_llm or ""

    # Confirm morerows + namest/nameend expansion + escaped pipes
    assert "EU Sovereign (eu-central-1)|6.4|11.2|25|TRUSTED \\| REJECTED" in md
    assert "APAC Standard (ap-south-1)|9.5 (unified target)|9.5 (unified target)|40|" in md
    # Confirm simpletable & properties table emitted
    assert "|canonical-ai.md|/Alternative|FlateDecode|text/markdown|" in md
    assert "|sealing_mode|whole-pdf-byterange-v1|" in md

    # Force splitting the 32-row error catalog table across chunks and assert header repetition
    chunks = chunk_markdown(md, max_words=120)
    header_line = "|Error Code|Stage|Terminal State|Trigger Condition & Operator Action|"
    error_chunks = [c for c in chunks if header_line in c["text"]]
    assert len(error_chunks) >= 2, "Expected 32-row error catalog table to split with repeated headers"
    for c in error_chunks:
        assert "|-|-|-|-|" in c["text"]


def test_figure_footnote_heavy_corpus_bindings() -> None:
    if not FIG_FN_HEAVY_PDF.is_file():
        pytest.skip("03-figure-footnote-heavy/figures_footnotes.pdf not compiled")

    res = VerificationGateway().verify(FIG_FN_HEAVY_PDF)
    assert res.status == TrustDecision.TRUSTED, res.reason
    md = res.payload_for_llm or ""

    # 3 bound figures with fig-id captions
    assert "![End-to-End DITA-OT to Verification Gateway Trust Pipeline](fig-trust-pipeline)" in md
    assert "![Whole-PDF Byte-Range Sealing Intervals Excluding Metadata Streams](fig-byte-seal-layout)" in md
    assert "![Structure-Aware Markdown Chunking with Footnote Co-Location](fig-chunking-flow)" in md

    # 7 inline footnotes + definitions
    for n in range(1, 8):
        assert f"[^{n}]" in md
        assert f"[^{n}]:" in md

    # Codeblocks and definition lists
    assert "```python" in md and "```bash" in md
    assert "- **H_pdf (sealed_pdf_sha256)**:" in md
    assert "- **CONTROLLED_FALLBACK**:" in md


def test_rag_scoring_helpers_detect_broken_structure() -> None:
    canonical = (
        "# Sample\n\n"
        "Rule applies to limits[^1]:\n\n"
        "|Component|Min|Policy|\n|-|-|-|\n|Gateway|0|TRUSTED \\| REJECTED|\n\n"
        "[^1]: Measured at 25 C ambient.\n"
    )
    broken_table_and_fn = "Sample\nRule applies to limits 1:\nGateway\n0\nTRUSTED | REJECTED\nMeasured at 25 C ambient."

    tbl_rows, fn_defs = _load_expected_tables_and_footnotes(canonical)
    assert score_table_cell_accuracy(canonical, tbl_rows, is_canonical=True) == (3, 3)
    assert score_table_cell_accuracy(broken_table_and_fn, tbl_rows, is_canonical=False) == (1, 3)

    assert score_footnote_binding(canonical, fn_defs, is_canonical=True) == (1, 1)
    assert score_footnote_binding(broken_table_and_fn, fn_defs, is_canonical=False) == (0, 1)

    assert normalized_levenshtein(canonical, canonical) == 1.0
    assert normalized_levenshtein(broken_table_and_fn, canonical) < 0.9

    q_tbl = {"category": "table_lookup", "row_key": "Gateway", "required_terms": ["Gateway", "0", "TRUSTED | REJECTED"], "answer": "TRUSTED | REJECTED"}
    assert _mock_llm_answer_and_score(q_tbl, canonical, is_canonical=True) == "Correct"
    assert _mock_llm_answer_and_score(q_tbl, broken_table_and_fn, is_canonical=False) == "Wrong Source"

    q_fn = {"category": "footnote", "anchor": "limits", "required_terms": ["25 C"], "answer": "25 C"}
    assert _mock_llm_answer_and_score(q_fn, canonical, is_canonical=True) == "Correct"
    assert _mock_llm_answer_and_score(q_fn, broken_table_and_fn, is_canonical=False) == "Wrong Source"

    q_fig = {"category": "figure_caption", "fig_id": "fig-a", "required_terms": ["My Caption"], "answer": "My Caption"}
    assert _mock_llm_answer_and_score(q_fig, "![My Caption](fig-a)", is_canonical=True) == "Correct"
    assert _mock_llm_answer_and_score(q_fig, "My Caption", is_canonical=False) == "Wrong Source"
    assert _mock_llm_answer_and_score(q_fig, "unrelated", is_canonical=False) == "Refused"


def test_performance_percentile_helper() -> None:
    vals = [10.0, 20.0, 30.0, 40.0, 50.0]
    assert _percentile(vals, 50) == 30.0
    assert _percentile(vals, 95) == 48.0
    assert _percentile([], 50) == 0.0


def test_chunker_colocates_footnote_before_colon() -> None:
    sample = "# Demo\n\nEnforce fail-closed ingestion before passing context to any LLM[^7]:\n\n[^7]: Never fall back to pypdf.\n"
    chunks = chunk_markdown(sample, max_words=200)
    assert len(chunks) == 1
    assert "7" in chunks[0]["footnote_refs"]
    assert "[Co-located Footnotes]" in chunks[0]["text"]
    assert "[^7]: Never fall back to pypdf." in chunks[0]["text"]


def test_chunker_preserves_footnote_syntax_inside_code_fence() -> None:
    sample = (
        "# Demo\n\n"
        "Body references note[^1].\n\n"
        "```markdown\n"
        "[^1]: EXAMPLE INSIDE CODE FENCE\n"
        "```\n\n"
        "[^1]: Real footnote definition.\n"
    )
    chunks = chunk_markdown(sample, max_words=200)
    assert len(chunks) == 1
    txt = chunks[0]["text"]
    assert "[^1]: EXAMPLE INSIDE CODE FENCE" in txt
    assert "[Co-located Footnotes]\n[^1]: Real footnote definition." in txt
    # Also ensure a footnote reference ONLY inside a code fence is NOT co-located as a real footnote
    only_code = "# Demo\n\n```markdown\nSee fake[^2].\n```\n\n[^2]: Real unused footnote.\n"
    c2 = chunk_markdown(only_code, max_words=200)
    assert c2[0]["footnote_refs"] == []

