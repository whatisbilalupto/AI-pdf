"""Generate crisp architecture diagrams for test-corpus/03-figure-footnote-heavy."""

from __future__ import annotations

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def _box(ax, x, y, w, h, title, sub, fc="#EEF4FA", ec="#1F4E79"):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.04",
        facecolor=fc,
        edgecolor=ec,
        linewidth=1.5,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center", fontsize=9, fontweight="bold", color="#102A43")
    ax.text(x + w / 2, y + h * 0.30, sub, ha="center", va="center", fontsize=7.5, color="#334E68")


def _arrow(ax, x1, y1, x2, y2, label=""):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.22,head_length=0.36", color="#243B53", lw=1.4),
    )
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.05, label, ha="center", va="bottom", fontsize=7.2, color="#243B53")


def make_trust_pipeline(out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8.2, 2.7), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.0)
    ax.axis("off")

    _box(ax, 0.25, 0.9, 1.9, 1.2, "DITA-OT 4.4.2", "_MERGED.xml\n(Pre-Layout)", "#EBF8FF", "#2B6CB0")
    _box(ax, 2.65, 1.5, 2.0, 1.0, "Apache FOP", "PDF/A-3b\nVisual Layer", "#F7FAFC", "#2D3748")
    _box(ax, 2.65, 0.25, 2.0, 1.0, "XSLT 3.0", "canonical-ai.md\nCompact GFM", "#E6FFFA", "#234E52")
    _box(ax, 5.2, 0.9, 2.0, 1.2, "PDFBox 3.0.8", "JCS + Ed25519\nByte Seal", "#FFF5F5", "#9B2C2C")
    _box(ax, 7.75, 0.9, 2.0, 1.2, "Python Gateway", "6-Stage Verify\npayload_for_llm", "#C6F6D5", "#22543D")

    _arrow(ax, 2.17, 1.75, 2.63, 2.0, "FO")
    _arrow(ax, 2.17, 1.25, 2.63, 0.75, "XSL")
    _arrow(ax, 4.67, 2.0, 5.18, 1.65, "")
    _arrow(ax, 4.67, 0.75, 5.18, 1.25, "")
    _arrow(ax, 7.22, 1.5, 7.73, 1.5, "/AF")

    ax.text(5.0, 2.75, "End-to-End DITA-OT to Verification Gateway Trust Pipeline", ha="center", va="center", fontsize=10.5, fontweight="bold", color="#102A43")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def make_byte_seal_layout(out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8.2, 2.2), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.4)
    ax.axis("off")

    segments = [
        (0.3, 3.0, "P[0 : a0]", "Catalog, Pages, Fonts,\nXMP, canonical-ai.md", "#C6F6D5", "#22543D"),
        (3.35, 1.85, "P[a0 : a1]", "integrity-record.json\n(Uncompressed JCS)", "#FED7D7", "#9B2C2C"),
        (5.25, 1.45, "P[a1 : b0]", "Intermediate PDF\nObjects", "#C6F6D5", "#22543D"),
        (6.75, 1.25, "P[b0 : b1]", "64B .sig\n(Ed25519)", "#FED7D7", "#9B2C2C"),
        (8.05, 1.65, "P[b1 : L]", "xref Table &\n%%EOF Trailer", "#C6F6D5", "#22543D"),
    ]
    for x, w, title, sub, fc, ec in segments:
        _box(ax, x, 0.55, w, 1.05, title, sub, fc, ec)

    ax.text(5.0, 2.0, "Whole-PDF Byte-Range Sealing Intervals (P_sealed = Green Concatenated Slices)", ha="center", va="center", fontsize=10, fontweight="bold", color="#102A43")
    ax.text(5.0, 0.2, "Red intervals are excluded from H_pdf and resolved strictly via PDF xref table offsets", ha="center", va="center", fontsize=7.8, style="italic", color="#486581")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def make_chunking_flow(out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8.2, 2.4), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.6)
    ax.axis("off")

    _box(ax, 0.25, 0.75, 1.65, 1.05, "Strip YAML", "Remove ---\nfrontmatter", "#EDF2F7", "#2D3748")
    _box(ax, 2.2, 0.75, 1.7, 1.05, "Breadcrumbs", "Inject [Context:\nH1 > H2 > H3]", "#EBF8FF", "#2B6CB0")
    _box(ax, 4.2, 0.75, 1.75, 1.05, "Table Split", "Repeat header\n+ |-|-| rows", "#FEFCBF", "#744210")
    _box(ax, 6.25, 0.75, 1.65, 1.05, "Atomic Units", "Protect code\n& step lists", "#E6FFFA", "#234E52")
    _box(ax, 8.2, 0.75, 1.55, 1.05, "Footnotes", "Co-locate [^n]\ndefinitions", "#FAF5FF", "#553C9A")

    _arrow(ax, 1.92, 1.27, 2.18, 1.27)
    _arrow(ax, 3.92, 1.27, 4.18, 1.27)
    _arrow(ax, 5.97, 1.27, 6.23, 1.27)
    _arrow(ax, 7.92, 1.27, 8.18, 1.27)

    ax.text(5.0, 2.25, "Structure-Aware Markdown Chunking Flow (gateway/chunker.py)", ha="center", va="center", fontsize=10.5, fontweight="bold", color="#102A43")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    img_dir = root / "test-corpus" / "03-figure-footnote-heavy" / "images"
    make_trust_pipeline(img_dir / "trust_pipeline.png")
    make_byte_seal_layout(img_dir / "byte_seal_layout.png")
    make_chunking_flow(img_dir / "chunking_flow.png")
    print(f"Generated 3 diagrams in {img_dir}")


if __name__ == "__main__":
    main()
