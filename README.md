# `pdf-ai-trust` — Machine-Authoritative, Verifiable AI PDFs for DITA-OT

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](plugins/io.github.whatisbilalupto.pdf-ai-trust/LICENSE)
[![DITA-OT](https://img.shields.io/badge/DITA--OT-%3E%3D%204.0.0%20(tested%204.4.2)-brightgreen.svg)](plugins/io.github.whatisbilalupto.pdf-ai-trust/plugin.xml)
[![PDF/A-3b](https://img.shields.io/badge/veraPDF%20PDF%2FA--3b-4%2F4%20Compliant-success.svg)](#6-security-verification-test-corpus--performance-summary)
[![Security & Audit Suite](https://img.shields.io/badge/pytest%20Suite-30%2F30%20Passed-success.svg)](tests/test_challenges.py)
[![PQC](https://img.shields.io/badge/Signature-FIPS%20204%20ML--DSA--65-blue.svg)](docs/THREAT_MODEL.md)

**`io.github.whatisbilalupto.pdf-ai-trust`** is a DITA Open Toolkit (DITA-OT) plugin, Java PDFBox 3.0.8 container embedder, and pure-Python verification gateway that turns archival enterprise PDFs into **Machine-Authoritative, Verifiable AI PDFs**.

Instead of forcing downstream Retrieval-Augmented Generation (RAG) and AI agent pipelines to scrape paginated visual glyphs, `pdf-ai-trust` embeds a deterministic, pre-layout **Canonical AI Layer (`canonical-ai.md`)** inside strict **ISO 19005-3 (PDF/A-3b)** Associated Files (`/AF`), cryptographically sealed to the complete visual PDF byte stream with **SHA-256**, **RFC 8785 (JCS)** canonical JSON, and post-quantum **FIPS 204 `ML-DSA-65`** signatures (with `ML-DSA-44` and `ML-DSA-87` support; legacy `Ed25519` is rejected by default per NIST's Dec 30, 2026 announcement).

---

## 1. Overview & The Problem ("Visual Truth vs. Machine Truth")

Portable Document Format (PDF) was engineered to guarantee visual fidelity across screens and printers—not deterministic semantic representation for software consumers. During XSL-FO / Apache FOP pagination, logical XML hierarchy, multi-row CALS table column spans, figure-to-caption identifiers, and footnote linkage are flattened into 2D glyph placement coordinates.

Consequently, enterprise AI pipelines face two systemic failures:

1. **Multiple Machine Truths (Parser Divergence)**: Feeding the *exact same PDF* to `pypdf`, `pdfplumber`, `PyMuPDF`, `pymupdf4llm`, or neural layout extractors produces divergent token sequences—splitting table cells across lines (mean **0.6977–0.7066** normalized Levenshtein similarity vs. `canonical-ai.md`, dropping to **0.5267** on figure/footnote-heavy docs) and breaking inline footnote bindings (`0/12` semantic links retained).
2. **The Enterprise Trust Gap**: Post-hoc PDF extraction produces *inferred meaning* with zero cryptographic proof that the text fed to an LLM matches what human signers see, leaving pipelines blind to opaque rectangle overlays, incremental PDF shadow appends, and tampered attachments.

`pdf-ai-trust` resolves both problems at publication time by binding **visual truth** and **machine truth** from the same authoritative XML build into one self-verifying PDF/A-3b artifact.

### System Architecture

```mermaid
flowchart LR
    subgraph Container["PDF/A-3b Document Container (/AF Catalog)"]
        L1["<b>Layer 1: Human-Visible PDF/A-3b</b><br/>Apache FOP pages, embedded DejaVu fonts, direct bboxes"]
        L2["<b>Layer 2: Canonical AI (/Alternative)</b><br/>canonical-ai.md (YAML + compact GFM)"]
        L3["<b>Layer 3: Integrity & Sig (/Data)</b><br/>Uncompressed RFC 8785 JCS + 3,309B ML-DSA-65 .sig"]
        L4["<b>Layer 4: Negotiation Manifest (/Data)</b><br/>negotiation-manifest.json (REJECT_ON_MISMATCH)"]
    end

    subgraph Gateway["Pure-Python Verification Gateway (VERIFY -> TRUST -> LLM INGEST)"]
        S1["<b>Stage 1-3: Anti-Shadow & Auth</b><br/>Unique /AF via xref, 3,309B .sig, JCS exact, pinned key_id + ML-DSA-65"]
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
    S1 -.->|"Bad sig / legacy Ed25519 / duplicate /AF / JCS pad"| R1
    S2 -.->|"Visual overlay / byte edit"| R2
    S3 -.->|"Version / capability mismatch"| R3
```

```text
+---------------------------------------------------+     +--------------------------------------------------------+
| PDF/A-3b Container (Document Catalog /AF Array)   |     | Pure-Python Verification Gateway (gateway/verify_gateway) |
+---------------------------------------------------+     +--------------------------------------------------------+
| [1] Human-Visible PDF/A-3b (Apache FOP + PDFBox)  |---->| Stage 1-3: /Catalog->/AF->xref unique spans, exact     |
| [2] canonical-ai.md           (/AFRelationship    |     |            3,309B .sig, JCS exact, pinned ML-DSA-65    |
|                                /Alternative)      |     |   `-- fail --> TRUST_REVOKED / REJECTED                 |
| [3] integrity-record.json     (/Data, raw stream) |---->| Stage 4:   Whole-PDF SHA-256(P_sealed) + H_can + H_man |
|     integrity-record.sig      (/Data, 3,309B raw) |     |            + whole_document_binding_sha256             |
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
| 3a | `integrity-record.json` | `/Data` | **Uncompressed** | `application/json` | RFC 8785 (JCS) record storing hashes, `key_id`, `signature_algorithm`, `sealing_mode`, and provenance |
| 3b | `integrity-record.sig` | `/Data` | **Uncompressed** | `application/octet-stream` | Raw **3,309-byte `ML-DSA-65`** signature over `integrity-record.json` (`ML-DSA-44`: 2,420 B, `ML-DSA-87`: 4,627 B, legacy `Ed25519`: 64 B) |
| 4 | `negotiation-manifest.json` | `/Data` | Flate | `application/json` | Supported schema versions, required capabilities, and fallback policy |

### Build-Time Pipeline (DITA-OT 4.4.2 + PDFBox 3.0.8)
Defined in [`plugins/io.github.whatisbilalupto.pdf-ai-trust/build_pdf-ai-trust.xml`](plugins/io.github.whatisbilalupto.pdf-ai-trust/build_pdf-ai-trust.xml) (`dita2pdf-ai-trust` extending `pdf2`):

1. **Human-Visible PDF Generation (`dita2pdf2`)**: Apache FOP renders the resolved DITA map using [`cfg/fop.xconf`](plugins/io.github.whatisbilalupto.pdf-ai-trust/cfg/fop.xconf) with embedded DejaVu Sans, Serif, and Sans Mono TrueType fonts.
2. **Pre-Layout XSLT 3.0 Canonicalization ([`xsl/dita2canonical-md.xsl`](plugins/io.github.whatisbilalupto.pdf-ai-trust/xsl/dita2canonical-md.xsl))**: Runs directly on DITA-OT's merged intermediate tree (`_MERGED.xml`) *before* pagination:
   - Expands CALS `<tgroup>` / `colspec` / `namest` / `nameend` / `morerows` spans plus `<simpletable>`, `<properties>`, and `<dl>` into compact, single-header GFM pipe tables (`|col1|col2|` and `|-|-|` without padding spaces, cutting token bloat).
   - Preserves bound figure captions (`![caption](fig-id)`), synchronized inline footnotes (`[^n]` + bottom definitions, stripping DITA-OT `_Connect_42_` merge prefixes), and typed fenced code blocks.
   - Strips visual layout noise (`opentopic:map` TOC trees, running headers/footers, page numbers, index terms, draft comments, tooltips, and soft hyphens) and emits YAML provenance frontmatter (`schema_version`, `doc_id`, `title`, `dita_ot_version`).
3. **PDF/A-3b Embedding & Sealing ([`PdfAiTrustEmbedder.java`](embedder/src/main/java/com/bilal/dita/aitrust/PdfAiTrustEmbedder.java))**:
   - **`sanitizePdfA3Boxes`**: Unwraps indirect `COSObject` coordinates inside `/MediaBox`, `/CropBox`, `/BBox`, and annotation `/Rect` arrays into fresh direct `COSFloat` values—eliminating ISO 19005-3 Clause 6.1.13 `COSIndirect` violations in Apache FOP output.
   - **XMP Extension Schemas**: Attaches PDF/A-3b identification metadata (`PDFAIdentificationSchema`) and embeds all `/AF` associated files.
   - **Two-Pass Whole-PDF Byte-Range Sealing (`whole-pdf-byterange-v1`)**: Serializes the container once with fixed-length equal-size placeholders for `integrity-record.json` (initialized with `64`-char zero hex digests) and `integrity-record.sig` (`3,309`-byte `ML-DSA-65` placeholder by default), computes the excluded byte hash over the remaining container bytes, writes exact RFC 8785 JCS JSON + `ML-DSA-65` signature bytes in-place, preserving every PDF object byte offset and `xref` table.

### Cryptographic Model & Anti-Shadow Security
Let $P \in \{0,\dots,255\}^L$ be the serialized PDF bytes and $[a_0, a_1)$, $[b_0, b_1)$ be the exact stream intervals of the uncompressed `integrity-record.json` and `integrity-record.sig` streams. Defining the excluded container sequence:

$$P_{\text{sealed}} = P[0:a_0] \parallel P[a_1:b_0] \parallel P[b_1:L]$$

the embedder computes four lowercase SHA-256 digests (`FIPS 180-4`) over $P_{\text{sealed}}$, `canonical-ai.md` ($B_{\text{can}}$), and `negotiation-manifest.json` ($B_{\text{man}}$):

$$H_{\text{pdf}} = \mathrm{SHA256}(P_{\text{sealed}}), \quad H_{\text{can}} = \mathrm{SHA256}(B_{\text{can}}), \quad H_{\text{man}} = \mathrm{SHA256}(B_{\text{man}})$$

$$H_{\text{bind}} = \mathrm{SHA256}\!\left(H_{\text{pdf}} \parallel H_{\text{can}} \parallel H_{\text{man}}\right)$$

*Why whole-PDF byte sealing matters*: Hashing $P_{\text{sealed}}$ authenticates **every page content stream, vector path, opaque rectangle, image, font table, XMP record, Catalog entry, and `xref` trailer**—completely closing visual overlay spoofing (Challenge 5) and incremental appends, while letting consumers verify **`ML-DSA-65` in ~11–14 ms in pure Python** (measured mean **12.05 ± 4.90 ms**, p50 **10.89 ms**, p95 **18.08 ms**) with zero JVM subprocess overhead.

Both Java (`PdfAiTrustEmbedder.rfc8785Canonicalize`) and Python (`verify_gateway.rfc8785_canonicalize`) implement **strict RFC 8785 (JCS)** UTF-16 code-unit key sorting and zero insignificant whitespace so `integrity-record.json` signatures match byte-for-byte across languages.

*Post-quantum algorithm policy (NIST Dec 30, 2026)*: Per [NIST's Dec 30, 2026 transition announcement](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition), ECC `< 384` bits (`Ed25519`, `P-256`) is deprecated immediately and disallowed for new signatures after Dec 31, 2027. `pdf-ai-trust` therefore defaults to **FIPS 204 `ML-DSA-65`** (with `ML-DSA-44` and `ML-DSA-87` also supported), writes **RFC 9881** seed-only PKCS#8 private keys (interoperable across Java BouncyCastle 1.79 and Python `cryptography >= 46` / OpenSSL 3.5+–4.x), and rejects legacy `Ed25519` at Stage 3 unless `--allow-legacy-ed25519` is explicitly passed.

### Consumer Verification Gateway ([`gateway/verify_gateway.py`](gateway/verify_gateway.py))
`VerificationGateway.verify(pdf_path)` implements a **fail-closed 6-stage pipeline**:

1. **Authoritative `/AF` & Anti-Shadow Resolution (Stage 1)**: Traverses `/Catalog -> /AF`, enforces unique filenames and expected `/AFRelationship` (`/Alternative` or `/Data`), verifies `/EF /F == /EF /UF` indirect references, confirms uncompressed metadata streams, enforces allowlisted signature lengths (`2420 / 3309 / 4627 / 64` bytes), and resolves $[a_0, a_1)$ and $[b_0, b_1)$ **strictly through the PDF `xref` table** (`_resolve_indirect_stream_span`, never scanning raw PDF bytes with naive substring search—blocking Challenge 6 earlier decoy byte-pattern injections).
2. **RFC 8785 (JCS) Strict Equality (Stage 2)**: Confirms raw stream slice `raw_pdf[a_0:a_1]` equals `rfc8785_canonicalize(record)` byte-for-byte with zero trailing padding (`REJECTED` on mismatch).
3. **Authentication First & PQC Policy (Stage 3)**: Enforces the algorithm allowlist (rejecting deprecated `Ed25519` unless `--allow-legacy-ed25519` is set), verifies exact per-algorithm signature length (preventing algorithm-length confusion), matches `key_id` (`SHA256(pk_SPKI)`) against pinned out-of-band public keys, checks `isinstance(pub_key, expected_key_cls)` (preventing key-type confusion), and verifies `ML-DSA-65` over `integrity-record.json` *before* trusting any hashes or payloads (`TRUST_REVOKED` on failure).
4. **Whole-PDF Seal & Co-Binding (Stage 4)**: Recomputes `H_pdf`, `H_can`, `H_man`, and `H_bind` in pure Python (`REJECTED` on mismatch).
5. **Schema & Capability Negotiation (Stage 5)**: Validates `schema_version` (`"1.0.0"`) and ensures the consumer supports all `required_capabilities` (`["gfm_tables", "bound_captions", "semantic_footnotes"]`; returns `CONTROLLED_FALLBACK` per `REJECT_ON_MISMATCH`).
6. **Trusted Payload Release (Stage 6)**: Returns `TrustDecision.TRUSTED` with full `canonical_markdown` (provenance kept for audit logs) plus `payload_for_llm`, which strips the leading YAML frontmatter (`--- ... ---`) to eliminate metadata tokens from the LLM prompt window.

### Structure-Aware RAG Chunking ([`gateway/chunker.py`](gateway/chunker.py))
Once `payload_for_llm` is released, `chunk_markdown(text, max_words=320)` splits verified Markdown without external dependencies by tracking `#`–`######` (`H1`–`H6`) headings, prepending `[Context: H1 > H2 > ...]` breadcrumbs to each chunk, repeating GFM table headers + `|-|-|` separators when oversized tables split between rows, protecting fenced code blocks (including any `[^n]:` syntax inside fences) and numbered step lists as atomic units, and appending `[Co-located Footnotes]` definitions for any `[^n]` markers referenced outside code blocks (including markers followed immediately by punctuation such as `:`).

---

## 3. Key Management & Enterprise Deployment

Private signing keys **never** enter the generated PDF or XMP metadata. Key loading in `PdfAiTrustEmbedder.resolveSigningKeys` follows a strict 3-tier priority order:

1. **CLI Property (Highest Priority)**: `-Dai.trust.private.key=/path/to/private.pem` (supports file path, raw RFC 9881 / BC PKCS#8 PEM string, or Base64 PKCS#8/raw 32-byte seed). Optional `-Dai.trust.signature.algorithm=ML-DSA-65|ML-DSA-44|ML-DSA-87|Ed25519` selects the algorithm; `-Dai.trust.issuer.url=https://trust.example.org/keys.json` embeds discovery metadata in `integrity-record.json`.
2. **Environment Variable (CI/CD Secrets)**: `AI_TRUST_PRIVATE_KEY` (used in [`.github/workflows/ci.yml`](.github/workflows/ci.yml)).
3. **Local Development Fallback**: Automatically generates and reuses an **ML-DSA-65** keypair under `keys/ai-trust-mldsa65-private.pem` + `keys/ai-trust-mldsa65-public.pem` (gitignored, overridable via `-Dai.trust.keys.dir`).

### Key Management & Public Key Hosting

1. **Generate an ML-DSA-65 keypair (OpenSSL 3.5+ / 4.x) and compute `key_id` (SHA-256 of X.509 SPKI DER)**:
   ```bash
   openssl genpkey -algorithm ML-DSA-65 -out ai-trust-mldsa65-private.pem
   openssl pkey -in ai-trust-mldsa65-private.pem -pubout -out public.pem
   openssl pkey -pubin -in public.pem -outform DER | sha256sum
   ```
2. **Supply the private key at build time** (never embedded inside PDFs):
   - `-Dai.trust.private.key=/path/to/ai-trust-mldsa65-private.pem` (highest priority)
   - `AI_TRUST_PRIVATE_KEY` environment variable (recommended for CI/CD secrets)
   - Local gitignored `keys/` directory (auto-generated fallback for local development)
3. **Host `public.pem` at a public HTTPS URL** (e.g., `https://docs.example.com/.well-known/pdf-ai-trust/public.pem` or GitHub Pages) and optionally record it in builds with `-Dai.trust.issuer.url=<https-url>`.
4. **Validate a PDF against the hosted public key**:
   ```bash
   python gateway/verify_gateway.py out/01-simple-narrative/policy.pdf --public-key-url https://docs.example.com/.well-known/pdf-ai-trust/public.pem
   ```
   *(Pass `--allow-insecure-local` only when testing against `http://127.0.0.1` or `http://localhost`, and `--allow-legacy-ed25519` only for pre-migration archival PDFs.)*

### Consumer Public Key Pinning
Verification consumers (`VerificationGateway`) resolve trusted publisher public keys fail-closed:
- **Explicit pin** (never falls back to environment or `keys/` if empty/invalid): `trusted_public_key_url` (`--public-key-url`, HTTPS enforced, redirects blocked, 64 KiB cap) or `trusted_public_key_pem` / `trusted_public_key_path` (`--pubkey`).
- **Implicit fallback** (used only when no explicit pin is passed): `AI_TRUST_PUBLIC_KEY` environment variable (PEM string or file path), then `keys_dir` (`--keys-dir`, defaulting to `keys/*.pem`, reading only `-----BEGIN PUBLIC KEY-----` blocks).

Every trusted public key is indexed by `key_id = SHA-256(SubjectPublicKeyInfo DER)`.

### Two-Tier Enterprise RAG Pattern
In heterogeneous enterprise RAG deployments, signed `/AF` containers act as a deterministic millisecond CPU fast-path for publisher-controlled PDFs, while unmanaged third-party PDFs automatically fall back to neural layout extractors such as `Docling` under explicit provenance tagging.

---

## 4. Quick Start & Usage (macOS, Linux & Windows)

### Prerequisites
- **Java 17+** (`temurin` / OpenJDK 17+) & **Apache Maven 3.9+**
- **Python 3.10+** with **`cryptography >= 46.0.0`** (OpenSSL 3.5+ / 4.x for native FIPS 204 `ML-DSA` support)
- **DITA-OT 4.4.2** (installed automatically under `.tools/dita-ot` by setup scripts)
- **veraPDF 1.30+** (for PDF/A-3b validation)
- *(Optional)* **Ollama** with `qwen2.5:7b-instruct-q4_K_M` and `llama3.1:8b-instruct-q4_K_M` for running the full 56-question Q&A sweep (plus optional `--include-docling`).

### Step 1: Build the Embedder & Install the DITA-OT Plugin

**macOS / Linux:**
```bash
mvn -f embedder/pom.xml -B clean package
mkdir -p plugins/io.github.whatisbilalupto.pdf-ai-trust/lib
cp embedder/target/pdf-ai-trust-embedder.jar plugins/io.github.whatisbilalupto.pdf-ai-trust/lib/pdf-ai-trust-embedder.jar
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt
python scripts/package_plugin.py
.tools/dita-ot/bin/dita install dist/io.github.whatisbilalupto.pdf-ai-trust-1.0.0.zip --force
```

**Windows (PowerShell):**
```powershell
.\scripts\setup_env.ps1
mvn -f embedder\pom.xml -B clean package
Copy-Item embedder\target\pdf-ai-trust-embedder.jar plugins\io.github.whatisbilalupto.pdf-ai-trust\lib\pdf-ai-trust-embedder.jar -Force
.\.venv\Scripts\python.exe scripts\package_plugin.py
.\.tools\dita-ot\bin\dita.bat install dist\io.github.whatisbilalupto.pdf-ai-trust-1.0.0.zip --force
```

### Step 2: Compile a DITA Map to a Verifiable AI PDF

```bash
# Uses local keys/ automatically in dev (ML-DSA-65), or pass -Dai.trust.private.key=/path/to/key.pem
.tools/dita-ot/bin/dita -i test-corpus/01-simple-narrative/policy.ditamap -f pdf-ai-trust -o out/01-simple-narrative
```

### Step 3: Verify & Extract `payload_for_llm`

**CLI (local key or HTTPS URL):**
```bash
python gateway/verify_gateway.py out/01-simple-narrative/policy.pdf --pubkey keys/ai-trust-mldsa65-public.pem
# Or fetch key from HTTPS:
python gateway/verify_gateway.py out/01-simple-narrative/policy.pdf --public-key-url https://docs.example.com/.well-known/pdf-ai-trust/public.pem
```

**Python API:**
```python
from pathlib import Path
from gateway.verify_gateway import TrustDecision, VerificationGateway

gateway = VerificationGateway(trusted_public_key_path=Path("keys/ai-trust-mldsa65-public.pem"))
result = gateway.verify(Path("out/01-simple-narrative/policy.pdf"))

if result.status == TrustDecision.TRUSTED:
    prompt_context = result.payload_for_llm   # YAML stripped; pure verified Markdown
    audit_metadata = result.integrity_record  # SHA-256 bindings, key_id, signature_algorithm
else:
    raise RuntimeError(f"Ingestion blocked ({result.status.value}): {result.reason}")
```

### Local Registry Smoke Test (Windows PowerShell)

Run [`scripts/test_local_registry.ps1`](scripts/test_local_registry.ps1) to build the embedder JAR, package `dist/io.github.whatisbilalupto.pdf-ai-trust-1.0.0.zip`, update `registry/io.github.whatisbilalupto.pdf-ai-trust.json`, serve it over a local HTTP registry, install via `dita --install=io.github.whatisbilalupto.pdf-ai-trust`, compile `01-simple-narrative`, and verify `TRUSTED`:

```powershell
.\scripts\test_local_registry.ps1
```

---

## 5. Repository Layout

```text
pdf-ai-trust/
├── .github/workflows/
│   └── ci.yml                                       # Automated build, DITA-OT integration & pytest CI
├── .gitattributes                                   # Cross-platform LF/CRLF line-ending normalization
├── .gitignore                                       # Excludes keys/, .tools/, .venv/, out/, dist/, target/
├── LICENSE                                          # Apache-2.0 license
├── requirements.txt                                 # Python dependencies (pypdf, cryptography, pytest, ...)
├── plugins/io.github.whatisbilalupto.pdf-ai-trust/  # DITA-OT 4.x plugin (transtype: pdf-ai-trust)
│   ├── plugin.xml                                   # Plugin descriptor & CLI parameters
│   ├── build_pdf-ai-trust.xml                       # Ant targets extending pdf2 -> XSLT -> PDFBox embedder
│   ├── xsl/dita2canonical-md.xsl                    # Pre-layout _MERGED.xml -> compact YAML + GFM serializer
│   ├── cfg/fop.xconf & cfg/fonts/                   # PDF/A-3b FOP configuration & embedded DejaVu TrueType fonts
│   └── README.md                                    # Plugin-level reference & key-hosting documentation
├── embedder/                                        # Java 17 + Maven + Apache PDFBox 3.0.8 + BouncyCastle
│   ├── pom.xml
│   └── src/main/java/com/bilal/dita/aitrust/PdfAiTrustEmbedder.java
├── gateway/
│   ├── verify_gateway.py                            # Pure-Python 6-stage fail-closed Verification Gateway + CLI
│   └── chunker.py                                   # Zero-dependency structure-aware Markdown chunker
├── tests/
│   ├── test_audit_extensions.py                     # JCS UTF-16/float, xref tamper, URL SSRF & CALS tests
│   ├── test_challenges.py                           # 7 security challenges + 3 unsigned-vs-sealed ablations
│   ├── test_evaluation_suite.py                     # Dataset, chunker, RAG scorer & corpus regression tests
│   └── test_gateway_url.py                          # --public-key-url HTTPS enforcement & verification tests
├── test-corpus/                                     # Multi-type DITA corpora + IBM Docs PDF (see test-corpus/README.md)
│   ├── 01-simple-narrative/                         # Enterprise policy narrative
│   ├── 02-complex-cals-tables-footnotes/            # CALS spans, literal pipes, codeblock & footnotes audit
│   ├── 02-table-heavy/                              # 2 CALS tables (32-row split + spans), simpletable, properties
│   ├── 03-figure-footnote-heavy/                    # 3 bound figures, 7 footnotes, dl lists, typed codeblocks
│   └── 04-ibm-real-world/                           # PROVENANCE.md (PDF binary gitignored; fetch via script)
├── evaluation/                                      # Reproducible RAG, ablation & performance benchmarks
│   ├── questions.jsonl                              # 56-question QA dataset across 4 DITA corpora
│   ├── rag_benchmark.py                             # 5-method parser comparison (+ optional --include-docling)
│   ├── performance.py                               # Warmed-up build time, verify latency, size & token savings
│   ├── results.md & results.json                    # Generated parser-divergence & Q&A benchmark outputs
│   ├── performance.md & performance.json            # Generated build/verify/size/token benchmark outputs
│   └── security_ablation.md                         # Unsigned PDF/A-3b vs. sealed pdf-ai-trust ablation table
├── docs/
│   ├── THREAT_MODEL.md                              # Formal adversary model, trust assumptions & stage mapping
│   └── LIMITATIONS.md                               # Architectural, operational & evaluation limitations
├── registry/io.github.whatisbilalupto.pdf-ai-trust.json # DITA-OT Registry JSON manifest
└── scripts/
    ├── setup_env.ps1                                # Self-contained Windows toolchain setup
    ├── repro_mac.sh                                 # macOS toolchain & build helper
    ├── generate_03_images.py                        # Diagram generator for 03-figure-footnote-heavy
    ├── generate_paper_figures.py                    # IEEE Access vector PDF/PNG chart generator
    ├── fetch_ibm_corpus.sh                          # Re-fetch helper for external IBM Docs PDF
    ├── package_plugin.py                            # Deterministic ZIP packager + registry SHA-256 updater
    └── test_local_registry.ps1                      # End-to-end local DITA-OT registry install & smoke test
```

---

## 6. Security Verification, Test Corpus & Performance Summary

### Test Corpus ([`test-corpus/README.md`](test-corpus/README.md))

| Corpus | Type | Key Structures | `veraPDF 1.30.4` PDF/A-3b |
|---|---|---|---|
| `01-simple-narrative` | Enterprise Policy | Headings, nested lists, notes, `codeph` | **PASS** (`3b`) |
| `02-complex-cals-tables-footnotes` | Audit Fixture | CALS `morerows`/`namest`/`nameend`, literal `\|`, codeblock, 3 footnotes | **PASS** (`3b`) |
| `02-table-heavy` | Reference Manual | 2 CALS tables (32-row split + spans), `<simpletable>`, `<properties>` | **PASS** (`3b`) |
| `03-figure-footnote-heavy` | Architecture Guide | 3 bound `<fig>` captions, 7 `<fn>` footnotes, 2 `<dl>` lists, 2 codeblocks | **PASS** (`3b`) |
| `04-ibm-real-world` | IBM Docs User's Guide | Unmodified external `AEM Guides` PDF (25 pp., 10 tables; parser divergence only) | N/A (external) |

### Security Challenge Suite & Ablation (`tests/test_challenges.py`, [`evaluation/security_ablation.md`](evaluation/security_ablation.md))

See also [**Threat Model**](docs/THREAT_MODEL.md) and [**Limitations**](docs/LIMITATIONS.md).

| Scenario | Adversarial Test Condition | Unsigned PDF/A-3b (`/AF` only) | Sealed `pdf-ai-trust` (Caught By) |
|---|---|---|---|
| **Happy Path** | Valid signed PDF/A-3b `/AF` container | — | `TRUSTED` |
| **Challenge 1** | Visible text/bytes altered post-signing | ACCEPTED *(blind)* | `REJECTED` (**Stage 4**: `sealed_pdf_sha256`) |
| **Challenge 2** | `canonical-ai.md` altered + SHA-256 recomputed without key | — | `TRUST_REVOKED` (**Stage 3**: `ML-DSA-65` verify) |
| **Challenge 3** | Signed manifest `schema_version` bumped to `"9.9.0"` | — | `CONTROLLED_FALLBACK` (**Stage 5**: schema) |
| **Challenge 4** | Consumer lacks required `"gfm_tables"` capability | — | `CONTROLLED_FALLBACK` (**Stage 5**: caps) |
| **Challenge 5** | Opaque white rectangle incremental overlay (`saveIncr()`) | ACCEPTED *(blind)* | `REJECTED` (**Stage 4**: `P_sealed` byte seal) |
| **Challenge 6** | Decoy `/AF` entry / earlier decoy bytes / 3,310 B `.sig` / JCS pad | ACCEPTED *(spoofed)* | `REJECTED` (**Stage 1**: `/AF` + xref / **Stage 2**: JCS) |
| **PQC Policy** | Legacy `Ed25519` downgrade / alg-length / key-type confusion | — | `TRUST_REVOKED` / `REJECTED` (**Stage 3**: FIPS 204 policy) |
| **URL Key Fetch** | HTTPS enforcement, valid vs. mismatched key via `--public-key-url` | — | `TRUSTED` / `TRUST_REVOKED` |

### Performance & Overhead ([`evaluation/performance.md`](evaluation/performance.md), [`evaluation/results.md`](evaluation/results.md))

Pure-Python **`ML-DSA-65`** `gateway.verify()` achieves **mean 12.05 ± 4.90 ms | p50 10.89 ms | p95 18.08 ms** across 200 runs (50 iterations/doc, zero JVM subprocesses — just **+0.14 ms median** vs. legacy `Ed25519` p50 `10.75 ms`). Build times reflect the warmed-up 1+3 run `dita2pdf2`/embedder baseline (mean ± SD).

| Document | `pdf2` (s) | `pdf-ai-trust` (s) | Delta (s) | Verify p50 / p95 / Mean ± SD (ms) | Sealed PDF (B) | Overhead* | Tokens (`can` / `pypdf` / `pymupdf4llm`, sav. vs `4llm`) | Chunks (Avg Wds) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 8.41 ± 0.27 | 9.70 ± 0.32 | +1.29 | 9.60 / 13.90 / 10.35 ± 1.91 | 65,290 | +458.5% | 268 / 331 / 368 (**-27.2%**) | 4 (53.5) |
| `02-complex-cals-tables-footnotes` | 7.39 ± 0.26 | 8.59 ± 0.05 | +1.20 | 10.80 / 19.50 / 12.83 ± 6.53 | 63,707 | +533.8% | 306 / 310 / 377 (**-18.8%**) | 5 (53.8) |
| `02-table-heavy` | 9.75 ± 1.10 | 10.24 ± 0.46 | +0.49 | 9.96 / 13.71 / 11.03 ± 3.08 | 76,929 | +342.6% | 1,587 / 1,600 / 2,027 (**-21.7%**) | 9 (84.6) |
| `03-figure-footnote-heavy` | 8.39 ± 0.19 | 10.92 ± 1.29 | +2.53 | 12.37 / 19.13 / 13.96 ± 5.78 | 229,539 | +39.8% | 982 / 1,197 / 1,227 (**-20.0%**) | 7 (96.0) |

*\*Fixed ~50 KB PDF/A-3b archival overhead comes from embedded DejaVu TrueType fonts, ICC output intent, and XMP metadata; `integrity-record.json` (717–726 B) and the raw **3,309-byte `ML-DSA-65`** signature (+3,245 B vs. legacy 64 B `Ed25519`) add ~2.0 percentage points on image-bearing docs (`03-figure-footnote-heavy`: +37.8% → +39.8%). Token counts use `tiktoken` (`cl100k_base`); aggregate savings are **-21.4%** vs. `pymupdf4llm` and **-8.6%** vs. `pypdf`.*

---

## 7. License

Licensed under the [**Apache License 2.0**](plugins/io.github.whatisbilalupto.pdf-ai-trust/LICENSE).

