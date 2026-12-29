# Provenance: IBM Common Services Library for z/OS — User's Guide (`funuga10.pdf`)

- **Source URL**: https://www.ibm.com/docs/en/SS2KR5_1.1.0/pdf/funuga10.pdf
- **Product / Edition**: Common Services Library for z/OS, Version 1.1.0 (`SC27-6753-03`)
- **PDF Creator**: `AEM Guides` (Adobe Experience Manager Guides — enterprise DITA-to-PDF toolchain)
- **Last-Modified (HTTP)**: `Wed, 19 Nov 2025 08:01:28 GMT`
- **Retrieval Date**: `2026-12-29`
- **Size**: `280056` bytes (25 pages, 10 tables detected by `pdfplumber`)
- **SHA-256**: `ae0ccf77ddf0dbb4dfde46316fe643eeeed1ff1a2190187e108c1aa5a6e2f0d2`
- **License / Terms**:
  - `© Copyright International Business Machines Corporation`
  - US Government Users Restricted Rights — Use, duplication or disclosure restricted by GSA ADP Schedule Contract with IBM Corp.
  - Because IBM documentation prose is proprietary copyrighted material (not Apache-2.0 or CC-BY), this file is **not** converted into a redistributed DITA map and the PDF binary is **excluded from git** (`test-corpus/04-ibm-real-world/*.pdf` in `.gitignore`). It is used strictly as an unmodified local external PDF for parser-divergence measurement (`pypdf` vs `pdfplumber` vs `PyMuPDF` vs `pymupdf4llm`).
  - Re-fetch command: `bash scripts/fetch_ibm_corpus.sh`

## Role in Evaluation

Because this external PDF does not carry a `pdf-ai-trust` `/AF` canonical layer, the `evaluation/rag_benchmark.py` harness:
1. Measures **cross-parser divergence** against `pymupdf4llm` (or `PyMuPDF`) as a reference proxy rather than asserting an embedded `canonical-ai.md` ground truth.
2. Reports its **table count, token count, and pairwise similarity** across the 4 PDF parsers separately so claims against `canonical-ai.md` remain strictly scoped to DITA-OT-authored ground-truth documents.
