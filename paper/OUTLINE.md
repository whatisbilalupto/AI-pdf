# IEEE Access Paper Outline — `pdf-ai-trust`

**Working Title:** *`pdf-ai-trust`: Cryptographically Sealed, Pre-Layout Canonical AI Layers for Verifiable Enterprise PDF Ingestion*

---

## Abstract (143 words)

Enterprise Retrieval-Augmented Generation (RAG) pipelines routinely extract text from archival PDFs using post-hoc layout parsers (`pypdf`, `pdfplumber`, `PyMuPDF`, `pymupdf4llm`). Because pagination flattens logical structure into 2D glyph coordinates, parsers diverge on spanning tables, footnotes, and figure captions—while providing no cryptographic proof that extracted text matches the visual document approved by signers. We present `pdf-ai-trust`, an open-source DITA-OT 4.4.2 plugin, Apache PDFBox 3.0.8 embedder, and pure-Python six-stage fail-closed verification gateway. At build time, `pdf-ai-trust` embeds a pre-layout YAML and compact GitHub-Flavored Markdown layer (`canonical-ai.md`) inside ISO 19005-3 (PDF/A-3b) Associated Files (`/AF`), sealed to the complete PDF byte stream via SHA-256, RFC 8785 (JCS), and post-quantum FIPS 204 `ML-DSA-65` signatures (3,309 B; legacy `Ed25519` rejected by default). Across four DITA-OT corpora, it achieves 100% table and footnote fidelity, cuts prompt tokens 21.4% versus `pymupdf4llm`, defeats tampering and downgrade attacks, and verifies in 10.89 ms median.

*(Verified ≤150 words — synced with `paper/ieee_access_draft.tex`.)*

---

## 1. Key Contributions (3 Bullets)

1. **Dual-Truth Pre-Layout Publication Pipeline (`DITA-OT 4.4.2` + `PDFBox 3.0.8`)**: A standards-compliant ISO 19005-3 (PDF/A-3b) Associated Files (`/AF`) architecture that compiles `canonical-ai.md` directly from pre-layout `_MERGED.xml` via XSLT 3.0—eliminating pagination-induced loss of CALS `colspec`/`namest`/`nameend`/`morerows` spans, literal pipes, bound figure captions, inline footnotes, and typed code blocks while passing strict `veraPDF 1.30.4` PDF/A-3b validation.
2. **Post-Quantum Whole-PDF Byte-Range Sealing & Cross-Language JCS Binding**: A crypto-agile two-pass in-place sealing scheme (`whole-pdf-byterange-v1`) that hashes 100% of PDF bytes outside two uncompressed xref-resolved integrity streams (`integrity-record.json` and 3,309-byte FIPS 204 `ML-DSA-65` `integrity-record.sig`, with RFC 9881 seed-only PKCS#8 interoperability across Java BC 1.79 and Python `cryptography`/OpenSSL 4.x), closing opaque visual overlays (Challenge 5) and ECC deprecation risk (NIST Dec 30, 2026) without JVM verification overhead.
3. **Fail-Closed 6-Stage Verification Gateway & Empirical Security/RAG Evaluation**: A pure-Python verification gateway (`VERIFY -> TRUST -> LLM INGEST`, rejecting legacy `Ed25519` by default) paired with a structure-aware Markdown chunker, evaluated across 5 extraction methods, 56 structured Q&A probes, controlled unsigned-vs-sealed & PQC downgrade ablations, build/verify overhead measurements, and a real-world IBM Docs User's Guide (`AEM Guides`).

---

## 2. Section Structure

1. **I. Introduction** — Visual truth vs. machine truth; parser divergence; enterprise trust gap; PQC transition urgency (NIST Dec 30, 2026); summary of contributions.
2. **II. Background & Related Work**
   - *Archival Standards*: ISO 19005-3 (`PDF/A-3b`) Associated Files (`/AF`, `/AFRelationship`).
   - *Document Signatures & PQC Standards*: `PAdES` (ETSI EN 319 142-1), `FIPS 204` (`ML-DSA`), `RFC 9881`, NIST Dec 30, 2026 ECC `< 384`-bit deprecation (`Ed25519`).
   - *Canonical Serialization*: `RFC 8785` (JSON Canonicalization Scheme, JCS) for deterministic cross-language `ML-DSA-65` signing.
   - *Neural & Heuristic PDF Extraction*: `Docling`, `pymupdf4llm`, `PyMuPDF`, `pdfplumber`, `pypdf` (inferred meaning vs. publisher-attested meaning).
   - *Structured Publishing*: `DITA-OT 4.4.2`, OASIS DITA 1.3 (`_MERGED.xml`), XSLT 3.0.
3. **III. Threat Model & Trust Assumptions** *(summarizes [`docs/THREAT_MODEL.md`](../docs/THREAT_MODEL.md))*
   - Attacker capabilities (post-signing edits, opaque overlays via `saveIncr()`, decoy `/AF` & byte-pattern injection, hash recomputation without private key, schema bumping, legacy `Ed25519` downgrade, algorithm-length/key-type confusion).
   - Cryptographic assumptions (`ML-DSA` EUF-CMA against classical/CRQC adversaries, SHA-256 collision resistance, out-of-band pinned `key_id` distribution over `ML-KEM`-capable HTTPS).
   - Non-goals (CRL/OCSP revocation, RFC 3161 timestamping, PAdES LTV, malicious publisher, DRM).
4. **IV. System Design & Architecture**
   - Four-layer PDF/A-3b container (`/Alternative` Markdown, `/Data` uncompressed JCS + 3,309 B `ML-DSA-65` `.sig`, `/Data` negotiation manifest).
   - Pre-layout XSLT 3.0 canonicalization (`dita2canonical-md.xsl`).
   - `sanitizePdfA3Boxes` for ISO 19005-3 Clause 6.1.13 compliance.
   - Two-pass sealing math: $H_{\text{pdf}}$, $H_{\text{can}}$, $H_{\text{man}}$, $H_{\text{bind}}$, plus RFC 9881 seed-only PKCS#8 interop note (BC 1.79 tag `0x04` vs. RFC 9881 `[0] IMPLICIT` `0x80`).
   - 6-stage fail-closed verification gateway & structure-aware chunker (`gateway/chunker.py`).
5. **V. Experimental Evaluation** *(populate directly from [`paper/EVALUATION_TABLES.md`](EVALUATION_TABLES.md))*
   - *Corpus*: `01-simple-narrative`, `02-complex-cals-tables-footnotes`, `02-table-heavy`, `03-figure-footnote-heavy`, plus unmodified external IBM Docs `funuga10.pdf` (`AEM Guides`, 25 pp., 10 tables).
   - *Table 1*: Parser Divergence & Structural Fidelity (`canonical-ai.md` vs. 4 parsers, plus footnote content recall).
   - *Table 2*: 56-Question RAG Q&A Accuracy Sweep (per-category breakdown).
   - *Table 3*: Security Ablation (Unsigned PDF/A-3b vs. Sealed `pdf-ai-trust`, Challenges 1, 5, 6, plus PQC downgrade/confusion guards).
   - *Table 4*: Performance & Overhead (warmed-up build mean ± SD, pure-Python `ML-DSA-65` verify latency p50 10.89 ms / p95 18.08 ms / mean 12.05 ± 4.90 ms, size overhead +3,245 B vs. Ed25519, token savings, chunking stats).
   - *PDF/A-3b Compliance*: 4/4 `ML-DSA-65`-signed PDFs passing `veraPDF 1.30.4 --flavour 3b`.
6. **VI. Limitations & Future Work** *(summarizes [`docs/LIMITATIONS.md`](../docs/LIMITATIONS.md))*
   - DITA-OT source coupling; single-signer `ML-DSA-65` model; `cryptography >= 46` / OpenSSL 3.5+ runtime requirement; no built-in revocation/RFC 3161; CI mock LLM vs. full dual-model Ollama sweep; scale/Unicode/build-time checks.
   - Future work: Docling hybrid two-tier ingestion, LaTeX/DOCX adapters, multi-party signing & transparency logs, native PDF viewer verification extensions.
7. **VII. Conclusion**

---

## 3. Target Venue Checklist (IEEE Access)

- [x] Open-source reproducible artifact (`Apache-2.0` plugin, `ML-DSA-65` FIPS 204 default, `veraPDF 1.30.4` 4/4 PASS, CI `30/30` tests)
- [x] Formal Threat Model & Limitations documentation (updated for FIPS 204 + NIST Dec 30, 2026)
- [x] Multi-type DITA corpus + real-world external IBM Docs PDF with SHA-256 provenance (binary gitignored)
- [x] Controlled security ablation (unsigned PDF/A-3b vs. sealed `pdf-ai-trust` + PQC downgrade/confusion guards)
- [x] Reproducible benchmark scripts (`evaluation/rag_benchmark.py`, `evaluation/performance.py`)
- [x] IEEEtran LaTeX tables (`paper/tables.tex`), manuscript draft (`paper/ieee_access_draft.tex`), `paper/references.bib` (incl. `fips204`, `rfc9881`, `nist2026_pqc`), and vector PDF plots (`paper/figures/*.pdf`)
- [ ] Laptop step: execute `rag_benchmark.py --use-ollama` (`qwen2.5:7b-instruct-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`) to replace mock-LLM Table 2 with live generative scores.
- [ ] Laptop step: run `rag_benchmark.py --include-docling` to add `Docling` row to Table 1.
- [ ] Overleaf step: compile `paper/ieee_access_draft.tex` with the official IEEE Access LaTeX class and check page/float formatting.
