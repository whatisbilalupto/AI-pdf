# IEEE Access Paper Outline — `pdf-ai-trust`

**Working Title:** *`pdf-ai-trust`: Cryptographically Sealed, Pre-Layout Canonical AI Layers for Verifiable Enterprise PDF Ingestion*

---

## Abstract (147 words)

Enterprise Retrieval-Augmented Generation (RAG) pipelines routinely extract text from archival PDFs using post-hoc layout parsers (`pypdf`, `pdfplumber`, `PyMuPDF`, `pymupdf4llm`). Because pagination flattens logical structure into 2D glyph coordinates, parsers diverge on spanning tables, footnotes, and figure captions—while providing no cryptographic proof that extracted text matches the visual document approved by signers. We present `pdf-ai-trust`, an open-source DITA-OT 4.4.2 plugin, Apache PDFBox 3.0.8 embedder, and pure-Python six-stage fail-closed verification gateway. At build time, `pdf-ai-trust` embeds a pre-layout YAML and compact GitHub-Flavored Markdown layer (`canonical-ai.md`) inside ISO 19005-3 (PDF/A-3b) Associated Files (`/AF`), sealed to the complete PDF byte stream via SHA-256, RFC 8785 (JCS), and 64-byte Ed25519 signatures. Across four DITA-OT corpora, it achieves 100% table and footnote fidelity, cuts prompt tokens 21.4% versus `pymupdf4llm`, defeats byte-edit, overlay, and decoy `/AF` attacks, and verifies in 10.75 ms median; cross-parser divergence is also reported on an unsigned IBM Docs PDF.

*(Verified ≤150 words — synced with `paper/ieee_access_draft.tex`.)*

---

## 1. Key Contributions (3 Bullets)

1. **Dual-Truth Pre-Layout Publication Pipeline (`DITA-OT 4.4.2` + `PDFBox 3.0.8`)**: A standards-compliant ISO 19005-3 (PDF/A-3b) Associated Files (`/AF`) architecture that compiles `canonical-ai.md` directly from pre-layout `_MERGED.xml` via XSLT 3.0—eliminating pagination-induced loss of CALS `colspec`/`namest`/`nameend`/`morerows` spans, literal pipes, bound figure captions, inline footnotes, and typed code blocks while passing strict `veraPDF 1.30.4` PDF/A-3b validation.
2. **Whole-PDF Byte-Range Cryptographic Sealing & Cross-Language JCS Binding**: A two-pass in-place sealing scheme (`whole-pdf-byterange-v1`) that hashes 100% of PDF bytes outside two uncompressed xref-resolved integrity streams (`integrity-record.json` and 64-byte `integrity-record.sig`), closing opaque visual overlays (Challenge 5) and incremental appends without JVM verification overhead, using byte-identical RFC 8785 (JCS) canonicalization across Java and Python.
3. **Fail-Closed 6-Stage Verification Gateway & Empirical Security/RAG Evaluation**: A pure-Python verification gateway (`VERIFY -> TRUST -> LLM INGEST`) paired with a structure-aware Markdown chunker, evaluated across 5 extraction methods, 56 structured Q&A probes, controlled unsigned-vs-sealed security ablations, build/verify overhead measurements, and a real-world IBM Docs User's Guide (`AEM Guides`).

---

## 2. Section Structure

1. **I. Introduction** — Visual truth vs. machine truth; parser divergence; enterprise trust gap; summary of contributions.
2. **II. Background & Related Work**
   - *Archival Standards*: ISO 19005-3 (`PDF/A-3b`) Associated Files (`/AF`, `/AFRelationship`).
   - *Document Signatures*: `PAdES` (ETSI EN 319 142-1), PDF incremental byte-range signatures vs. whole-PDF AI-layer co-binding.
   - *Canonical Serialization*: `RFC 8785` (JSON Canonicalization Scheme, JCS) for deterministic cross-language Ed25519 signing.
   - *Neural & Heuristic PDF Extraction*: `Docling`, `pymupdf4llm`, `PyMuPDF`, `pdfplumber`, `pypdf` (inferred meaning vs. publisher-attested meaning).
   - *Structured Publishing*: `DITA-OT 4.4.2`, OASIS DITA 1.3 (`_MERGED.xml`), XSLT 3.0.
3. **III. Threat Model & Trust Assumptions** *(summarizes [`docs/THREAT_MODEL.md`](../docs/THREAT_MODEL.md))*
   - Attacker capabilities (post-signing edits, opaque overlays via `saveIncr()`, decoy `/AF` & byte-pattern injection, hash recomputation without private key, schema bumping).
   - Cryptographic assumptions (Ed25519 unforgeability, SHA-256 collision resistance, out-of-band pinned `key_id` distribution).
   - Non-goals (CRL/OCSP revocation, RFC 3161 timestamping, PAdES LTV, malicious publisher, DRM).
4. **IV. System Design & Architecture**
   - Four-layer PDF/A-3b container (`/Alternative` Markdown, `/Data` uncompressed JCS + 64B `.sig`, `/Data` negotiation manifest).
   - Pre-layout XSLT 3.0 canonicalization (`dita2canonical-md.xsl`).
   - `sanitizePdfA3Boxes` for ISO 19005-3 Clause 6.1.13 compliance.
   - Two-pass sealing math: $H_{\text{pdf}}$, $H_{\text{can}}$, $H_{\text{man}}$, $H_{\text{bind}}$.
   - 6-stage fail-closed verification gateway & structure-aware chunker (`gateway/chunker.py`).
5. **V. Experimental Evaluation** *(populate directly from [`paper/EVALUATION_TABLES.md`](EVALUATION_TABLES.md))*
   - *Corpus*: `01-simple-narrative`, `02-complex-cals-tables-footnotes`, `02-table-heavy`, `03-figure-footnote-heavy`, plus unmodified external IBM Docs `funuga10.pdf` (`AEM Guides`, 25 pp., 10 tables).
   - *Table 1*: Parser Divergence & Structural Fidelity (`canonical-ai.md` vs. 4 parsers, plus footnote content recall).
   - *Table 2*: 56-Question RAG Q&A Accuracy Sweep (per-category breakdown).
   - *Table 3*: Security Ablation (Unsigned PDF/A-3b vs. Sealed `pdf-ai-trust`, Challenges 1, 5, 6).
   - *Table 4*: Performance & Overhead (warmed-up build mean ± SD, verify latency p50/p95/mean ± SD, size overhead, token savings, chunking stats).
   - *PDF/A-3b Compliance*: 4/4 compiled PDFs passing `veraPDF 1.30.4 --flavour 3b`.
6. **VI. Limitations & Future Work** *(summarizes [`docs/LIMITATIONS.md`](../docs/LIMITATIONS.md))*
   - DITA-OT source coupling; single-signer model; no built-in revocation/RFC 3161; runtime gateway requirement; CI mock LLM vs. full dual-model Ollama sweep; scale/Unicode/build-time checks.
   - Future work: Docling hybrid two-tier ingestion, LaTeX/DOCX adapters, multi-party signing & transparency logs, native PDF viewer verification extensions.
7. **VII. Conclusion**

---

## 3. Target Venue Checklist (IEEE Access)

- [x] Open-source reproducible artifact (`Apache-2.0` plugin, `veraPDF 1.30.4` 4/4 PASS, CI `26/26` green)
- [x] Formal Threat Model & Limitations documentation
- [x] Multi-type DITA corpus + real-world external IBM Docs PDF with SHA-256 provenance (binary gitignored)
- [x] Controlled security ablation (unsigned PDF/A-3b vs. sealed `pdf-ai-trust`)
- [x] Reproducible benchmark scripts (`evaluation/rag_benchmark.py`, `evaluation/performance.py`)
- [x] IEEEtran LaTeX tables (`paper/tables.tex`), manuscript draft (`paper/ieee_access_draft.tex`), `paper/references.bib`, and vector PDF plots (`paper/figures/*.pdf`)
- [ ] Laptop step: execute `rag_benchmark.py --use-ollama` (`qwen2.5:7b-instruct-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`) to replace mock-LLM Table 2 with live generative scores.
- [ ] Laptop step: run `rag_benchmark.py --include-docling` to add `Docling` row to Table 1.
- [ ] Overleaf step: compile `paper/ieee_access_draft.tex` with the official IEEE Access LaTeX class and check page/float formatting.
