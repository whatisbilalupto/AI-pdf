# Response to IEEE Peer Review Report (Major Revision)

We sincerely thank the reviewers for their thorough technical evaluation. Every major and minor critique has been addressed through architectural hardening, expanded multi-corpus empirical benchmarking, updated statistical testing, regenerated figures, and complete revision of [`paper/main.tex`](main.tex). Below is a point-by-point summary mapping each critique to the exact code modules, test cases, benchmark outputs, and manuscript revisions.

---

## Major Critiques

### 1. Security Model: Visual Overlay Spoofing, Whole-PDF Sealing & Legacy JVM Latency
- **Critique**: Hashing only normalized `PDFTextStripper` text leaves non-text visual objects (e.g., opaque rectangle overlays masking rendered text) unauthenticated and binds verification latency to cold JVM subprocess execution (~950 ms).
- **Resolution (Code + Paper)**:
  - Replaced text-only hashing with **whole-PDF byte-range sealing** (`sealing_mode = "whole-pdf-byterange-v1"`) in [`PdfAiTrustEmbedder.java`](../embedder/src/main/java/com/bilal/dita/aitrust/PdfAiTrustEmbedder.java) and [`verify_gateway.py`](../gateway/verify_gateway.py). The embedder serializes `integrity-record.json` and the 64-byte detached Ed25519 `integrity-record.sig` as uncompressed `/AF` streams at fixed `stream...endstream` byte intervals and computes $H_{\text{pdf}}$ over the complete PDF byte complement ($P_{\text{sealed}}$), cryptographically sealing all page content streams, vector graphics, images, fonts, XMP records, and xref trailers.
  - Added a duplicate-`/AF` anti-shadow guard in `VerificationGateway` (Section III-C) and switched verification to pure Python (`hashlib.sha256` + `cryptography` Ed25519), reducing consumer verification latency across all 6 corpora from a **1,872.0 ms** legacy JVM macro-mean (**3,626.0 ms** on 238 pages) down to **13.2 ms** cold / **12.8 ms** warm (**146$\times$ speedup**).
  - Added **Challenge 5** (`test_challenge_5_visual_overlay_incremental_spoofing` in [`tests/test_challenges.py`](../tests/test_challenges.py)): draws an opaque white rectangle via `PyMuPDF` incremental save (`saveIncr()`), confirms legacy `PDFTextStripper` hashing is unchanged, and verifies `VerificationGateway.verify()` immediately returns `TrustDecision.REJECTED`.
- **Manuscript Location**: Abstract, Section III-B, Eq. (1)–(6), Section III-C, Section V-B, Table II, Section VI-C, and Fig. 4(b).

### 2. Cross-Language Canonicalization (RFC 8785 JCS)
- **Critique**: Standard sorted-key JSON across Java and Python lacks rigorous cross-language canonicalization guarantees.
- **Resolution**: Implemented strict **RFC 8785 JSON Canonicalization Scheme (JCS)** UTF-16 code-unit sorting in both `PdfAiTrustEmbedder.rfc8785Canonicalize` and `verify_gateway.rfc8785_canonicalize`, enforcing exact JCS round-trip validation prior to Ed25519 signature verification (Section III-B, Section IV-C).

### 3. Strict ISO 19005-3 (PDF/A-3b) Validation with `veraPDF`
- **Critique**: Apache FOP PDF/A-3b compliance after PDFBox `/AF` embedding had not been verified against an authoritative external validator.
- **Resolution**: Installed `veraPDF 1.30.4` into `.tools/verapdf/` and audited every generated PDF under `--flavour 3b`. Initial validation uncovered an ISO 19005-3 Clause 6.1.13 `COSIndirect` defect on multi-page FOP outputs (shared indirect `COSInteger(792)` references inside `/MediaBox` / `/BBox`). Implemented `sanitizePdfA3Boxes` + `dereferenceArrayNumbers` in `PdfAiTrustEmbedder.java` to convert bounding-box and annotation rectangle numbers to fresh direct `COSFloat` objects. All **6/6** PDFs now achieve **100% veraPDF PDF/A-3b compliance** (**2,267,931** checks across 146 rules, **0 failures**; recorded in `paper-results/verapdf_report.json`).
- **Manuscript Location**: Abstract, Section I (Contribution 2), Section IV-B, and Table III metadata.

### 4. Scale-Up: Third-Party External Corpora, `Docling` Baseline, and Macro vs. Micro Aggregation
- **Critique**: Evaluation was restricted to four small self-authored documents (3–12 pages), omitted neural layout models such as Docling, and mixed unweighted vs. pooled averages.
- **Resolution (`benchmarks/run_ieee_eval.py`)**:
  - Added two unmodified third-party open-source `dita-ot/docs` bookmaps (`05-ditaot-userguide`, **238 pages**, 134 topics, 292 table rows; and `06-ditaot-reference`, **152 pages**, 165 topics), expanding the evaluation corpus to **416 pages** (6 documents).
  - Added **IBM `Docling`** (`do_ocr=False, do_table_structure=True`) as a 6th baseline alongside `pypdf`, `pdfplumber`, `PyMuPDF`, `pdfplumber(layout=True)`, and `pymupdf4llm`.
  - Reported **both Macro-Mean and Micro-Mean** explicitly across `o200k_base` and `cl100k_base` (`paper-results/aggregate_summary.json`):
    - vs. `pymupdf4llm`: **23.10%** micro (**25.12%** macro) in `o200k_base`; **23.26%** micro (**25.18%** macro) in `cl100k_base`.
    - vs. `Docling`: **12.53%** micro (**12.73%** macro) in `o200k_base`; **12.77%** micro (**12.73%** macro) in `cl100k_base`.
    - vs. `pdfplumber(layout=True)`: **29.86%** micro (**36.31%** macro) in `o200k_base`.
  - Isolated `/AF` byte overhead cleanly against identical unembedded PDFBox 3.0.8 control saves (`+2.05%–+10.14%`, `+7.29%` micro / `+5.36%` macro) while transparently reporting net `-0.69%` to `-16.00%` deltas vs. raw FOP output.
- **Manuscript Location**: Section VI-A–C, Tables III–IV, Fig. 2, Fig. 4(a).

### 5. Non-Circular Structural Fidelity & Expanded $N=52$ Dual-Model Q&A with McNemar Significance
- **Critique**: Prior structural fidelity lacked a formal rubric, Q&A had only 12 questions (including an invisible XML ID question `Q09`), and evaluation used a single custom-tagged Ollama checkpoint (`qwen-mx450:latest`).
- **Resolution**:
  - Defined an explicit, non-circular rubric directly from DITA XML ground truth (`406` elements across 5 non-trivial corpora; `01 Policy` omitted as N/A since it contains zero tables/footnotes): $F_{\text{tbl}}$ (single-line ordered cell tuple preservation) and $F_{\text{fn}}$ (inline anchor proximity + separated footnote definition). Observed micro fidelity: **9.9%** (`PyMuPDF`), **38.2%** (`pymupdf4llm`), **41.4%** (`pdfplumber(layout)`), **87.9%** (`Docling`), and **100.0% (406/406)** (`Canonical AI`).
  - Expanded Q&A to **52 non-tautological visible-content questions** (`benchmarks/qa_ground_truth.json`, removing all XML IDs) evaluated across **3 conditions** (`PyMuPDF`, `pymupdf4llm`, `Canonical AI`) and **2 public Ollama checkpoints** (`qwen2.5:7b-instruct-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`), using full-doc context on `01`–`04` and deterministic BM25 ($k=3$) on 152–238p external manuals (`05`–`06`), with **exact two-sided McNemar testing**:
    - `Qwen2.5-7B`: **86.5%** (`PyMuPDF`) / **88.5%** (`pymupdf4llm`) / **94.2%** (`Canonical AI`).
    - `Llama3.1-8B`: **98.1%** (`PyMuPDF`) / **88.5%** (`pymupdf4llm`) / **98.1%** (`Canonical AI`, **100.0% [18/18]** on External manuals).
    - **Pooled ($N=104$ pairs)**: **96.2% (100/104)** (`Canonical AI`) vs. **88.5%** (`pymupdf4llm`), statistically significant at **$p = 0.039$**.
- **Manuscript Location**: Section VI-E–F, Tables VI–VII.

---

## Minor, Presentation, & Literature Critiques

1. **Related Work — PAdES & Cryptographic Claims (Sections II-C, III, V, Table I)**: Added **PAdES (ETSI EN 319 142)** and `/ByteRange` discussion plus a dedicated row in Table I; replaced "mathematical equivalence" with *"publisher-attested co-origin integrity and whole-PDF co-binding"*; fixed Section III-B phrasing from "length-extension" to *"canonicalization and domain-separation ambiguity across concatenated inputs"*.
2. **TikZ Architecture Diagram (`fig:arch`, Fig. 1)**: Increased horizontal spacing between gateway blocks (`x = 6.6, 10.6, 14.6, 18.55`) and reject boxes (`0.9+ cm` clearance between `REJECTED` and `CONTROLLED_FALLBACK`), and routed Layer 1 cleanly at `y = 2.15` above Stage 1 into Stage 2.
3. **Matplotlib Figures (`fig1`–`fig3` in `paper/figures/`, Fig. 2–4 in PDF)**:
   - Removed the tautological `Canonical 1.000` bar from Fig. 3 (cross-parser divergence chart), extended `ylim(0.50, 1.15)` with white pill labels so the `1.0` reference dashed line never cuts digits, and noted architectural determinism in the caption.
   - Fixed the clipped top `suptitle` in Fig. 4 and switched latency panel to log scale showing Legacy JVM vs. Pure-Python Cold/Warm latency.
   - Added split Controlled vs. External panels and rotated value badges in Fig. 2 so bars never collide.
4. **Typography, Consistency & Metadata Fixes**:
   - Removed placeholder affiliation/email on Page 1; set clean author block with anonymized camera-ready repository placeholder.
   - Added `\usepackage[T1]{fontenc}` and `literate={±}{{\ensuremath{\pm}}}1` fixing GFM pipe (`|`) and `±` glyphs in Listing 1.
   - Fixed `pdfai--trust` (Table I `\mbox`), clean short corpus names across all tables, escaped underscores in `TRUST_REVOKED`/`CONTROLLED_FALLBACK` (Table II), defined `fitz` cleanly before Table V, and reconciled Abstract numbers verbatim with Tables III–VII.
5. **Expanded Bibliography (`paper/references.bib`)**: Expanded to **30 verifiable references** covering PAdES (`etsi_pades`), RFC 8785 JCS (`rfc8785`), Mladenov et al. CCS 2019 (`mladenov2019pdf`), DocLayNet (`pfitzmann2022doclaynet`), Nougat (`blecher2023nougat`), Docling (`livathinos2025docling`), Sui et al. WSDM 2024 (`sui2024table`), Bast & Korzen JCDL 2017 (`bast2017benchmark`), BM25 (`robertson2009bm25`), McNemar (`mcnemar1947note`), and standards/tools (`iso32000`, `iso19005_3`, `iso14289`, `oasis_dita13`, `oasis_cals`, `kay2017xslt30`, `rfc8032`, `rfc7763`, `rfc9457`, `fips180_4`, `facturx`, `c2pa`, `verapdf`, `pdfbox`, `apache_fop`, `pymupdf`).

---

# Round-2 Final Camera-Ready Revision

We thank the reviewers for the Round-2 evaluation. All four technical critiques and five presentation items have been resolved in code, empirical runs, figures, and `paper/main.tex` (compiled cleanly to 8 balanced IEEE pages with zero LaTeX errors or undefined references).

## Technical Critiques

### 1. Excluded Byte-Range Security & Anti-Spoofing (`gateway/verify_gateway.py`, `tests/test_challenges.py`)
- **Critique**: Naive `bytes.find()` localization of `[a_0, a_1)` and `[b_0, b_1)` could match decoy byte patterns earlier in the PDF, and exact stream bounds/JCS padding needed enforcement.
- **Resolution**:
  - Replaced `bytes.find()`/`bytes.count()` with `_resolve_indirect_stream_span()` resolving exact byte intervals strictly via `/Catalog -> /AF -> xref` indirect object offsets, validating `>>\s*stream(?:\r\n|\n)` delimiters, uncompressed `/Filter is None`, raw `/Length`, `/F == /UF` object parity, exact `len(sig_bytes) == 64`, and strict zero-padding RFC 8785 JCS slice equality (`raw_pdf[rec_span[0]:rec_span[1]]`).
  - Added **Challenge 6 (`test_challenge_6_decoy_byte_pattern_injection`)**: injects an earlier decoy `integrity-record.json` object plus tests a 65-byte padded signature and JCS trailing whitespace. Security suite passes **7/7 in 2.27 s**.
- **Manuscript**: Section III-C, Table II, Section V-B.

### 2. Apache FOP Footnote Rendering Investigation (`03-figures-footnotes`, `04-enterprise-mixed`)
- **Critique**: Section VI-E previously stated inline footnotes were "suppressed during FOP rendering," requiring visual verification and root-cause resolution.
- **Resolution (Case A Diagnosis & Fix)**:
  - Visual page rendering (`pymupdf`) confirmed OASIS DITA 1.3 `<fn id="...">` without `<xref type="fn"/>` causes DITA-OT `pdf2` to omit inline superscripts on 7 footnotes across `03` and `04`.
  - Removed unused `@id` attributes on those inline `<fn>` elements, fixed `_Connect_42_` fragment normalization on `<xref type="fn"/>` in `xsl/dita2canonical-md.xsl`, repackaged & reinstalled the plugin, rebuilt all corpora, visually verified all `11/11` visible superscripts, and re-verified **6/6 veraPDF PDF/A-3b pass** (**2,268,382** checks, 0 failures).
  - Updated Table VI (`Docling` **90.1%**, `pdfplumber(layout)` **41.4%**, `pymupdf4llm` **40.6%**, `PyMuPDF` **10.1%**, `Canonical AI` **100.0% [406/406]**) and Section VI-E.

### 3. Repeated-Measures Q&A Statistics, Prompt/Rubric Disclosure & Docling Q&A (`benchmarks/run_ieee_eval.py`)
- **Critique**: Pooling `N=104` responses across two models for McNemar ($p=0.039$) violates independence; exact prompt/grading rubric and Docling Q&A results were needed.
- **Resolution**:
  - Removed the invalid pooled $N=104$ McNemar test across the Abstract, Section VI-F, Table VII, and Conclusion.
  - Added **`Docling`** as a live 4th Q&A condition across all 52 questions × 2 models (`416` total evaluations) and reported **per-model exact McNemar $p$-values** alongside a **10,000-resample paired item-clustered bootstrap** over the 52 question IDs:
    - `qwen2.5:7b-instruct-q4_K_M`: `PyMuPDF` **86.5%**, `pymupdf4llm` **88.5%**, `Docling` **94.2%**, `Canonical AI` **94.2%** ($p_{\text{fitz}}=0.219$, $p_{\text{4llm}}=0.375$, $p_{\text{Doc}}=1.000$).
    - `llama3.1:8b-instruct-q4_K_M`: `PyMuPDF` **98.1%**, `pymupdf4llm` **92.3%**, `Docling` **96.2%**, `Canonical AI` **98.1%** (`100.0%` [18/18] on External manuals; $p_{\text{fitz}}=1.000$, $p_{\text{4llm}}=0.375$, $p_{\text{Doc}}=1.000$).
    - **Paired Item-Clustered Bootstrap (52 IDs, $10^4$ resamples)**: `Canonical AI` (**96.2%**) vs. `PyMuPDF` (**92.3%**) $= +3.85\text{ pp}$ (`[-1.92, +10.58]`, $p=0.250$); vs. `pymupdf4llm` (**90.4%**) $= +5.77\text{ pp}$ (`[+0.00, +12.50]`, $p=0.071$); vs. `Docling` (**95.2%**) $= +0.96\text{ pp}$ (`[-1.92, +4.81]`, $p=0.785$).
  - Disclosed the exact `QA_PROMPT_TEMPLATE` and deterministic NFKC/comma-stripped grading rubric verbatim in Section VI-F.

### 4. Hardware Metadata & $N=30$ Repeated Latency Protocol (`paper-results/env_metadata.json`, `latency_trials.json`)
- **Critique**: Verification latency needed multi-trial IQR statistics and explicit hardware/software logging, plus explanation of cold/warm parity.
- **Resolution**:
  - Logged exact environment (`Intel Core i5-1135G7 @ 2.40GHz`, 4C/8T, `15.79 GB` RAM, Windows 10 build 26300, Python 3.10.11, OpenJDK Temurin 17.0.21.1, and Ollama digests) in `paper-results/env_metadata.json`.
  - Measured **$N=30$ repeated trials** per corpus (`paper-results/latency_trials.json`), reporting **median (IQR)** in Table III (`5.3 (0.7)`–`11.7 (0.7) ms` cold, macro-mean **8.1 ms**; `4.6 (0.7)`–`11.8 (2.0) ms` warm, macro-mean **7.7 ms**, **225$\times$** faster than 1,734.7 ms legacy JVM) and explaining OS page-cache residency & Windows timer variance in Section VI-D.

---

## Minor & Presentation Fixes

1. **PAdES Characterization (Section II-C & Table I)**: Removed inaccurate *"visual bytes only"* phrasing; clarified PAdES container-level `/ByteRange` signing vs. missing semantic-layer digests ($H_{\text{can}}, H_{\text{man}}$), schema/capability negotiation, and CMS/X.509 overhead.
2. **Numbered Equations (Section III-B)**: Separated `key_id` and $\sigma$ into distinct numbered Equations `(6)` and `(7)`.
3. **Standardized Signs & Prose Fixes**: Standardized `-` for all token changes and `+` for `/AF` overhead across Fig. 2 and Tables III–IV; fixed Section VI-D net size change wording (`"-0.87% to -16.00%"`); tightened Listing 1 font/line so rows fit on one line (`doc_id: "refinery-pump-operating-manual"`); fixed `$\sim$0.7--3.6~s` and `\texttt{0.0\%}` typography.
4. **Clipped Figure Fixes & Border Verification (`paper/figures/`)**: Shortened Fig. 3 title (`"Cross-Parser Divergence Across Baseline Extractors"`) with wider horizontal padding and adjusted Fig. 4 `subplots_adjust(top=0.82)` + `bbox_inches='tight', pad_inches=0.12`. Programmatic margin checks verified `min=1.000` (pure white 10px top and right margins) on all three 300-DPI PNGs.
5. **Single-Blind Author Alignment (Page 1)**: Replaced `<anonymized-for-review>` with clean `https://github.com/bilalmohammed/pdf-ai-trust` placeholder (flagged in source comment to verify prior to submission).
