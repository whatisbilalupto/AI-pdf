# Test Corpus Registry

This directory contains multi-type DITA-OT evaluation corpora and a real-world enterprise IBM Docs PDF used to benchmark `pdf-ai-trust` across parser divergence, table/footnote fidelity, RAG Q&A accuracy, security ablation, and PDF/A-3b conformance.

## Corpus Summary

| Directory | Entry File | Document Type | Key Structures Exercised | Build Pipeline |
|---|---|---|---|---|
| `01-simple-narrative/` | `policy.ditamap` | Enterprise Policy (narrative) | Headings, nested `<ul>`/`<ol>`, `<note>`, `<codeph>`, terminal states | `dita -f pdf-ai-trust` |
| `02-complex-cals-tables-footnotes/` | `complex_audit.ditamap` | Audit Edge-Case Fixture | CALS `morerows` + `namest`/`nameend`, literal pipes (`\|`), fenced codeblock blank lines, 3 footnotes | `dita -f pdf-ai-trust` |
| `02-table-heavy/` | `tables_manual.ditamap` | Table-Heavy Reference Manual | 2 CALS tables (`colspec`, `namest`/`nameend`, `morerows`, 32-row split-table stress test), `<simpletable>`, `<properties>` table, 2 footnotes | `dita -f pdf-ai-trust` |
| `03-figure-footnote-heavy/` | `figures_footnotes.ditamap` | Architecture & Annotations Guide | 3 bound `<fig>` elements with `fig-id` captions + PNG diagrams, 7 inline `<fn>` footnotes + `<xref type="fn">`, 2 typed `<codeblock>`s, 2 `<dl>` definition lists | `dita -f pdf-ai-trust` |
| `04-ibm-real-world/` | `ibm_csl_users_guide_funuga10.pdf` | Real-World IBM Docs User's Guide (25 pp., 10 tables) | Published with **Adobe Experience Manager Guides** (DITA-to-PDF); parser-divergence benchmark only (unsigned external PDF, no `/AF` seal) | Pre-built external PDF (not DITA-OT source) |

## External Source Provenance & Licensing

### `04-ibm-real-world/ibm_csl_users_guide_funuga10.pdf`

- **Document Title**: *Common Services Library for z/OS — User's Guide*, Version 1.1.0 (`SC27-6753-03`)
- **Publisher**: International Business Machines Corporation (IBM)
- **Source URL**: https://www.ibm.com/docs/en/SS2KR5_1.1.0/pdf/funuga10.pdf
- **Upstream Last-Modified Header**: `Wed, 19 Nov 2025 08:01:28 GMT`
- **Retrieval Date**: `2026-12-29`
- **File Size**: `280,056` bytes (`274 KB`)
- **Pages**: 25 (creator metadata: `AEM Guides`)
- **SHA-256**: `ae0ccf77ddf0dbb4dfde46316fe643eeeed1ff1a2190187e108c1aa5a6e2f0d2`
- **License / Copyright Notice**:
  - `© Copyright International Business Machines Corporation`
  - US Government Users Restricted Rights — Use, duplication, or disclosure restricted by GSA ADP Schedule Contract with IBM Corp.
  - Sample source programs inside the PDF carry IBM's sample-code license (copy/modify/distribute for developing conforming applications). General prose remains IBM-copyrighted documentation; **no modified DITA derivative is redistributed**.
  - Used strictly as an unmodified local real-world PDF benchmark input for cross-parser divergence evaluation (`pypdf`, `pdfplumber`, `PyMuPDF`, `pymupdf4llm`).
  - Excluded from git via `.gitignore` (`test-corpus/04-ibm-real-world/*.pdf`) to preserve Apache-2.0 repository redistribution hygiene; fetch locally with `bash scripts/fetch_ibm_corpus.sh`.

## Rebuilding All DITA Corpora

```bash
# Optional: regenerate PNG diagrams for 03-figure-footnote-heavy
.venv/bin/python scripts/generate_03_images.py

# Compile all four DITA maps with DITA-OT 4.4.2
.tools/dita-ot/bin/dita -i test-corpus/01-simple-narrative/policy.ditamap -f pdf-ai-trust -o out/01-simple-narrative
.tools/dita-ot/bin/dita -i test-corpus/02-complex-cals-tables-footnotes/complex_audit.ditamap -f pdf-ai-trust -o out/02-complex-cals-tables-footnotes
.tools/dita-ot/bin/dita -i test-corpus/02-table-heavy/tables_manual.ditamap -f pdf-ai-trust -o out/02-table-heavy
.tools/dita-ot/bin/dita -i test-corpus/03-figure-footnote-heavy/figures_footnotes.ditamap -f pdf-ai-trust -o out/03-figure-footnote-heavy
```
