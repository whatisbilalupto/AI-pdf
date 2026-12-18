#!/usr/bin/env python3
"""Standalone ingestion speed benchmark: Verified Canonical AI vs. IBM Docling.

Covers the 6 public corpora (01-simple-narrative through 06-ditaot-reference, 416 pages):
  - VerificationGateway wall-clock median +- IQR over N=10 trials (total ms and ms/page)
  - Fresh IBM Docling (do_ocr=False, do_table_structure=True) wall-clock conversion time
    (N=3 for 01-04, N=1 for 05-06) bypassing caches
  - Outputs paper-results/ingestion_speed.json plus ready-to-paste Markdown & LaTeX rows
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.run_ieee_eval import CORPUS_SPECS, KEYS_DIR, PAPER_RESULTS, _extract_docling  # noqa: E402
from gateway.verify_gateway import TrustDecision, VerificationGateway  # noqa: E402


CANONICAL_TRIALS = 10
DOCLING_TRIALS_CTRL = 3
DOCLING_TRIALS_EXT = 1


def benchmark_corpus(
    name: str,
    label: str,
    short_label: str,
    tier: str,
    pdf_path: Path,
    gw: VerificationGateway,
) -> Dict[str, Any]:
    if not pdf_path.is_file():
        raise FileNotFoundError(f"Missing compiled PDF: {pdf_path}")

    with pymupdf.open(str(pdf_path)) as doc:
        pages = len(doc)

    # 1. VerificationGateway N=10 wall-clock trials
    canon_ms: List[float] = []
    for _ in range(CANONICAL_TRIALS):
        t0 = time.perf_counter()
        res = gw.verify(pdf_path)
        canon_ms.append((time.perf_counter() - t0) * 1000.0)
        if res.status != TrustDecision.TRUSTED:
            raise RuntimeError(f"Verification failed on {pdf_path}: {res.status.value} ({res.reason})")

    canon_med_ms = round(float(np.median(canon_ms)), 2)
    canon_iqr_ms = round(float(np.percentile(canon_ms, 75) - np.percentile(canon_ms, 25)), 2)
    canon_ms_per_page = round(canon_med_ms / max(1, pages), 3)

    # 2. Fresh IBM Docling conversion trials (bypassing cache)
    n_doc = DOCLING_TRIALS_EXT if tier == "External" else DOCLING_TRIALS_CTRL
    docling_s: List[float] = []
    for _ in range(n_doc):
        t0 = time.perf_counter()
        _extract_docling(pdf_path)
        docling_s.append(time.perf_counter() - t0)

    docling_med_s = round(float(np.median(docling_s)), 3)
    docling_iqr_s = round(float(np.percentile(docling_s, 75) - np.percentile(docling_s, 25)), 3)
    docling_ms_per_page = round((docling_med_s * 1000.0) / max(1, pages), 2)
    speedup = round((docling_med_s * 1000.0) / max(0.01, canon_med_ms), 1)

    return {
        "corpus": name,
        "label": label,
        "short_label": short_label,
        "tier": tier,
        "pages": pages,
        "canonical_trials": CANONICAL_TRIALS,
        "canonical_median_ms": canon_med_ms,
        "canonical_iqr_ms": canon_iqr_ms,
        "canonical_ms_per_page": canon_ms_per_page,
        "canonical_trials_ms": [round(x, 3) for x in canon_ms],
        "docling_trials": n_doc,
        "docling_median_s": docling_med_s,
        "docling_iqr_s": docling_iqr_s,
        "docling_ms_per_page": docling_ms_per_page,
        "docling_trials_s": [round(x, 3) for x in docling_s],
        "speedup_x": speedup,
    }


def main() -> int:
    PAPER_RESULTS.mkdir(parents=True, exist_ok=True)
    gw = VerificationGateway(keys_dir=KEYS_DIR)
    rows: List[Dict[str, Any]] = []

    for name, label, short_label, tier, _, pdf_path in CORPUS_SPECS:
        print(f"[speed] Benchmarking {name} ({label})...", flush=True)
        row = benchmark_corpus(name, label, short_label, tier, pdf_path, gw)
        rows.append(row)
        print(
            f"  Canonical={row['canonical_median_ms']}ms ({row['canonical_ms_per_page']} ms/p) | "
            f"Docling={row['docling_median_s']}s ({row['docling_ms_per_page']} ms/p) | "
            f"Speedup={row['speedup_x']}x",
            flush=True,
        )

    total_pages = sum(r["pages"] for r in rows)
    total_canon_ms = round(sum(r["canonical_median_ms"] for r in rows), 2)
    total_docling_s = round(sum(r["docling_median_s"] for r in rows), 3)
    overall_speedup = round((total_docling_s * 1000.0) / max(0.01, total_canon_ms), 1)

    payload = {
        "corpora": rows,
        "totals": {
            "pages": total_pages,
            "canonical_sum_median_ms": total_canon_ms,
            "docling_sum_median_s": total_docling_s,
            "overall_speedup_x": overall_speedup,
        },
    }
    out_path = PAPER_RESULTS / "ingestion_speed.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("\n### Markdown Summary\n")
    print("| Corpus | Pages | Canonical Med (IQR) ms | Canon. ms/p | Docling Med s | Docling ms/p | Speedup |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        print(
            f"| {r['short_label']} | {r['pages']} | "
            f"{r['canonical_median_ms']} ({r['canonical_iqr_ms']}) | {r['canonical_ms_per_page']} | "
            f"{r['docling_median_s']} | {r['docling_ms_per_page']} | {r['speedup_x']}x |"
        )
    print(f"| **Total (All 6)** | **{total_pages}** | **{total_canon_ms} ms** | — | **{total_docling_s} s** | — | **{overall_speedup}x** |")

    print("\n% LaTeX Rows")
    for r in rows:
        print(
            f"{r['short_label']} (\\texttt{{{r['corpus'][:2]}}}) & {r['pages']} & "
            f"{r['canonical_median_ms']} ({r['canonical_iqr_ms']}) & {r['canonical_ms_per_page']} & "
            f"{r['docling_median_s']}~s & {r['docling_ms_per_page']} & {r['speedup_x']}$\\times$ \\\\"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
