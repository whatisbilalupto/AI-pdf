#!/usr/bin/env python3
"""Generate IEEE Access-ready vector PDF (and PNG preview) figures from evaluation JSON outputs."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


REPO_ROOT = Path(__file__).resolve().parent.parent
RESULTS_JSON = REPO_ROOT / "evaluation" / "results.json"
PERF_JSON = REPO_ROOT / "evaluation" / "performance.json"
OUT_DIR = REPO_ROOT / "paper" / "figures"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 7.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def _save(fig: plt.Figure, stem: str) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT_DIR / f"{stem}.png", bbox_inches="tight", dpi=200)
    plt.close(fig)


def make_fig1_parser_fidelity(results: dict) -> None:
    agg = results["aggregate_parser_metrics"]
    qa = results["qa_summary"]
    methods = list(agg.keys())
    labels = ["canonical-ai.md\n(Ours)" if m == "canonical-ai.md" else m for m in methods]

    lev = [agg[m]["mean_levenshtein"] * 100.0 for m in methods]
    tbl = [agg[m]["table_cell_accuracy_pct"] for m in methods]
    fn = [agg[m]["footnote_binding_pct"] for m in methods]
    qa_acc = [qa[m]["accuracy_pct"] for m in methods]

    x = np.arange(len(methods))
    w = 0.2
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    b1 = ax.bar(x - 1.5 * w, lev, w, label="Norm. Levenshtein (%)", color="#2B6CB0")
    b2 = ax.bar(x - 0.5 * w, tbl, w, label="Table Cell Acc. (%)", color="#2F855A")
    b3 = ax.bar(x + 0.5 * w, fn, w, label="Footnote Binding (%)", color="#DD6B20")
    b4 = ax.bar(x + 1.5 * w, qa_acc, w, label="56-Q Q&A Acc. (%)", color="#6B46C1")

    for bars in (b1, b2, b3, b4):
        for bar in bars:
            h = bar.get_height()
            if h >= 10:
                ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.0f}", ha="center", va="bottom", fontsize=5.8)
            else:
                ax.text(bar.get_x() + bar.get_width() / 2, 1.5, f"{h:.0f}", ha="center", va="bottom", fontsize=5.8)

    ax.set_ylabel("Score (%)")
    ax.set_ylim(0, 114)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.15), frameon=False)
    _save(fig, "fig1_parser_fidelity")


def make_fig2_token_efficiency(perf: dict) -> None:
    docs = perf["documents"]
    short_names = {
        "01-simple-narrative": "01-Narrative\nPolicy",
        "02-complex-cals-tables-footnotes": "02-CALS/Code\nAudit",
        "02-table-heavy": "02-Table\nHeavy",
        "03-figure-footnote-heavy": "03-Figure &\nFootnote",
    }
    labels = [short_names.get(d["doc"], d["doc"]) for d in docs]
    tok_can = [d["tokens_canonical"] for d in docs]
    tok_pypdf = [d["tokens_pypdf"] for d in docs]
    tok_4llm = [d["tokens_pymupdf4llm"] for d in docs]
    sav_4llm = [d["token_savings_vs_pymupdf4llm_pct"] for d in docs]

    x = np.arange(len(docs))
    w = 0.25
    fig, ax = plt.subplots(figsize=(6.8, 3.0))
    ax.bar(x - w, tok_can, w, label="canonical-ai.md (compact GFM)", color="#2F855A")
    ax.bar(x, tok_pypdf, w, label="pypdf", color="#718096")
    bars_4llm = ax.bar(x + w, tok_4llm, w, label="pymupdf4llm", color="#C53030")

    for i, bar in enumerate(bars_4llm):
        h = bar.get_height()
        ax.text(
            x[i],
            max(tok_can[i], tok_pypdf[i], h) + 55,
            f"-{sav_4llm[i]:.1f}% vs\npymupdf4llm",
            ha="center",
            va="bottom",
            fontsize=6.2,
            color="#22543D",
            fontweight="bold",
        )

    ax.set_ylabel("Tokens (tiktoken cl100k_base)")
    ax.set_ylim(0, max(tok_4llm) * 1.24)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.15), frameon=False)
    _save(fig, "fig2_token_efficiency")


def make_fig3_latency_overhead(perf: dict) -> None:
    docs = perf["documents"]
    labels = ["01-Policy", "02-Audit", "02-Tables", "03-Figs/Fn"]
    x = np.arange(len(docs))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9))

    # Panel A: Verification Latency
    p50 = [d["verify_p50_ms"] for d in docs]
    p95 = [d["verify_p95_ms"] for d in docs]
    mean = [d["verify_mean_ms"] for d in docs]
    w = 0.25
    ax1.bar(x - w, p50, w, label="p50", color="#2B6CB0")
    ax1.bar(x, mean, w, label="Mean", color="#319795")
    ax1.bar(x + w, p95, w, label="p95", color="#DD6B20")
    ax1.axhline(perf["overall_verify_mean_ms"], color="#1A202C", linestyle=":", linewidth=1.0, label=f"All Mean ({perf['overall_verify_mean_ms']:.1f} ms)")
    ax1.set_title("(a) Pure-Python Verify Latency")
    ax1.set_ylabel("Milliseconds (ms)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylim(0, max(p95) * 1.32)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(ncol=2, loc="upper left", frameon=False, fontsize=6.5)

    # Panel B: Stacked Container Size (Base PDF vs Fixed Archival/AF Delta)
    base_kb = [d["base_pdf_bytes"] / 1024.0 for d in docs]
    delta_kb = [(d["pdf_bytes"] - d["base_pdf_bytes"]) / 1024.0 for d in docs]
    pct = [d["size_overhead_pct"] for d in docs]
    ax2.bar(x, base_kb, 0.52, label="Base pdf2 PDF (KB)", color="#A0AEC0")
    ax2.bar(x, delta_kb, 0.52, bottom=base_kb, label="PDF/A-3b Fonts + /AF (KB)", color="#2B6CB0")
    for i in range(len(docs)):
        top = base_kb[i] + delta_kb[i]
        ax2.text(x[i], top + 5, f"+{pct[i]:.1f}%", ha="center", va="bottom", fontsize=6.5, fontweight="bold", color="#1A365D")
    ax2.set_title("(b) Container Size Breakdown")
    ax2.set_ylabel("Kilobytes (KB)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylim(0, max(b + d for b, d in zip(base_kb, delta_kb)) * 1.18)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=False, fontsize=6.5)

    fig.tight_layout(w_pad=2.0)
    _save(fig, "fig3_latency_overhead")


def main() -> None:
    results = json.loads(RESULTS_JSON.read_text(encoding="utf-8"))
    perf = json.loads(PERF_JSON.read_text(encoding="utf-8"))
    make_fig1_parser_fidelity(results)
    make_fig2_token_efficiency(perf)
    make_fig3_latency_overhead(perf)
    print(f"Generated 3 vector PDF (+ PNG) figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
