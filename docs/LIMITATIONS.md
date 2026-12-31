# Limitations — `pdf-ai-trust`

This document records the current architectural, operational, and evaluation limitations of `io.github.whatisbilalupto.pdf-ai-trust` v1.0.0.

## 1. Source Format Coupling (DITA-OT Only)

- Canonical layer generation (`xsl/dita2canonical-md.xsl`) operates exclusively on DITA-OT's pre-layout merged XML tree (`_MERGED.xml`).
- Legacy or third-party PDFs authored in Microsoft Word, LaTeX, Adobe InDesign, or Google Docs cannot currently produce a build-time `canonical-ai.md` layer without a separate front-end adapter.
- In heterogeneous enterprise RAG deployments, unsigned external PDFs (such as the IBM Docs benchmark PDF in `test-corpus/04-ibm-real-world/`) must fall back to layout extractors (e.g., Docling, `pymupdf4llm`) with explicit untrusted provenance tags.

## 2. Single-Signer Trust Model

- `integrity-record.json` binds a single `key_id` and a single raw **FIPS 204 `ML-DSA-65`** signature (3,309 bytes; or 2,420 B for `ML-DSA-44`, 4,627 B for `ML-DSA-87`, and 64 B for deprecated legacy `Ed25519` verify-only archives).
- Multi-party co-signing (e.g., author + legal reviewer + release engineer), threshold signatures, and X.509 certificate chains are not yet supported.

## 3. No Built-In Key Revocation or Timestamping

- Consumers pin public keys out-of-band (file, environment variable, or HTTPS URL). There is no built-in CRL, OCSP, or key-transparency check for compromised keys.
- Signatures carry an informative `generated_utc` string inside `integrity-record.json` rather than an RFC 3161 cryptographic timestamp token; consequently, expired or rotated keys require external policy tracking.

## 4. Verification Runtime Requirement

- Standard desktop PDF viewers (Adobe Acrobat, Preview, Chrome PDFium) display the human-visible PDF/A-3b body and list `/AF` attachments, but they **do not** natively execute the `pdf-ai-trust` 6-stage verification gateway.
- Enforcement requires routing ingestion through the Python gateway (`gateway/verify_gateway.py`) with `cryptography >= 46` and OpenSSL 3.5+ (for native FIPS 204 `ML-DSA` support), or a conforming port implementing identical `/AF -> xref` parsing, RFC 8785 JCS canonicalization, `ML-DSA-65` verification, and whole-PDF byte-range hashing.
- Note on private key interop: BouncyCastle 1.79 emits ML-DSA PKCS#8 seeds with ASN.1 tag `0x04` (`OCTET STRING`), whereas RFC 9881 and OpenSSL 3.5+/4.x expect `[0] IMPLICIT` (`0x80`). `PdfAiTrustEmbedder` writes RFC 9881 seed-only PKCS#8 by default and accepts both encodings (plus raw 32-byte seeds) on load.
- Strict fail-closed behavior assumes the consumer does **not** implement legacy `PDFTextStripper` / `pypdf` fallback on `REJECTED` or `TRUST_REVOKED` verdicts.

## 5. PDF/A-3b & Incremental Workflow Constraints

- Any post-build PDF manipulation—including linearizing (`qpdf --linearize`), re-saving in Acrobat, adding digital annotations, or applying form fills—modifies container bytes outside `[a0, a1)` and `[b0, b1)` and intentionally invalidates `H_pdf`.
- `pdf-ai-trust` therefore fits immutable, publish-once archival/enterprise documentation rather than interactive editable PDFs.

## 6. Evaluation & Benchmark Scope

- Our primary DITA-OT corpora cover narrative policy, CALS/simpletable/properties manuals, and figure/footnote/code documentation (synthetically authored) plus one external unmodified IBM Docs User's Guide (`AEM Guides` output) for cross-parser divergence.
- CI evaluation executes the 56-question RAG benchmark with a **deterministic extractive mock LLM** so results remain reproducible without GPU/Ollama infrastructure; full generative Q&A scores require running `evaluation/rag_benchmark.py` locally with Ollama (`qwen2.5:7b-instruct-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`).
- Visual-to-semantic equivalence at **build time** (ensuring XSL-FO rendering does not silently drop, clip, or `ditaval`-filter a DITA element differently than XSLT emitted into `canonical-ai.md`) relies on the shared `_MERGED.xml` source tree rather than post-render OCR verification.
- Current DITA-OT evaluation corpora are compact (largest sealed PDF is ~226 KB, 3,143 total tokens across 4 corpora, 3 figure captions). Scaling behavior on multi-hundred-page (10–100 MB) PDFs has not yet been benchmarked.

## 7. Internationalization & Parser Implementation Corner Cases

- **Scripts & Unicode**: RFC 8785 UTF-16 code-unit sorting is implemented and unit-tested for astral-plane characters (`U+1F600` vs. `U+FF01`), but end-to-end DITA-to-PDF rendering with CJK, RTL (Arabic/Hebrew), and complex shaping fonts has not yet been evaluated.
- **Benign Fail-Closed PDF Parser Constraints** (`gateway/verify_gateway.py`):
  - `_resolve_indirect_stream_span` searches for `endobj` from the object header offset, so an uncompressed `integrity-record.json` whose `doc_id` literally contains the substring `endobj` fails closed (`REJECTED`).
  - `/Length` is parsed strictly as a direct integer inside the object dictionary; indirect `/Length` references are rejected (safe for `PdfAiTrustEmbedder` output, but relevant to alternative embedders).
- **Java Unit Test Coverage**: `embedder/` currently relies on end-to-end DITA-OT integration and Python verification tests; standalone JUnit tests under `embedder/src/test/` have not yet been added.

