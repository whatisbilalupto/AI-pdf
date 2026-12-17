"""Generate crisp technical architecture diagrams for DITA test corpora."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def _draw_box(ax, x, y, w, h, title, subtitle="", facecolor="#EEF4FA", edgecolor="#1F4E79"):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.03",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=1.6
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.63, title, ha="center", va="center",
                fontsize=9.5, fontweight="bold", color="#102A43")
        ax.text(x + w / 2, y + h * 0.30, subtitle, ha="center", va="center",
                fontsize=7.8, color="#334E68")
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=9.5, fontweight="bold", color="#102A43")


def _draw_arrow(ax, x1, y1, x2, y2, label=""):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.25,head_length=0.4",
                        color="#243B53", lw=1.4)
    )
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.03, label,
                ha="center", va="bottom", fontsize=7.5, color="#243B53")


def make_compliance_escrow_flow(out_path: Path):
    fig, ax = plt.subplots(figsize=(8.2, 2.8), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.2)
    ax.axis("off")

    _draw_box(ax, 0.3, 1.0, 2.0, 1.2, "Telemetry Collector", "60s Synthetic Probes\n(3 Regions)", "#EBF8FF", "#2B6CB0")
    _draw_box(ax, 2.8, 1.0, 2.1, 1.2, "Ed25519 Signer", "SHA-256 + HSM Key\n(key_id pinned)", "#EDF2F7", "#2D3748")
    _draw_box(ax, 5.4, 1.0, 2.1, 1.2, "Sovereign Vault", "Frankfurt / Zurich\nFIPS 140-3 L3", "#E6FFFA", "#234E52")
    _draw_box(ax, 7.9, 1.0, 1.8, 1.2, "External Auditor", "DORA / SOC-2\nVerify Only", "#FAF5FF", "#553C9A")

    _draw_arrow(ax, 2.32, 1.6, 2.78, 1.6, "JSON")
    _draw_arrow(ax, 4.92, 1.6, 5.38, 1.6, ".sig")
    _draw_arrow(ax, 7.52, 1.6, 7.88, 1.6, "Read")

    ax.text(5.0, 2.85, "Dual-Custody Regulatory Evidence Escrow Flow",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#102A43")
    ax.text(5.0, 0.35, "Immutable audit evidence binding across eu-central-1 and eu-zurich-1 sovereign boundaries",
            ha="center", va="center", fontsize=8, style="italic", color="#486581")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def make_liability_waterfall(out_path: Path):
    fig, ax = plt.subplots(figsize=(8.0, 3.0), dpi=200)
    tiers = ["Standard Cap\n(General Claims)", "Super-Cap\n(GDPR / DORA)", "Uncapped Indemnity\n(IP / Gross Neg.)"]
    values = [1.5, 3.0, 5.0]
    colors = ["#4299E1", "#ED8936", "#E53E3E"]
    bars = ax.barh(tiers, values, color=colors, height=0.52, edgecolor="#1A202C", linewidth=1.0)
    labels = ["1.5x Trailing 12-Mo Fees", "Max(3.0x Fees, EUR 12.5M)", "Statutory / Uncapped Carve-Out"]
    for bar, lbl in zip(bars, labels):
        ax.text(bar.get_width() + 0.12, bar.get_y() + bar.get_height() / 2, lbl,
                va="center", ha="left", fontsize=8.5, fontweight="bold", color="#1A202C")
    ax.set_xlim(0, 8.2)
    ax.set_xlabel("Relative Liability Escalation Multiplier", fontsize=8.5)
    ax.set_title("Contractual Liability Escalation Waterfall", fontsize=10.5, fontweight="bold", color="#102A43")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.35)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def make_four_layer_arch(out_path: Path):
    fig, ax = plt.subplots(figsize=(8.4, 3.6), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.2)
    ax.axis("off")

    _draw_box(ax, 0.3, 1.5, 2.0, 1.3, "DITA-OT Source", "_MERGED.xml\n(Pre-Layout Tree)", "#EBF8FF", "#2B6CB0")
    _draw_box(ax, 2.9, 2.5, 2.3, 1.1, "Layer 1: Visible PDF", "Apache FOP 2.11\nPDF/A-3b Rendered", "#F7FAFC", "#2D3748")
    _draw_box(ax, 2.9, 0.6, 2.3, 1.2, "Layer 2: Canonical AI", "canonical-ai.md\n(/AFRelationship /Alternative)", "#E6FFFA", "#234E52")
    _draw_box(ax, 5.8, 2.5, 2.1, 1.1, "Layer 3: Integrity", "integrity-record.json\n+ Ed25519 .sig (/Data)", "#FFF5F5", "#9B2C2C")
    _draw_box(ax, 5.8, 0.6, 2.1, 1.2, "Layer 4: Manifest", "negotiation-manifest\nCapabilities (/Data)", "#FEFCBF", "#744210")
    _draw_box(ax, 8.3, 1.4, 1.5, 1.4, "PDF/A-3\nContainer", "PDFBox 3.0.8\n/AF Catalog", "#FAF5FF", "#553C9A")

    _draw_arrow(ax, 2.32, 2.35, 2.88, 3.0, "FO")
    _draw_arrow(ax, 2.32, 1.95, 2.88, 1.2, "XSLT")
    _draw_arrow(ax, 5.22, 3.05, 5.78, 3.05, "H_vis")
    _draw_arrow(ax, 5.22, 1.2, 5.78, 2.75, "H_can")
    _draw_arrow(ax, 6.85, 1.82, 6.85, 2.48, "H_man")
    _draw_arrow(ax, 7.92, 3.0, 8.28, 2.3, "")
    _draw_arrow(ax, 7.92, 1.2, 8.28, 1.8, "")

    ax.text(5.0, 3.95, "Four-Layer PDF/A-3 Associated Files (/AF) Packaging Pipeline",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#102A43")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def make_gateway_fsm(out_path: Path):
    fig, ax = plt.subplots(figsize=(8.4, 3.0), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.4)
    ax.axis("off")

    _draw_box(ax, 0.2, 1.5, 1.7, 1.1, "Extract /AF", "PDFBox / PyPDF\nStreams", "#EDF2F7", "#2D3748")
    _draw_box(ax, 2.3, 1.5, 1.9, 1.1, "Ed25519 Verify", "Pinned PubKey\n+ key_id match", "#EBF8FF", "#2B6CB0")
    _draw_box(ax, 4.6, 1.5, 1.9, 1.1, "SHA-256 Bind", "H_vis + H_can\n+ H_man", "#E6FFFA", "#234E52")
    _draw_box(ax, 6.9, 1.5, 1.6, 1.1, "Negotiate", "Schema + Caps\nPolicy Check", "#FEFCBF", "#744210")
    _draw_box(ax, 8.8, 1.5, 1.0, 1.1, "TRUSTED", "Ingest MD", "#C6F6D5", "#22543D")

    _draw_box(ax, 2.3, 0.2, 1.9, 0.75, "TRUST_REVOKED", "Bad Signature", "#FED7D7", "#9B2C2C")
    _draw_box(ax, 4.6, 0.2, 1.9, 0.75, "REJECTED", "Hash Mismatch", "#FED7D7", "#9B2C2C")
    _draw_box(ax, 6.9, 0.2, 2.2, 0.75, "CONTROLLED_FALLBACK", "Version / Cap Mismatch", "#FEEBC8", "#7B341E")

    _draw_arrow(ax, 1.92, 2.05, 2.28, 2.05, "")
    _draw_arrow(ax, 4.22, 2.05, 4.58, 2.05, "OK")
    _draw_arrow(ax, 6.52, 2.05, 6.88, 2.05, "OK")
    _draw_arrow(ax, 8.52, 2.05, 8.78, 2.05, "OK")

    _draw_arrow(ax, 3.25, 1.48, 3.25, 0.97, "Fail")
    _draw_arrow(ax, 5.55, 1.48, 5.55, 0.97, "Fail")
    _draw_arrow(ax, 7.70, 1.48, 7.70, 0.97, "Mismatch")

    ax.text(5.0, 3.05, "VERIFY -> TRUST -> LLM INGEST Deterministic Gateway Pipeline",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#102A43")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)


def main():
    root = Path(__file__).resolve().parent.parent
    make_compliance_escrow_flow(root / "test-corpus/03-figures-footnotes/images/compliance_escrow_flow.png")
    make_liability_waterfall(root / "test-corpus/03-figures-footnotes/images/liability_waterfall.png")
    make_four_layer_arch(root / "test-corpus/04-enterprise-mixed/images/four_layer_architecture.png")
    make_gateway_fsm(root / "test-corpus/04-enterprise-mixed/images/gateway_state_machine.png")
    print("Generated all 4 corpus diagrams successfully.")


if __name__ == "__main__":
    main()
