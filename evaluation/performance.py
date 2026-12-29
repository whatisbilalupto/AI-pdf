#!/usr/bin/env python3
"""Performance & Overhead Benchmark for pdf-ai-trust.

Measures:
  1. Build time: plain dita2pdf2 vs dita2pdf-ai-trust (mean of N runs per doc)
  2. Verification latency: p50 / p95 / mean / min / max for pure-Python gateway.verify()
  3. Container size overhead: base PDF vs sealed PDF, canonical-ai.md, integrity-record.json,
     integrity-record.sig, negotiation-manifest.json, % overhead
  4. Token savings: canonical-ai.md (compact GFM) vs pypdf vs pymupdf4llm
  5. Structure-aware chunking stats from gateway/chunker.py

Outputs:
  - evaluation/performance.json
  - evaluation/performance.md
"""

from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import pymupdf4llm
from pypdf import PdfReader

from gateway.chunker import chunk_markdown
from gateway.verify_gateway import TrustDecision, VerificationGateway

try:
    import tiktoken

    _ENC = tiktoken.get_encoding("cl100k_base")
    TOKEN_METHOD = "tiktoken (cl100k_base)"

    def count_tokens(text: str) -> int:
        return len(_ENC.encode(text))
except Exception:
    TOKEN_METHOD = "whitespace word count (len(text.split()))"

    def count_tokens(text: str) -> int:
        return len(text.split())


CORPORA: List[Dict[str, Any]] = [
    {
        "name": "01-simple-narrative",
        "map": REPO_ROOT / "test-corpus" / "01-simple-narrative" / "policy.ditamap",
        "pdf": REPO_ROOT / "out" / "01-simple-narrative" / "policy.pdf",
    },
    {
        "name": "02-complex-cals-tables-footnotes",
        "map": REPO_ROOT / "test-corpus" / "02-complex-cals-tables-footnotes" / "complex_audit.ditamap",
        "pdf": REPO_ROOT / "out" / "02-complex-cals-tables-footnotes" / "complex_audit.pdf",
    },
    {
        "name": "02-table-heavy",
        "map": REPO_ROOT / "test-corpus" / "02-table-heavy" / "tables_manual.ditamap",
        "pdf": REPO_ROOT / "out" / "02-table-heavy" / "tables_manual.pdf",
    },
    {
        "name": "03-figure-footnote-heavy",
        "map": REPO_ROOT / "test-corpus" / "03-figure-footnote-heavy" / "figures_footnotes.ditamap",
        "pdf": REPO_ROOT / "out" / "03-figure-footnote-heavy" / "figures_footnotes.pdf",
    },
]


def _percentile(values: List[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    k = (len(ordered) - 1) * (pct / 100.0)
    f = int(k)
    c = min(f + 1, len(ordered) - 1)
    if f == c:
        return ordered[f]
    return ordered[f] + (ordered[c] - ordered[f]) * (k - f)


def _measure_dita_build(dita_bin: Path, ditamap: Path, transtype: str, out_dir: Path) -> float:
    t0 = time.perf_counter()
    subprocess.run(
        [str(dita_bin), "-i", str(ditamap), "-f", transtype, "-o", str(out_dir)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True,
    )
    return time.perf_counter() - t0


def run_performance_benchmark(
    runs_per_build: int = 3,
    warmup_runs: int = 1,
    verify_iters: int = 50,
    out_json: Path = REPO_ROOT / "evaluation" / "performance.json",
    out_md: Path = REPO_ROOT / "evaluation" / "performance.md",
    skip_build: bool = False,
) -> Dict[str, Any]:
    dita_bin = REPO_ROOT / ".tools" / "dita-ot" / "bin" / "dita"
    gw = VerificationGateway()

    rows: List[Dict[str, Any]] = []
    all_verify_ms: List[float] = []

    with tempfile.TemporaryDirectory(prefix="pdf-ai-trust-perf-") as tmp:
        tmp_path = Path(tmp)
        for item in CORPORA:
            name = item["name"]
            pdf_path: Path = item["pdf"]
            if not pdf_path.is_file():
                continue

            # 1. Build time (discarded warm-up + mean +/- std dev of N runs)
            pdf2_mean = None
            pdf2_std = None
            trust_mean = None
            trust_std = None
            base_pdf_size = None
            if not skip_build and dita_bin.is_file():
                pdf2_times: List[float] = []
                trust_times: List[float] = []
                pdf2_out = tmp_path / f"{name}_pdf2"
                trust_out = tmp_path / f"{name}_trust"
                for _ in range(warmup_runs):
                    _measure_dita_build(dita_bin, item["map"], "pdf2", pdf2_out)
                    _measure_dita_build(dita_bin, item["map"], "pdf-ai-trust", trust_out)
                for _ in range(runs_per_build):
                    pdf2_times.append(_measure_dita_build(dita_bin, item["map"], "pdf2", pdf2_out))
                    trust_times.append(_measure_dita_build(dita_bin, item["map"], "pdf-ai-trust", trust_out))
                pdf2_mean = round(statistics.mean(pdf2_times), 2)
                pdf2_std = round(statistics.stdev(pdf2_times), 2) if len(pdf2_times) > 1 else 0.0
                trust_mean = round(statistics.mean(trust_times), 2)
                trust_std = round(statistics.stdev(trust_times), 2) if len(trust_times) > 1 else 0.0
                plain_pdfs = sorted(pdf2_out.glob("*.pdf"))
                if plain_pdfs:
                    base_pdf_size = plain_pdfs[0].stat().st_size

            # 2. Verification latency (pure Python)
            latencies: List[float] = []
            # Warm-up run
            res = gw.verify(pdf_path)
            assert res.status == TrustDecision.TRUSTED, f"{name} failed verify: {res.reason}"
            for _ in range(verify_iters):
                t0 = time.perf_counter()
                r = gw.verify(pdf_path)
                elapsed_ms = (time.perf_counter() - t0) * 1000.0
                assert r.status == TrustDecision.TRUSTED
                latencies.append(elapsed_ms)
                all_verify_ms.append(elapsed_ms)

            # 3. Size overhead
            af_files, _, _ = VerificationGateway.extract_associated_files(pdf_path)
            sealed_size = pdf_path.stat().st_size
            can_size = len(af_files["canonical-ai.md"][0])
            rec_size = len(af_files["integrity-record.json"][0])
            sig_size = len(af_files["integrity-record.sig"][0])
            man_size = len(af_files["negotiation-manifest.json"][0])
            if base_pdf_size and base_pdf_size > 0:
                overhead_pct = round(100.0 * (sealed_size - base_pdf_size) / base_pdf_size, 1)
            else:
                # Fallback estimate: sum of embedded /AF bytes relative to PDF without /AF
                af_total = can_size + rec_size + sig_size + man_size
                est_base = max(1, sealed_size - af_total)
                overhead_pct = round(100.0 * af_total / est_base, 1)

            # 4. Token savings
            can_text = res.payload_for_llm or ""
            pypdf_text = "\n".join((p.extract_text() or "") for p in PdfReader(str(pdf_path)).pages)
            mupdf4llm_text = pymupdf4llm.to_markdown(str(pdf_path))
            tok_can = count_tokens(can_text)
            tok_pypdf = count_tokens(pypdf_text)
            tok_4llm = count_tokens(mupdf4llm_text)
            sav_vs_pypdf = round(100.0 * (tok_pypdf - tok_can) / tok_pypdf, 1) if tok_pypdf else 0.0
            sav_vs_4llm = round(100.0 * (tok_4llm - tok_can) / tok_4llm, 1) if tok_4llm else 0.0

            # 5. Chunking stats
            chunks = chunk_markdown(can_text, max_words=320)
            avg_words = round(statistics.mean(c["word_count"] for c in chunks), 1) if chunks else 0.0

            rows.append({
                "doc": name,
                "pdf_bytes": sealed_size,
                "base_pdf_bytes": base_pdf_size,
                "canonical_bytes": can_size,
                "integrity_record_bytes": rec_size,
                "signature_bytes": sig_size,
                "manifest_bytes": man_size,
                "size_overhead_pct": overhead_pct,
                "build_pdf2_s": pdf2_mean,
                "build_pdf2_std_s": pdf2_std,
                "build_trust_s": trust_mean,
                "build_trust_std_s": trust_std,
                "build_delta_s": round(trust_mean - pdf2_mean, 2) if (pdf2_mean is not None and trust_mean is not None) else None,
                "verify_p50_ms": round(_percentile(latencies, 50), 2),
                "verify_p95_ms": round(_percentile(latencies, 95), 2),
                "verify_mean_ms": round(statistics.mean(latencies), 2),
                "verify_std_ms": round(statistics.stdev(latencies), 2) if len(latencies) > 1 else 0.0,
                "tokens_canonical": tok_can,
                "tokens_pypdf": tok_pypdf,
                "tokens_pymupdf4llm": tok_4llm,
                "token_savings_vs_pypdf_pct": sav_vs_pypdf,
                "token_savings_vs_pymupdf4llm_pct": sav_vs_4llm,
                "chunk_count": len(chunks),
                "avg_words_per_chunk": avg_words,
            })

    summary = {
        "token_method": TOKEN_METHOD,
        "build_warmup_runs_per_doc": warmup_runs if not skip_build else 0,
        "build_runs_per_doc": runs_per_build if not skip_build else 0,
        "verify_iterations_per_doc": verify_iters,
        "overall_verify_p50_ms": round(_percentile(all_verify_ms, 50), 2),
        "overall_verify_p95_ms": round(_percentile(all_verify_ms, 95), 2),
        "overall_verify_mean_ms": round(statistics.mean(all_verify_ms), 2) if all_verify_ms else 0.0,
        "overall_verify_std_ms": round(statistics.stdev(all_verify_ms), 2) if len(all_verify_ms) > 1 else 0.0,
        "documents": rows,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    out_md.write_text(render_performance_md(summary), encoding="utf-8")
    return summary


def render_performance_md(summary: Dict[str, Any]) -> str:
    lines = [
        "# Performance & Overhead Benchmark (`pdf-ai-trust`)",
        "",
        f"- **Tokenization**: `{summary['token_method']}`",
        f"- **Build Protocol**: `{summary.get('build_warmup_runs_per_doc', 0)}` discarded warm-up + `{summary['build_runs_per_doc']}` timed runs/doc (mean ± std dev)",
        f"- **Gateway Verify Iterations / Doc**: `{summary['verify_iterations_per_doc']}` (pure Python, no JVM)",
        f"- **Overall Verify Latency**: mean **{summary['overall_verify_mean_ms']:.2f} ± {summary.get('overall_verify_std_ms', 0.0):.2f} ms** | p50 **{summary['overall_verify_p50_ms']:.2f} ms** | p95 **{summary['overall_verify_p95_ms']:.2f} ms**",
        "",
        "## Build Time & Verification Latency",
        "",
        "| Document | `dita2pdf2` (s) | `dita2pdf-ai-trust` (s) | Delta (s) | Verify p50 (ms) | Verify p95 (ms) | Verify Mean ± SD (ms) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in summary["documents"]:
        b2 = f"{r['build_pdf2_s']:.2f} ± {r.get('build_pdf2_std_s', 0.0):.2f}" if r["build_pdf2_s"] is not None else "N/A"
        bt = f"{r['build_trust_s']:.2f} ± {r.get('build_trust_std_s', 0.0):.2f}" if r["build_trust_s"] is not None else "N/A"
        bd = f"{r['build_delta_s']:+.2f}" if r["build_delta_s"] is not None else "N/A"
        lines.append(
            f"| `{r['doc']}` | {b2} | {bt} | {bd} | {r['verify_p50_ms']:.2f} | {r['verify_p95_ms']:.2f} | {r['verify_mean_ms']:.2f} ± {r.get('verify_std_ms', 0.0):.2f} |"
        )

    lines += [
        "",
        "## Container Size Overhead",
        "",
        "| Document | Base PDF (B) | Sealed PDF (B) | `canonical-ai.md` (B) | `integrity-record.json` (B) | `.sig` (B) | Overhead (%) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in summary["documents"]:
        bp = f"{r['base_pdf_bytes']:,}" if r["base_pdf_bytes"] is not None else "N/A"
        lines.append(
            f"| `{r['doc']}` | {bp} | {r['pdf_bytes']:,} | {r['canonical_bytes']:,} | "
            f"{r['integrity_record_bytes']:,} | {r['signature_bytes']} | {r['size_overhead_pct']:+.1f}% |"
        )

    lines += [
        "",
        "## Token Efficiency & Chunking Stats",
        "",
        "| Document | `canonical-ai.md` Tokens | `pypdf` Tokens | `pymupdf4llm` Tokens | Savings vs `pypdf` | Savings vs `pymupdf4llm` | Chunks | Avg Words/Chunk |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in summary["documents"]:
        lines.append(
            f"| `{r['doc']}` | {r['tokens_canonical']:,} | {r['tokens_pypdf']:,} | {r['tokens_pymupdf4llm']:,} | "
            f"{r['token_savings_vs_pypdf_pct']:+.1f}% | {r['token_savings_vs_pymupdf4llm_pct']:+.1f}% | "
            f"{r['chunk_count']} | {r['avg_words_per_chunk']:.1f} |"
        )

    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure build time, verify latency, size overhead, token savings, and chunking stats.")
    parser.add_argument("--runs", type=int, default=3, help="Number of timed build runs per doc (default: 3)")
    parser.add_argument("--warmup", type=int, default=1, help="Number of discarded warm-up builds per doc (default: 1)")
    parser.add_argument("--verify-iters", type=int, default=50, help="Verify iterations per doc (default: 50)")
    parser.add_argument("--skip-build", action="store_true", help="Skip DITA-OT build timing")
    parser.add_argument("--out-json", type=Path, default=REPO_ROOT / "evaluation" / "performance.json")
    parser.add_argument("--out-md", type=Path, default=REPO_ROOT / "evaluation" / "performance.md")
    args = parser.parse_args()

    summary = run_performance_benchmark(
        runs_per_build=args.runs,
        warmup_runs=args.warmup,
        verify_iters=args.verify_iters,
        out_json=args.out_json,
        out_md=args.out_md,
        skip_build=args.skip_build,
    )
    print(
        f"Performance complete: overall verify mean={summary['overall_verify_mean_ms']:.2f}±{summary['overall_verify_std_ms']:.2f}ms "
        f"p50={summary['overall_verify_p50_ms']:.2f}ms p95={summary['overall_verify_p95_ms']:.2f}ms"
    )
    print(f"Wrote {args.out_json} and {args.out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
