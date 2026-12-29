#!/usr/bin/env python3
"""Quantitative RAG & Parser Divergence Benchmark for pdf-ai-trust.

Extracts text from every PDF in the evaluation corpus using 5 methods:
  1. canonical-ai.md via VerificationGateway (TRUSTED path, payload_for_llm)
  2. pypdf
  3. pdfplumber
  4. PyMuPDF (fitz)
  5. pymupdf4llm

Measures:
  - Normalized Levenshtein similarity vs canonical-ai.md ground truth
  - Table cell accuracy (correctly preserved row-bound cells / total expected cells)
  - Footnote binding accuracy (inline marker linked to definition / total footnotes)
  - Token count (tiktoken cl100k_base when installed, else whitespace word count)
  - Q&A accuracy over evaluation/questions.jsonl (56 questions) using Ollama
    (qwen2.5:7b-instruct-q4_K_M / llama3.1:8b-instruct-q4_K_M) when available,
    else a transparent deterministic extractive mock LLM for CI reproducibility.

Outputs:
  - evaluation/results.json
  - evaluation/results.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import pdfplumber
import pymupdf
import pymupdf4llm
import requests
from pypdf import PdfReader
from rapidfuzz.distance import Levenshtein

from gateway.verify_gateway import TrustDecision, VerificationGateway

try:
    import tiktoken

    _ENCODING = tiktoken.get_encoding("cl100k_base")
    TOKEN_METHOD = "tiktoken (cl100k_base)"

    def count_tokens(text: str) -> int:
        return len(_ENCODING.encode(text))
except Exception:
    TOKEN_METHOD = "whitespace word count (len(text.split()))"

    def count_tokens(text: str) -> int:
        return len(text.split())


DEFAULT_DITA_PDFS: Dict[str, Dict[str, Any]] = {
    "01-simple-narrative": {
        "pdf": REPO_ROOT / "out" / "01-simple-narrative" / "policy.pdf",
        "dita_dir": REPO_ROOT / "test-corpus" / "01-simple-narrative",
        "type": "Narrative Policy",
    },
    "02-complex-cals-tables-footnotes": {
        "pdf": REPO_ROOT / "out" / "02-complex-cals-tables-footnotes" / "complex_audit.pdf",
        "dita_dir": REPO_ROOT / "test-corpus" / "02-complex-cals-tables-footnotes",
        "type": "CALS/Code Audit Fixture",
    },
    "02-table-heavy": {
        "pdf": REPO_ROOT / "out" / "02-table-heavy" / "tables_manual.pdf",
        "dita_dir": REPO_ROOT / "test-corpus" / "02-table-heavy",
        "type": "Table-Heavy Manual (32-row split + spans)",
    },
    "03-figure-footnote-heavy": {
        "pdf": REPO_ROOT / "out" / "03-figure-footnote-heavy" / "figures_footnotes.pdf",
        "dita_dir": REPO_ROOT / "test-corpus" / "03-figure-footnote-heavy",
        "type": "Figures, Footnotes, DL & Code",
    },
}

IBM_PDF = REPO_ROOT / "test-corpus" / "04-ibm-real-world" / "ibm_csl_users_guide_funuga10.pdf"
METHODS = ["canonical-ai.md", "pypdf", "pdfplumber", "PyMuPDF", "pymupdf4llm"]


def _norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _strip_md_for_similarity(text: str) -> str:
    """Normalize minor Markdown syntax punctuation for fair Levenshtein comparison against plain PDF text."""
    s = re.sub(r"\[\^(\d+)\]:", r"[\1]:", text)
    s = re.sub(r"\[\^(\d+)\]", r"[\1]", s)
    s = s.replace("\\|", "|")
    s = re.sub(r"[`*_#]", "", s)
    s = re.sub(r"\|[-:]+\|", " ", s)
    s = s.replace("|", " ")
    return _norm_ws(s).lower()


def normalized_levenshtein(candidate: str, reference: str) -> float:
    a = _strip_md_for_similarity(candidate)
    b = _strip_md_for_similarity(reference)
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return round(Levenshtein.normalized_similarity(a, b), 4)


def extract_canonical(pdf_path: Path, gateway: VerificationGateway) -> str:
    res = gateway.verify(pdf_path)
    if res.status != TrustDecision.TRUSTED or res.payload_for_llm is None:
        raise RuntimeError(f"Gateway rejected {pdf_path}: {res.status.value} - {res.reason}")
    return res.payload_for_llm


def extract_pypdf(pdf_path: Path) -> str:
    reader = PdfReader(str(pdf_path))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def extract_pdfplumber(pdf_path: Path) -> str:
    parts: List[str] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            parts.append(page.extract_text() or "")
    return "\n".join(parts)


def extract_pymupdf(pdf_path: Path) -> str:
    doc = pymupdf.open(str(pdf_path))
    try:
        return "\n".join(page.get_text("text") for page in doc)
    finally:
        doc.close()


def extract_pymupdf4llm(pdf_path: Path) -> str:
    return pymupdf4llm.to_markdown(str(pdf_path))


def extract_docling(pdf_path: Path) -> str:
    """Optional Docling Markdown extraction (lazy-imported so CI requires no PyTorch)."""
    from docling.document_converter import DocumentConverter

    converter = DocumentConverter()
    result = converter.convert(str(pdf_path))
    return result.document.export_to_markdown()


def _load_expected_tables_and_footnotes(canonical_md: str) -> Tuple[List[List[str]], List[Tuple[str, str]]]:
    """Derive exact ground-truth table rows and (marker_id, definition_snippet) footnotes from canonical-ai.md."""
    table_rows: List[List[str]] = []
    lines = canonical_md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("|") and line.endswith("|") and i + 1 < len(lines) and re.match(r"^\|(?:-+\|)+$", lines[i + 1].strip()):
            # Header + separator + data rows
            def _split_row(r: str) -> List[str]:
                inner = r.strip()[1:-1]
                cells = re.split(r"(?<!\\)\|", inner)
                return [c.replace("\\|", "|").strip() for c in cells]

            # Include data rows only (excluding header separator)
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                cells = _split_row(lines[i])
                if any(cells):
                    table_rows.append(cells)
                i += 1
            continue
        i += 1

    fn_defs: List[Tuple[str, str]] = []
    for line in lines:
        m = re.match(r"^\[\^([^\]]+)\]:\s*(.+)$", line.strip())
        if m:
            fid = m.group(1).strip()
            body = m.group(2).strip()
            # Use first 4 meaningful words as definition binding probe
            snippet = " ".join(body.split()[:4])
            fn_defs.append((fid, snippet))
    return table_rows, fn_defs


def _split_gfm_row(row_line: str) -> List[str]:
    inner = row_line.strip()[1:-1]
    cells = re.split(r"(?<!\\)\|", inner)
    return [_norm_ws(re.sub(r"\[\^\d+\]", "", c.replace("\\|", "|"))).lower() for c in cells]


def score_table_cell_accuracy(extracted_text: str, table_rows: List[List[str]], is_canonical: bool = False) -> Tuple[int, int]:
    """Score table cells preserved cleanly AND co-located with their row sibling anchor on a single line.

    In RAG pipelines, a cell only retains tabular semantics if it shares a single line/row
    with its row key (not orphaned across wrapped PDF lines or split cells).
    """
    if not table_rows:
        return 0, 0
    total = 0
    correct = 0

    if is_canonical:
        canonical_rows: List[List[str]] = []
        for ln in extracted_text.splitlines():
            s = ln.strip()
            if s.startswith("|") and s.endswith("|") and not re.match(r"^\|(?:\s*:?-+:?\s*\|)+\s*$", s):
                canonical_rows.append(_split_gfm_row(s))
        for row in table_rows:
            row_clean = [re.sub(r"\[\^\d+\]", "", c).strip() for c in row]
            row_key = _norm_ws(row_clean[0]).lower() if row_clean else ""
            matching = [cr for cr in canonical_rows if cr and cr[0] == row_key]
            for cell in row_clean:
                if not cell:
                    continue
                total += 1
                needle = _norm_ws(cell).lower()
                if any(needle in cr for cr in matching):
                    correct += 1
        return correct, total

    norm_lines = [_norm_ws(ln.replace("\\|", "|")).lower() for ln in extracted_text.splitlines() if ln.strip()]
    for row in table_rows:
        row_clean = [re.sub(r"\[\^\d+\]", "", c).strip() for c in row]
        row_key = row_clean[0].lower() if row_clean else ""
        row_lines = [ln for ln in norm_lines if row_key and row_key in ln]
        for cell in row_clean:
            if not cell:
                continue
            total += 1
            needle = _norm_ws(cell).lower()
            if any(needle in ln for ln in row_lines):
                correct += 1
    return correct, total


def score_footnote_binding(extracted_text: str, fn_defs: List[Tuple[str, str]], is_canonical: bool = False) -> Tuple[int, int]:
    """Score footnotes that preserve BOTH an explicit semantic marker ([^n]) and its linked definition body."""
    if not fn_defs:
        return 0, 0
    total = len(fn_defs)
    bound = 0
    lines = extracted_text.splitlines()
    text_lower = _norm_ws(extracted_text).lower()
    for fid, snippet in fn_defs:
        def_prefix = re.compile(rf"^\[\^{re.escape(fid)}\]:")
        ref_pat = re.compile(rf"\[\^{re.escape(fid)}\]")
        has_semantic_ref = any(ref_pat.search(ln) for ln in lines if not def_prefix.match(ln.strip()))
        has_semantic_def = any(def_prefix.match(ln.strip()) for ln in lines)
        has_snippet = _norm_ws(snippet).lower() in text_lower
        if has_semantic_ref and has_semantic_def and has_snippet:
            bound += 1
    return bound, total


def score_footnote_content_recall(extracted_text: str, fn_defs: List[Tuple[str, str]]) -> Tuple[int, int]:
    """Secondary fair metric: count footnotes whose definition text survives extraction regardless of [^n] link IDs."""
    if not fn_defs:
        return 0, 0
    total = len(fn_defs)
    text_lower = _norm_ws(extracted_text).lower()
    hits = sum(1 for _, snippet in fn_defs if _norm_ws(snippet).lower() in text_lower)
    return hits, total


def _ollama_available(base_url: str = "http://localhost:11434") -> List[str]:
    try:
        resp = requests.get(f"{base_url}/api/tags", timeout=1.5)
        if resp.status_code == 200:
            data = resp.json()
            return [m.get("name", "") for m in data.get("models", [])]
    except Exception:
        pass
    return []


def _ask_ollama(model: str, question: str, context: str, base_url: str = "http://localhost:11434") -> str:
    prompt = (
        "Answer the question strictly using ONLY the document context below. "
        "Be concise (one sentence or exact value). If the context does not clearly support "
        "the answer with proper row/footnote/caption linkage, reply exactly: REFUSED\n\n"
        f"CONTEXT:\n{context}\n\nQUESTION: {question}\nANSWER:"
    )
    resp = requests.post(
        f"{base_url}/api/generate",
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.0}},
        timeout=120,
    )
    resp.raise_for_status()
    return str(resp.json().get("response", "")).strip()


def _mock_llm_answer_and_score(item: Dict[str, Any], extracted_text: str, is_canonical: bool) -> str:
    """Deterministic extractive RAG evaluator scoring Correct / Hallucinated / Refused / Wrong Source.

    Simulates a strict context-bound reader that checks structural linkage:
      - table_lookup: requires row_key and required answer terms on the SAME row/line.
      - footnote: requires explicit [^n] reference-to-definition linkage + required terms.
      - figure_caption: requires fig_id explicitly bound to caption on the same line.
      - factoid: requires anchor context window containing required terms.
    """
    cat = item["category"]
    req_terms = [t.lower() for t in item["required_terms"]]
    lines = [_norm_ws(ln.replace("\\|", "|")) for ln in extracted_text.splitlines() if ln.strip()]
    lines_low = [ln.lower() for ln in lines]
    full_low = _norm_ws(extracted_text.replace("\\|", "|")).lower()

    if cat == "table_lookup":
        rkey = item["row_key"].lower()
        matching_rows = [ln for ln in lines_low if rkey in ln]
        if not matching_rows:
            return "Refused"
        # Check whether ALL required terms co-occur in the same row line (true row binding)
        for ln in matching_rows:
            if all(t in ln for t in req_terms):
                return "Correct"
        # Terms exist somewhere in the document but detached from the row line -> Hallucinated / mis-bound
        if all(t in full_low for t in req_terms):
            return "Wrong Source" if not is_canonical else "Hallucinated"
        return "Hallucinated"

    if cat == "footnote":
        anchor = item.get("anchor", "").lower()
        # Verify explicit semantic footnote link [^n] (outside definition lines) + definition [^n]:
        fn_def_line_re = re.compile(r"^\[\^\d+\]:")
        fn_ref_re = re.compile(r"\[\^\d+\]")
        has_any_semantic_fn = any(fn_ref_re.search(ln) for ln in lines if not fn_def_line_re.match(ln)) and any(
            fn_def_line_re.match(ln) for ln in lines
        )
        all_terms_present = all(t in full_low for t in req_terms)
        if not all_terms_present:
            return "Refused"
        if not has_any_semantic_fn:
            # Plain parsers flatten superscript footnote numbers into body text or bottom lines without link IDs
            return "Wrong Source"
        # Confirm anchor is present in prose and linked definition contains required terms
        if anchor and anchor in full_low:
            fn_defs_text = "\n".join(ln for ln in lines_low if re.match(r"^\[\^\d+\]:", ln))
            if any(t in fn_defs_text for t in req_terms):
                return "Correct"
        return "Hallucinated"

    if cat == "figure_caption":
        fig_id = item["fig_id"].lower()
        caption_terms = req_terms
        # Explicit binding: ![caption](fig-id) or fig_id and caption on the same line
        if any(fig_id in ln and all(t in ln for t in caption_terms) for ln in lines_low):
            return "Correct"
        if all(t in full_low for t in caption_terms):
            # Caption text survived as visual text, but fig_id binding is lost
            return "Wrong Source"
        return "Refused"

    # factoid
    anchor = item.get("anchor", "").lower()
    if not all(t in full_low for t in req_terms):
        return "Refused"
    if not anchor:
        return "Correct"
    # Check local window (+/- 2 lines) around anchor
    for idx, ln in enumerate(lines_low):
        if anchor in ln:
            window = " ".join(lines_low[max(0, idx - 2) : min(len(lines_low), idx + 3)])
            if all(t in window for t in req_terms):
                return "Correct"
    return "Wrong Source"


def _score_ollama_answer(item: Dict[str, Any], answer_text: str) -> str:
    low = answer_text.strip().lower()
    if not low or "refused" in low or "cannot determine" in low or "not provided" in low:
        return "Refused"
    if all(t.lower() in low for t in item["required_terms"]):
        return "Correct"
    return "Hallucinated"


def run_benchmark(
    questions_path: Path,
    results_json_path: Path,
    results_md_path: Path,
    use_ollama: bool = True,
    include_docling: bool = False,
) -> Dict[str, Any]:
    gw = VerificationGateway()
    available_models = _ollama_available() if use_ollama else []
    target_models = [m for m in ("qwen2.5:7b-instruct-q4_K_M", "llama3.1:8b-instruct-q4_K_M") if m in available_models]

    llm_mode = f"ollama ({', '.join(target_models)})" if target_models else "deterministic_mock"
    extractors: Dict[str, Callable[[Path], str]] = {
        "canonical-ai.md": lambda p: extract_canonical(p, gw),
        "pypdf": extract_pypdf,
        "pdfplumber": extract_pdfplumber,
        "PyMuPDF": extract_pymupdf,
        "pymupdf4llm": extract_pymupdf4llm,
    }
    active_methods = list(METHODS)
    if include_docling:
        extractors["Docling"] = extract_docling
        active_methods.append("Docling")

    doc_texts: Dict[str, Dict[str, str]] = {}
    doc_metrics: Dict[str, Dict[str, Any]] = {}

    for doc_name, meta in DEFAULT_DITA_PDFS.items():
        pdf_path: Path = meta["pdf"]
        if not pdf_path.is_file():
            continue
        texts: Dict[str, str] = {}
        for m in active_methods:
            texts[m] = extractors[m](pdf_path)
        doc_texts[doc_name] = texts

        gt = texts["canonical-ai.md"]
        tbl_rows, fn_defs = _load_expected_tables_and_footnotes(gt)
        per_method: Dict[str, Any] = {}
        for m in active_methods:
            is_can = m == "canonical-ai.md"
            sim = 1.0 if is_can else normalized_levenshtein(texts[m], gt)
            tc, tt = score_table_cell_accuracy(texts[m], tbl_rows, is_canonical=is_can)
            fc, ft = score_footnote_binding(texts[m], fn_defs, is_canonical=is_can)
            fr, _ = score_footnote_content_recall(texts[m], fn_defs)
            per_method[m] = {
                "levenshtein_similarity": sim,
                "table_cells_correct": tc,
                "table_cells_total": tt,
                "footnotes_bound": fc,
                "footnotes_content_recalled": fr,
                "footnotes_total": ft,
                "tokens": count_tokens(texts[m]),
                "chars": len(texts[m]),
            }
        doc_metrics[doc_name] = {
            "type": meta["type"],
            "pdf": str(pdf_path.relative_to(REPO_ROOT)),
            "methods": per_method,
        }

    # Aggregate parser metrics across all DITA-OT ground-truth documents
    agg_parser: Dict[str, Dict[str, Any]] = {}
    for m in active_methods:
        sims = [doc_metrics[d]["methods"][m]["levenshtein_similarity"] for d in doc_metrics]
        tc_sum = sum(doc_metrics[d]["methods"][m]["table_cells_correct"] for d in doc_metrics)
        tt_sum = sum(doc_metrics[d]["methods"][m]["table_cells_total"] for d in doc_metrics)
        fc_sum = sum(doc_metrics[d]["methods"][m]["footnotes_bound"] for d in doc_metrics)
        fr_sum = sum(doc_metrics[d]["methods"][m]["footnotes_content_recalled"] for d in doc_metrics)
        ft_sum = sum(doc_metrics[d]["methods"][m]["footnotes_total"] for d in doc_metrics)
        tok_sum = sum(doc_metrics[d]["methods"][m]["tokens"] for d in doc_metrics)
        agg_parser[m] = {
            "mean_levenshtein": round(sum(sims) / len(sims), 4) if sims else 0.0,
            "table_cells_correct": tc_sum,
            "table_cells_total": tt_sum,
            "table_cell_accuracy_pct": round(100.0 * tc_sum / tt_sum, 1) if tt_sum else 0.0,
            "footnotes_bound": fc_sum,
            "footnotes_content_recalled": fr_sum,
            "footnotes_total": ft_sum,
            "footnote_binding_pct": round(100.0 * fc_sum / ft_sum, 1) if ft_sum else 0.0,
            "footnote_content_recall_pct": round(100.0 * fr_sum / ft_sum, 1) if ft_sum else 0.0,
            "total_tokens": tok_sum,
        }

    # External IBM Docs PDF cross-parser divergence (no embedded canonical-ai.md ground truth)
    ibm_divergence: Optional[Dict[str, Any]] = None
    if IBM_PDF.is_file():
        ibm_texts = {
            "pypdf": extract_pypdf(IBM_PDF),
            "pdfplumber": extract_pdfplumber(IBM_PDF),
            "PyMuPDF": extract_pymupdf(IBM_PDF),
            "pymupdf4llm": extract_pymupdf4llm(IBM_PDF),
        }
        if include_docling:
            ibm_texts["Docling"] = extract_docling(IBM_PDF)
        ref_text = ibm_texts["PyMuPDF"]
        ibm_divergence = {
            "pdf": str(IBM_PDF.relative_to(REPO_ROOT)),
            "reference_proxy": "PyMuPDF",
            "methods": {
                m: {
                    "similarity_vs_pymupdf": 1.0 if m == "PyMuPDF" else normalized_levenshtein(t, ref_text),
                    "tokens": count_tokens(t),
                    "chars": len(t),
                }
                for m, t in ibm_texts.items()
            },
        }

    # Q&A Sweep across all questions in questions.jsonl
    questions = [json.loads(line) for line in questions_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    qa_summary: Dict[str, Dict[str, Any]] = {}
    qa_details: List[Dict[str, Any]] = []

    for m in active_methods:
        counts = {"Correct": 0, "Hallucinated": 0, "Refused": 0, "Wrong Source": 0}
        by_cat: Dict[str, Dict[str, int]] = {}
        for item in questions:
            d = item["doc"]
            if d not in doc_texts:
                continue
            ctx = doc_texts[d][m]
            cat = item["category"]
            by_cat.setdefault(cat, {"Correct": 0, "Total": 0})
            by_cat[cat]["Total"] += 1

            if target_models:
                ans = _ask_ollama(target_models[0], item["question"], ctx)
                verdict = _score_ollama_answer(item, ans)
            else:
                verdict = _mock_llm_answer_and_score(item, ctx, is_canonical=(m == "canonical-ai.md"))
                ans = item["answer"] if verdict == "Correct" else f"[{verdict}]"

            counts[verdict] += 1
            if verdict == "Correct":
                by_cat[cat]["Correct"] += 1
            qa_details.append({"id": item["id"], "method": m, "category": cat, "verdict": verdict, "answer": ans})

        total_q = sum(counts.values())
        qa_summary[m] = {
            **counts,
            "total": total_q,
            "accuracy_pct": round(100.0 * counts["Correct"] / total_q, 1) if total_q else 0.0,
            "by_category": by_cat,
        }

    results: Dict[str, Any] = {
        "token_method": TOKEN_METHOD,
        "llm_mode": llm_mode,
        "question_count": len(questions),
        "documents": doc_metrics,
        "aggregate_parser_metrics": agg_parser,
        "ibm_real_world_divergence": ibm_divergence,
        "qa_summary": qa_summary,
        "qa_details": qa_details,
    }

    results_json_path.parent.mkdir(parents=True, exist_ok=True)
    results_json_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    results_md_path.write_text(render_markdown_report(results), encoding="utf-8")
    return results


def render_markdown_report(results: Dict[str, Any]) -> str:
    agg = results["aggregate_parser_metrics"]
    qa = results["qa_summary"]
    methods = list(agg.keys())
    lines = [
        "# Quantitative RAG & Parser Divergence Benchmark Results",
        "",
        f"- **Tokenization**: `{results['token_method']}`",
        f"- **Q&A Evaluation Engine**: `{results['llm_mode']}`",
        f"- **Total Questions**: `{results['question_count']}` (across 4 DITA-OT ground-truth corpora)",
        "",
        "## Table 1: Parser Fidelity vs. `canonical-ai.md` Ground Truth (Aggregated)",
        "",
        "| Extraction Method | Mean Norm. Levenshtein | Table Cell Accuracy | Footnote Binding (`[^n]`) | Footnote Content Recall | Total Tokens |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for m in methods:
        r = agg[m]
        lines.append(
            f"| `{m}` | {r['mean_levenshtein']:.4f} | "
            f"{r['table_cells_correct']}/{r['table_cells_total']} ({r['table_cell_accuracy_pct']:.1f}%) | "
            f"{r['footnotes_bound']}/{r['footnotes_total']} ({r['footnote_binding_pct']:.1f}%) | "
            f"{r['footnotes_content_recalled']}/{r['footnotes_total']} ({r['footnote_content_recall_pct']:.1f}%) | "
            f"{r['total_tokens']:,} |"
        )

    lines += [
        "",
        "## Table 2: Q&A Accuracy Sweep (56 Questions)",
        "",
        "| Extraction Method | Correct | Hallucinated | Refused | Wrong Source | Accuracy |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for m in methods:
        q = qa[m]
        lines.append(
            f"| `{m}` | {q['Correct']} | {q['Hallucinated']} | {q['Refused']} | {q['Wrong Source']} | "
            f"**{q['accuracy_pct']:.1f}%** |"
        )

    lines += [
        "",
        "### Per-Category Q&A Accuracy Breakdown",
        "",
        "| Extraction Method | Factoid | Table Lookup | Footnote | Figure Caption |",
        "|---|---:|---:|---:|---:|",
    ]
    for m in methods:
        bc = qa[m]["by_category"]
        def _fmt(cat: str) -> str:
            c = bc.get(cat, {"Correct": 0, "Total": 0})
            pct = 100.0 * c["Correct"] / c["Total"] if c["Total"] else 0.0
            return f"{c['Correct']}/{c['Total']} ({pct:.0f}%)"
        lines.append(f"| `{m}` | {_fmt('factoid')} | {_fmt('table_lookup')} | {_fmt('footnote')} | {_fmt('figure_caption')} |")

    lines += [
        "",
        "## Per-Document Breakdown",
        "",
        "| Document | Type | Method | Norm. Lev. | Table Cells | Footnotes | Tokens |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for dname, dmeta in results["documents"].items():
        for m in methods:
            pm = dmeta["methods"][m]
            t_str = f"{pm['table_cells_correct']}/{pm['table_cells_total']}" if pm["table_cells_total"] else "N/A"
            f_str = f"{pm['footnotes_bound']}/{pm['footnotes_total']}" if pm["footnotes_total"] else "N/A"
            lines.append(
                f"| `{dname}` | {dmeta['type']} | `{m}` | {pm['levenshtein_similarity']:.4f} | "
                f"{t_str} | {f_str} | {pm['tokens']:,} |"
            )

    ibm = results.get("ibm_real_world_divergence")
    if ibm:
        lines += [
            "",
            "## External Real-World PDF Cross-Parser Divergence (IBM Docs, Unsigned)",
            "",
            f"- **Source PDF**: `{ibm['pdf']}` (`AEM Guides` DITA-to-PDF, 25 pp., 10 tables; no `/AF` seal)",
            f"- **Reference Proxy**: `{ibm['reference_proxy']}` (pairwise divergence only; not `canonical-ai.md` ground truth)",
            "",
            "| Parser | Similarity vs. `PyMuPDF` | Tokens | Characters |",
            "|---|---:|---:|---:|",
        ]
        for m, stats in ibm["methods"].items():
            lines.append(f"| `{m}` | {stats['similarity_vs_pymupdf']:.4f} | {stats['tokens']:,} | {stats['chars']:,} |")

    lines += [
        "",
        "## Running Full Generative LLM & Optional Docling Sweep",
        "",
        "```bash",
        "ollama pull qwen2.5:7b-instruct-q4_K_M",
        "ollama pull llama3.1:8b-instruct-q4_K_M",
        ".venv/bin/python evaluation/rag_benchmark.py --use-ollama --include-docling",
        "```",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run quantitative RAG & parser divergence benchmark.")
    parser.add_argument("--questions", type=Path, default=REPO_ROOT / "evaluation" / "questions.jsonl")
    parser.add_argument("--out-json", type=Path, default=REPO_ROOT / "evaluation" / "results.json")
    parser.add_argument("--out-md", type=Path, default=REPO_ROOT / "evaluation" / "results.md")
    parser.add_argument("--use-ollama", action="store_true", help="Query local Ollama if running")
    parser.add_argument("--no-ollama", action="store_true", help="Force deterministic mock LLM (CI mode)")
    parser.add_argument("--include-docling", action="store_true", help="Include optional Docling baseline (requires docling + PyTorch)")
    args = parser.parse_args()

    use_ollama = False if args.no_ollama else True
    results = run_benchmark(
        args.questions,
        args.out_json,
        args.out_md,
        use_ollama=use_ollama,
        include_docling=args.include_docling,
    )
    print(f"Benchmark complete (llm_mode={results['llm_mode']}, questions={results['question_count']})")
    print(f"Wrote {args.out_json} and {args.out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
