# `pdf-ai-trust` — Machine-Authoritative, Verifiable AI PDFs for DITA-OT

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](plugins/com.bilal.dita.pdf-ai-trust/LICENSE)
[![DITA-OT](https://img.shields.io/badge/DITA--OT-%3E%3D%204.0.0%20(tested%204.4.2)-brightgreen.svg)](plugins/com.bilal.dita.pdf-ai-trust/plugin.xml)
[![PDF/A-3b](https://img.shields.io/badge/veraPDF%20PDF%2FA--3b-6%2F6%20Compliant-success.svg)](paper-results/verapdf_report.json)
[![Security Challenges](https://img.shields.io/badge/Security%20Suite-7%2F7%20Passed-success.svg)](tests/test_challenges.py)

**`com.bilal.dita.pdf-ai-trust`** is a DITA Open Toolkit (DITA-OT) plugin, Java PDFBox 3.0.8 container embedder, pure-Python verification gateway, and empirical IEEE benchmark suite that turns archival enterprise PDFs into **Machine-Authoritative, Verifiable AI PDFs**.

Instead of forcing downstream Retrieval-Augmented Generation (RAG) and AI agent pipelines to scrape paginated visual glyphs, `pdf-ai-trust` embeds a deterministic, pre-layout **Canonical AI Layer (`canonical-ai.md`)** inside strict **ISO 19005-3 (PDF/A-3b)** Associated Files (`/AF`), cryptographically sealed to the complete visual PDF byte stream with **SHA-256**, **RFC 8785 (JCS)** canonical JSON, and **Ed25519** signatures.

---

## 1. Overview & The Problem ("Visual Truth vs. Machine Truth")

Portable Document Format (PDF) was engineered to guarantee visual fidelity across screens and printers—not deterministic semantic representation for software consumers. During XSL-FO / Apache FOP pagination, logical XML hierarchy, multi-row CALS table column spans, figure-to-caption identifiers, and footnote linkage are flattened into 2D glyph placement coordinates.

Consequently, enterprise AI pipelines face two systemic failures:

1. **Multiple Machine Truths (Parser Divergence)**: Feeding the *exact same PDF* to `pypdf`, `pdfplumber`, `PyMuPDF`, `pymupdf4llm`, or neural layout extractors produces divergent token sequences—splitting table cells across lines (down to **0.869** normalized Levenshtein similarity) and breaking inline footnote bindings.
2. **The Enterprise Trust Gap**: Post-hoc PDF extraction produces *inferred meaning* with zero cryptographic proof that the text fed to an LLM matches what human signers see, leaving pipelines blind to opaque rectangle overlays, incremental PDF shadow appends, and tampered attachments.

`pdf-ai-trust` resolves both problems at publication time by binding **visual truth** and **machine truth** from the same authoritative XML build into one self-verifying PDF/A-3b artifact.

### System Architecture

```mermaid
flowchart LR
    subgraph Container["PDF/A-3b Document Container (/AF Catalog)"]
        L1["<b>Layer 1: Human-Visible PDF/A-3b</b><br/>Apache FOP pages, embedded DejaVu fonts, direct bboxes"]
        L2["<b>Layer 2: Canonical AI (/Alternative)</b><br/>canonical-ai.md (YAML + compact GFM)"]
        L3["<b>Layer 3: Integrity & Sig (/Data)</b><br/>Uncompressed RFC 8785 JCS + 64B Ed25519 .sig"]
        L4["<b>Layer 4: Negotiation Manifest (/Data)</b><br/>negotiation-manifest.json (REJECT_ON_MISMATCH)"]
    end

    subgraph Gateway["Pure-Python Verification Gateway (VERIFY -> TRUST -> LLM INGEST)"]
        S1["<b>Stage 1-3: Anti-Shadow & Auth</b><br/>Unique /AF via xref, 64B .sig, JCS exact, pinned key_id + Ed25519"]
        S2["<b>Stage 4: Whole-PDF Byte Seal</b><br/>SHA-256(P_sealed), H_can, H_man, H_bind"]
        S3["<b>Stage 5: Negotiate</b><br/>Schema 1.0.0 & Capabilities"]
        OK(["<b>TRUSTED</b><br/>Strip YAML -> payload_for_llm"])
        R1["TRUST_REVOKED / REJECTED"]
        R2["REJECTED"]
        R3["CONTROLLED_FALLBACK"]
    end

    L2 --> S1
    L3 --> S1
    L4 --> S1
    L1 -->|"Whole-PDF byte stream P_sealed"| S2
    S1 --> S2 --> S3 --> OK
    S1 -.->|"Bad sig / duplicate /AF / JCS pad"| R1
    S2 -.->|"Visual overlay / byte edit"| R2
    S3 -.->|"Version / capability mismatch"| R3
```

```text
+---------------------------------------------------+     +--------------------------------------------------------+
| PDF/A-3b Container (Document Catalog /AF Array)   |     | Pure-Python Verification Gateway (gateway/verify_gateway) |
+---------------------------------------------------+     +--------------------------------------------------------+
| [1] Human-Visible PDF/A-3b (Apache FOP + PDFBox)  |---->| Stage 1-3: /Catalog->/AF->xref unique spans, 64B .sig, |
| [2] canonical-ai.md           (/AFRelationship    |     |            strict RFC 8785 JCS, pinned Ed25519 Verify  |
|                                /Alternative)      |     |   `-- fail --> TRUST_REVOKED / REJECTED                 |
| [3] integrity-record.json     (/Data, raw stream) |---->| Stage 4:   Whole-PDF SHA-256(P_sealed) + H_can + H_man |
|     integrity-record.sig      (/Data, 64B raw)    |     |            + whole_document_binding_sha256             |
| [4] negotiation-manifest.json (/Data, Flate)      |     |   `-- fail --> REJECTED                                |
+---------------------------------------------------+     | Stage 5:   Schema ("1.0.0") & Capability Enforcement   |
                                                          |   `-- fail --> CONTROLLED_FALLBACK                     |
                                                          | Stage 6:   TRUSTED -> strip YAML -> payload_for_llm    |
                                                          +--------------------------------------------------------+
```

---

## 2. How It Works (Deep Dive)

### Four-Layer PDF/A-3b Container
Per ISO 19005-3 (`/AF` array in the Document Catalog and `/Names/EmbeddedFiles` name tree), `PdfAiTrustEmbedder` registers four synchronized files:

| Layer | Filename | `/AFRelationship` | Compression | MIME Subtype | Purpose |
|---|---|---|---|---|---|
| 1 | *(Main PDF body)* | — | Flate streams | PDF/A-3b | Human-visible archival pages with embedded DejaVu TrueType fonts & XMP metadata |
| 2 | `canonical-ai.md` | `/Alternative` | Flate | `text/markdown` | Deterministic pre-layout YAML + compact GitHub-Flavored Markdown |
| 3a | `integrity-record.json` | `/Data` | **Uncompressed** | `application/json` | RFC 8785 (JCS) record storing hashes, `key_id`, `sealing_mode`, and provenance |
| 3b | `integrity-record.sig` | `/Data` | **Uncompressed** | `application/octet-stream` | Raw 64-byte Ed25519 signature over `integrity-record.json` |
| 4 | `negotiation-manifest.json` | `/Data` | Flate | `application/json` | Supported schema versions, required capabilities, and fallback policy |

### Build-Time Pipeline (DITA-OT 4.4.2 + PDFBox 3.0.8)
Defined in [`plugins/com.bilal.dita.pdf-ai-trust/build_pdf-ai-trust.xml`](plugins/com.bilal.dita.pdf-ai-trust/build_pdf-ai-trust.xml) (`dita2pdf-ai-trust` extending `pdf2`):

1. **Human-Visible PDF Generation (`dita2pdf2`)**: Apache FOP renders the resolved DITA map using [`cfg/fop.xconf`](plugins/com.bilal.dita.pdf-ai-trust/cfg/fop.xconf) with embedded DejaVu Sans, Serif, and Sans Mono TrueType fonts.
2. **Pre-Layout XSLT 3.0 Canonicalization ([`xsl/dita2canonical-md.xsl`](plugins/com.bilal.dita.pdf-ai-trust/xsl/dita2canonical-md.xsl))**: Runs directly on DITA-OT's merged intermediate tree (`_MERGED.xml`) *before* pagination:
   - Expands CALS `<tgroup>` / `colspec` / `namest` / `nameend` / `morerows` spans plus `<simpletable>`, `<properties>`, and `<dl>` into compact, single-header GFM pipe tables (`|col1|col2|` and `|-|-|` without padding spaces, cutting token bloat).
   - Preserves bound figure captions (`![caption](fig-id)`), synchronized inline footnotes (`[^n]` + bottom definitions, stripping DITA-OT `_Connect_42_` merge prefixes), and typed fenced code blocks.
   - Strips visual layout noise (`opentopic:map` TOC trees, running headers/footers, page numbers, index terms, draft comments, tooltips, and soft hyphens) and emits YAML provenance frontmatter (`schema_version`, `doc_id`, `title`, `dita_ot_version`).
3. **PDF/A-3b Embedding & Sealing ([`PdfAiTrustEmbedder.java`](embedder/src/main/java/com/bilal/dita/aitrust/PdfAiTrustEmbedder.java))**:
   - **`sanitizePdfA3Boxes`**: Unwraps indirect `COSObject` coordinates inside `/MediaBox`, `/CropBox`, `/BBox`, and annotation `/Rect` arrays into fresh direct `COSFloat` values—eliminating ISO 19005-3 Clause 6.1.13 `COSIndirect` violations in Apache FOP output.
   - **XMP Extension Schemas**: Attaches PDF/A-3b identification metadata (`PDFAIdentificationSchema`) and embeds all `/AF` associated files.
   - **Two-Pass Whole-PDF Byte-Range Sealing (`whole-pdf-byterange-v1`)**: Serializes the container once with fixed-length equal-size placeholders for `integrity-record.json` (initialized with `64`-char zero hex digests) and `integrity-record.sig` (`64`-byte `SIG_PLACEHOLDER`), computes the excluded byte hash over the remaining container bytes, writes exact RFC 8785 JCS JSON + Ed25519 signature bytes in-place, preserving every PDF object byte offset and `xref` table.

### Cryptographic Model & Anti-Shadow Security
Let $P \in \{0,\dots,255\}^L$ be the serialized PDF bytes and $[a_0, a_1)$, $[b_0, b_1)$ be the exact stream intervals of the uncompressed `integrity-record.json` and `integrity-record.sig` streams. Defining the excluded container sequence:

$$P_{\text{sealed}} = P[0:a_0] \parallel P[a_1:b_0] \parallel P[b_1:L]$$

the embedder computes four lowercase SHA-256 digests (`FIPS 180-4`) over $P_{\text{sealed}}$, `canonical-ai.md` ($B_{\text{can}}$), and `negotiation-manifest.json` ($B_{\text{man}}$):

$$H_{\text{pdf}} = \mathrm{SHA256}(P_{\text{sealed}}), \quad H_{\text{can}} = \mathrm{SHA256}(B_{\text{can}}), \quad H_{\text{man}} = \mathrm{SHA256}(B_{\text{man}})$$

$$H_{\text{bind}} = \mathrm{SHA256}\!\left(H_{\text{pdf}} \parallel H_{\text{can}} \parallel H_{\text{man}}\right)$$

*Why whole-PDF byte sealing matters*: Hashing $P_{\text{sealed}}$ authenticates **every page content stream, vector path, opaque rectangle, image, font table, XMP record, Catalog entry, and `xref` trailer**—completely closing visual overlay spoofing (Challenge 5) and incremental appends, while letting consumers verify in **~5–12 ms in pure Python** with zero JVM subprocess overhead.

Both Java (`PdfAiTrustEmbedder.rfc8785Canonicalize`) and Python (`verify_gateway.rfc8785_canonicalize`) implement **strict RFC 8785 (JCS)** UTF-16 code-unit key sorting and zero insignificant whitespace so `integrity-record.json` signatures match byte-for-byte across languages.

### Consumer Verification Gateway ([`gateway/verify_gateway.py`](gateway/verify_gateway.py))
`VerificationGateway.verify(pdf_path)` implements a **fail-closed 6-stage pipeline**:

1. **Authoritative `/AF` & Anti-Shadow Resolution (Stage 1)**: Traverses `/Catalog -> /AF`, enforces unique filenames and expected `/AFRelationship` (`/Alternative` or `/Data`), verifies `/EF /F == /EF /UF` indirect references, confirms uncompressed metadata streams, enforces exact `64`-byte `integrity-record.sig` length, and resolves $[a_0, a_1)$ and $[b_0, b_1)$ **strictly through the PDF `xref` table** (`_resolve_indirect_stream_span`, never scanning raw PDF bytes with naive substring search—blocking Challenge 6 earlier decoy byte-pattern injections).
2. **RFC 8785 (JCS) Strict Equality (Stage 2)**: Confirms raw stream slice `raw_pdf[a_0:a_1]` equals `rfc8785_canonicalize(record)` byte-for-byte with zero trailing padding (`REJECTED` on mismatch).
3. **Authentication First (Stage 3)**: Checks `signature_algorithm == "Ed25519"`, matches `key_id` (`SHA256(pk_SPKI)`) against pinned out-of-band public keys, and verifies `Ed25519_Verify(pk, sig, integrity-record.json)` *before* trusting any hashes or payloads (`TRUST_REVOKED` on failure).
4. **Whole-PDF Seal & Co-Binding (Stage 4)**: Recomputes `H_pdf`, `H_can`, `H_man`, and `H_bind` in pure Python (`REJECTED` on mismatch).
5. **Schema & Capability Negotiation (Stage 5)**: Validates `schema_version` (`"1.0.0"`) and ensures the consumer supports all `required_capabilities` (`["gfm_tables", "bound_captions", "semantic_footnotes"]`; returns `CONTROLLED_FALLBACK` per `REJECT_ON_MISMATCH`).
6. **Trusted Payload Release (Stage 6)**: Returns `TrustDecision.TRUSTED` with full `canonical_markdown` (provenance kept for audit logs) plus `payload_for_llm`, which strips the leading YAML frontmatter (`--- ... ---`) to eliminate metadata tokens from the LLM prompt window.

### Structure-Aware RAG Chunking ([`gateway/chunker.py`](gateway/chunker.py))
Once `payload_for_llm` is released, `chunk_markdown(text, max_words=320)` splits verified Markdown without external dependencies by tracking `#`/`##`/`###` headings, prepending `[Context: H1 > H2 > H3]` breadcrumbs to each chunk, repeating GFM table headers + `|-|-|` separators when oversized tables split between rows, protecting fenced code blocks and numbered step lists as atomic units, and appending `[Co-located Footnotes]` definitions for any `[^n]` markers referenced in that chunk.

---

## 3. Key Management & Enterprise Deployment

Private signing keys **never** enter the generated PDF or XMP metadata. Key loading in `PdfAiTrustEmbedder.resolveSigningKeys` follows a strict 3-tier priority order:

1. **CLI Property (Highest Priority)**: `-Dai.trust.private.key=/path/to/private.pem` (supports file path, raw PKCS#8 PEM string, or Base64 PKCS#8/raw 32-byte DER). Optional `-Dai.trust.issuer.url=https://trust.example.org/keys.json` embeds discovery metadata in `integrity-record.json`.
2. **Environment Variable (CI/CD Secrets)**: `AI_TRUST_PRIVATE_KEY` (used in [`.github/workflows/ci.yml`](.github/workflows/ci.yml)).
3. **Local Development Fallback**: Automatically generates and reuses an Ed25519 keypair under `keys/ai-trust-private.pem` + `keys/ai-trust-public.pem` (gitignored, overridable via `-Dai.trust.keys.dir`).

### Consumer Public Key Pinning
Verification consumers (`VerificationGateway`) resolve trusted publisher public keys via:
- `trusted_public_key_pem` / `trusted_public_key_path` (`--pubkey`),
- `AI_TRUST_PUBLIC_KEY` environment variable (PEM string or file path), or
- `keys_dir` (`--keys-dir`, defaulting to `keys/*.pem`, reading only `-----BEGIN PUBLIC KEY-----` blocks).

Every trusted public key is indexed by `key_id = SHA-256(SubjectPublicKeyInfo DER)`.

### Two-Tier Enterprise RAG Pattern
In heterogeneous enterprise RAG deployments, signed `/AF` containers act as a deterministic millisecond CPU fast-path for publisher-controlled PDFs, while unmanaged third-party PDFs automatically fall back to neural layout extractors such as `Docling` under explicit provenance tagging.

---

## 4. Quick Start & Usage (macOS, Linux & Windows)

### Prerequisites
- **Java 17+** (`temurin` / OpenJDK 17+) & **Apache Maven 3.9+**
- **Python 3.10+**
- **DITA-OT 4.4.2** (installed automatically under `.tools/dita-ot` by setup scripts)
- **veraPDF 1.30+** (for PDF/A-3b validation)
- *(Optional)* **Ollama** with `qwen2.5:7b-instruct-q4_K_M` and `llama3.1:8b-instruct-q4_K_M` for running the full 52-question Q&A sweep.

### Step 1: Build the Embedder & Install the DITA-OT Plugin

**macOS / Linux:**
```bash
mvn -f embedder/pom.xml -B clean package
mkdir -p plugins/com.bilal.dita.pdf-ai-trust/lib
cp embedder/target/pdf-ai-trust-embedder.jar plugins/com.bilal.dita.pdf-ai-trust/lib/pdf-ai-trust-embedder.jar
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt
python scripts/package_plugin.py
.tools/dita-ot/bin/dita install dist/com.bilal.dita.pdf-ai-trust.zip --force
```

**Windows (PowerShell):**
```powershell
.\scripts\setup_env.ps1
mvn -f embedder\pom.xml -B clean package
Copy-Item embedder\target\pdf-ai-trust-embedder.jar plugins\com.bilal.dita.pdf-ai-trust\lib\pdf-ai-trust-embedder.jar -Force
.\.venv\Scripts\python.exe scripts\package_plugin.py
.\.tools\dita-ot\bin\dita.bat install dist\com.bilal.dita.pdf-ai-trust.zip --force
```

### Step 2: Compile a DITA Map to a Verifiable AI PDF

```bash
# Uses local keys/ automatically in dev, or pass -Dai.trust.private.key=/path/to/key.pem
.tools/dita-ot/bin/dita -i test-corpus/02-complex-tables/manual.ditamap -f pdf-ai-trust -o out/02-complex-tables
```

### Step 3: Verify & Extract `payload_for_llm`

**CLI:**
```bash
python gateway/verify_gateway.py out/02-complex-tables/manual.pdf --pubkey keys/ai-trust-public.pem
```

**Python API:**
```python
from pathlib import Path
from gateway.verify_gateway import TrustDecision, VerificationGateway

gateway = VerificationGateway(trusted_public_key_path=Path("keys/ai-trust-public.pem"))
result = gateway.verify(Path("out/02-complex-tables/manual.pdf"))

if result.status == TrustDecision.TRUSTED:
    prompt_context = result.payload_for_llm   # YAML stripped; pure verified Markdown
    audit_metadata = result.integrity_record  # SHA-256 bindings, key_id, sealing_mode
else:
    raise RuntimeError(f"Ingestion blocked ({result.status.value}): {result.reason}")
```

### Reproducing Everything on macOS

Clone the repository and execute [`scripts/repro_mac.sh`](scripts/repro_mac.sh) to provision `.venv/`, DITA-OT 4.4.2, and veraPDF into `.tools/`, build the JAR, compile all 6 corpora (416 pages), pass all 7 security tests + `6/6` veraPDF PDF/A-3b audits, and regenerate empirical benchmark outputs to compare directly against the tracked Windows baseline in [`paper-results/`](paper-results/):

```bash
git clone https://github.com/whatisbilalupto/AI-pdf.git
cd AI-pdf
chmod +x scripts/repro_mac.sh
./scripts/repro_mac.sh
```

> By default, `./scripts/repro_mac.sh` detects whether Ollama is listening on `http://localhost:11434`. If unavailable, it passes `--skip-qa` and benchmarks all extractors, `veraPDF`, structural fidelity, and $N=30$ latency trials automatically.

---

## 5. Repository Layout

```text
pdf-ai-trust/
├── .github/workflows/                    # GitHub Actions (ci.yml + ci-ieee-benchmark.yml for 6-corpus & paper builds)
├── .gitattributes                        # Cross-platform LF/CRLF line-ending normalization
├── .gitignore                            # Excludes keys/, .tools/, .venv/, out/, dist/, target/, LaTeX temp files
├── requirements.txt                      # Pinned Python dependencies (pypdf, pdfplumber, pymupdf4llm, docling, ...)
├── plugins/com.bilal.dita.pdf-ai-trust/  # DITA-OT 4.4.2 plugin (transtype: pdf-ai-trust)
│   ├── plugin.xml                        # Plugin descriptor & CLI parameters
│   ├── build_pdf-ai-trust.xml            # Ant targets extending pdf2 -> XSLT -> PDFBox embedder
│   ├── xsl/dita2canonical-md.xsl         # Pre-layout _MERGED.xml -> compact YAML + GFM serializer
│   ├── cfg/fop.xconf & cfg/fonts/        # PDF/A-3b FOP configuration & embedded DejaVu TrueType fonts
│   └── README.md                         # Plugin-level reference documentation
├── embedder/                             # Java 17 + Maven + Apache PDFBox 3.0.8 + BouncyCastle embedder
│   ├── pom.xml
│   └── src/main/java/com/bilal/dita/aitrust/PdfAiTrustEmbedder.java
├── gateway/
│   ├── verify_gateway.py                 # Pure-Python 6-stage fail-closed Verification Gateway + CLI
│   └── chunker.py                        # Zero-dependency structure-aware Markdown chunker (breadcrumbs, tables, footnotes)
├── tests/
│   ├── test_challenges.py                # 7-scenario adversarial security & challenge test suite (pytest)
│   └── test_grader.py                    # Unit tests for hardened Q&A grading rules
├── benchmarks/                           # IEEE empirical evaluation suite & ground-truth datasets
│   ├── run_ieee_eval.py                  # Full extractor, veraPDF, N=30 latency, structural & Q&A evaluator
│   ├── grader.py                         # Hardened Q&A grader (word boundaries, Markdown escapes, negation-echo, units)
│   ├── bench_ingestion_speed.py          # Standalone Canonical vs. IBM Docling ingestion speed benchmark
│   ├── qa_ground_truth.json              # 52 visible-content Q&A benchmark items
│   └── structural_ground_truth.json      # 406 DITA table row & footnote ground-truth tuples
├── test-corpus/                          # 4 Controlled Enterprise DITA tiers (3–12p)
├── test-corpus-external/dita-ot-docs/    # External DITA-OT 4.4 docs (152p Reference & 238p User Guide)
├── registry/com.bilal.dita.pdf-ai-trust.json # DITA-OT Registry JSON manifest
├── scripts/
│   ├── setup_env.ps1                     # Self-contained Windows toolchain setup
│   ├── repro_mac.sh                      # One-command macOS reproduction pipeline
│   ├── package_plugin.py                 # Deterministic ZIP packager + registry SHA-256 updater
│   └── generate_corpus_images.py         # Generates vector diagram assets for test-corpus
├── paper/                                # IEEE conference paper (LaTeX source, 8-page PDF, 300-DPI figures)
│   ├── main.tex / references.bib / main.pdf
│   ├── figures/
│   └── RESPONSE_TO_REVIEWERS.md
└── paper-results/                        # Tracked Windows empirical snapshot (CSV, JSON, LaTeX, PNGs)
```

---

## 6. Empirical Benchmarks & Security Verification Summary

Evaluated across **6 DITA corpora totaling 416 pages** (4 Controlled Enterprise Tiers `01`–`04` of 3–12 pages + 2 External DITA-OT Manuals `05`–`06` of 238 and 152 pages) on an Intel Core i5-1135G7 (`15.79 GB` RAM, Windows 10, Python `3.10.11`, OpenJDK `17.0.21.1`). All metrics below come verbatim from [`paper-results/results_summary.csv`](paper-results/results_summary.csv), [`paper-results/aggregate_summary.json`](paper-results/aggregate_summary.json), [`paper-results/qa_summary.json`](paper-results/qa_summary.json), and [`paper-results/verapdf_report.json`](paper-results/verapdf_report.json).

### Token Efficiency, `/AF` Overhead, Structural Fidelity & Latency

| Corpus | Pages | Canon. (`o200k`) | vs.\ `pymupdf4llm` | vs.\ `Docling` | vs.\ `pdfplumber` Layout | `/AF` Overhead | Struct. Fid. (`Canon` / `Docling` / `4llm`) | JVM Ver. (ms) | Py Cold / Warm Med (IQR) ms |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `01` Policy | 3 | 264 | `-27.07%` | `-14.01%` | `-60.42%` | `+3.95%` | `N/A` (0+0 GT) | 840.2 | `5.3 (0.7)` / `4.6 (0.7)` |
| `02` Refinery | 6 | 2,197 | `-23.45%` | `-21.76%` | `-26.89%` | `+5.73%` | `100.0%` / `93.2%` / `22.7%` | 963.6 | `5.8 (0.5)` / `5.3 (0.7)` |
| `03` Compliance | 5 | 947 | `-32.60%` | `-7.79%` | `-44.94%` | `+2.05%` | `100.0%` / `100.0%` / `100.0%` | 738.8 | `6.6 (0.6)` / `6.1 (0.8)` |
| `04` Spec | 12 | 4,230 | `-25.15%` | `-10.04%` | `-27.62%` | `+3.34%` | `100.0%` / `71.1%` / `7.9%` | 1,005.7 | `8.2 (0.7)` / `7.8 (0.9)` |
| `05` User Guide | 238 | 81,818 | `-25.70%` | `-14.86%` | `-31.64%` | `+10.14%` | `100.0%` / `91.5%` / `43.3%` | 3,626.0 | `11.7 (0.7)` / `11.8 (2.0)` |
| `06` Reference | 152 | 56,827 | `-18.67%` | `-8.78%` | `-26.81%` | `+6.94%` | `100.0%` / `96.0%` / `76.0%` | 3,233.7 | `10.7 (0.9)` / `10.5 (0.8)` |
| **Overall Macro-Mean** | **69.3** | **24,380.5** | **`-25.44%`** | **`-12.87%`** | **`-36.39%`** | **`+5.36%`** | `100.0%` / `90.4%` / `50.0%` | **1,734.7** | **`8.1` / `7.7`** |
| **Overall Micro (Pool)** | **416** | **146,283** | **`-23.12%`** | **`-12.53%`** | **`-29.86%`** | **`+7.29%`** | **`100.0%` (406/406)** / `90.1%` / `40.6%` | — | **225×** faster warm |

- **`cl100k_base` Tokenizer Parity**: Micro-mean changes of **`-23.28%`** (`-25.51%` macro) vs.\ `pymupdf4llm` and **`-12.78%`** (`-12.86%` macro) vs.\ `Docling`.
- **Cross-Parser Variance Eliminated**: Baseline extractors (`pypdf`, `pdfplumber`, `PyMuPDF`) drop to **0.869** minimum Levenshtein (`Refinery`) and **0.948** Jaccard (`User Guide`), whereas verified `canonical-ai.md` guarantees **1.000** deterministic identity across consumers.
- **Strict PDF/A-3b Validation**: **6/6** PDFs pass `veraPDF 1.30.4 --flavour 3b` (**2,268,382** checks, **0 failures**).
- **Expanded $N=52$ Dual-Model Q&A Evaluation (`416` runs)**: `Canonical AI` achieves **statistical accuracy parity** with neural `Docling` (**94.2%** [`49/52`] vs.\ `94.2%` on `qwen2.5:7b-instruct-q4_K_M`; **98.1%** [`51/52`, `100.0%` on External manuals] vs.\ `96.2%` on `llama3.1:8b-instruct-q4_K_M`). Under a 10,000-resample paired item-clustered bootstrap (`96.2%` combined), `Canonical AI` matches `Docling` (`95.2%`, $+0.96\text{ pp}$, `p=0.785`) and leads `pymupdf4llm` (`90.4%`, $+5.77\text{ pp}$, `p=0.071`) while cutting tokens by `-12.53%` and `-23.12%` (`o200k_base`).

### Canonical vs. Fresh CPU `Docling` Ingestion Speedup (`paper-results/ingestion_speed.json`)

| Corpus | Pages | Canonical Med (IQR) ms | Canon. ms/p | Docling Med (s) | Docling ms/p | Speedup |
|---|---:|---:|---:|---:|---:|---:|
| `01` Policy | 3 | 4.75 (0.75) | 1.583 | 4.746 | 1,582.00 | **999.2×** |
| `02` Refinery | 6 | 9.20 (0.41) | 1.533 | 20.901 | 3,483.50 | **2,271.8×** |
| `03` Compliance | 5 | 11.49 (4.82) | 2.298 | 6.846 | 1,369.20 | **595.8×** |
| `04` Spec | 12 | 15.60 (1.17) | 1.300 | 25.689 | 2,140.75 | **1,646.7×** |
| `05` User Guide | 238 | 13.70 (1.54) | 0.058 | 321.865 | 1,352.37 | **23,493.8×** |
| `06` Reference | 152 | 11.03 (0.67) | 0.073 | 192.171 | 1,264.28 | **17,422.6×** |
| **Total (All 6)** | **416** | **65.77 ms** | — | **572.218 s** | — | **8,700.3×** |

### Security Challenge Suite (`tests/test_challenges.py` — 7/7 Passed)

| Scenario | Adversarial Test Condition | Caught By | Decision |
|---|---|---|---|
| **Happy Path** | Valid signed PDF/A-3b `/AF` container | — | `TRUSTED` |
| **Challenge 1** | Visible text/bytes altered post-signing | Whole-PDF SHA-256 (`sealed_pdf_sha256`) | `REJECTED` |
| **Challenge 2** | `canonical-ai.md` altered + SHA-256 recomputed without key | Stage 3 Ed25519 signature check | `TRUST_REVOKED` |
| **Challenge 3** | Signed manifest `schema_version` bumped to `"9.9.0"` | Stage 5 schema negotiation | `CONTROLLED_FALLBACK` |
| **Challenge 4** | Consumer lacks required `"gfm_tables"` capability | Stage 5 capability enforcement | `CONTROLLED_FALLBACK` |
| **Challenge 5** | Opaque white rectangle incremental overlay (`saveIncr()`) | Whole-PDF byte-range seal (`P_sealed`) | `REJECTED` |
| **Challenge 6** | Earlier decoy `integrity-record.json` / 65B `.sig` / JCS padding | `/Catalog -> /AF -> xref` spans & JCS check | `REJECTED` / `TRUST_REVOKED` |

For full methodology, statistical analysis, and peer-review responses, read [**`paper/main.pdf`**](paper/main.pdf) and [**`paper/RESPONSE_TO_REVIEWERS.md`**](paper/RESPONSE_TO_REVIEWERS.md).

---

## 7. License & Citation

Licensed under the [**Apache License 2.0**](plugins/com.bilal.dita.pdf-ai-trust/LICENSE).

```bibtex
@inproceedings{mohammed2026pdfaitrust,
  author    = {Mohammed, Bilal},
  title     = {From Visual Truth to Verifiable Machine Truth: Cryptographically Bound Canonical AI Layers for Enterprise PDF/A-3 Documents},
  year      = {2026},
  note      = {Reference implementation: com.bilal.dita.pdf-ai-trust (Apache-2.0)},
  url       = {https://github.com/whatisbilalupto/AI-pdf}
}
```
