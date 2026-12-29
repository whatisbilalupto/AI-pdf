# Quantitative RAG & Parser Divergence Benchmark Results

- **Tokenization**: `tiktoken (cl100k_base)`
- **Q&A Evaluation Engine**: `deterministic_mock`
- **Total Questions**: `56` (across 4 DITA-OT ground-truth corpora)

## Table 1: Parser Fidelity vs. `canonical-ai.md` Ground Truth (Aggregated)

| Extraction Method | Mean Norm. Levenshtein | Table Cell Accuracy | Footnote Binding (`[^n]`) | Footnote Content Recall | Total Tokens |
|---|---:|---:|---:|---:|---:|
| `canonical-ai.md` | 1.0000 | 199/199 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) | 3,143 |
| `pypdf` | 0.7061 | 126/199 (63.3%) | 0/12 (0.0%) | 9/12 (75.0%) | 3,438 |
| `pdfplumber` | 0.7057 | 126/199 (63.3%) | 0/12 (0.0%) | 12/12 (100.0%) | 3,247 |
| `PyMuPDF` | 0.7066 | 46/199 (23.1%) | 0/12 (0.0%) | 9/12 (75.0%) | 3,586 |
| `pymupdf4llm` | 0.6977 | 126/199 (63.3%) | 0/12 (0.0%) | 12/12 (100.0%) | 3,999 |

## Table 2: Q&A Accuracy Sweep (56 Questions)

| Extraction Method | Correct | Hallucinated | Refused | Wrong Source | Accuracy |
|---|---:|---:|---:|---:|---:|
| `canonical-ai.md` | 56 | 0 | 0 | 0 | **100.0%** |
| `pypdf` | 25 | 3 | 4 | 24 | **44.6%** |
| `pdfplumber` | 28 | 3 | 3 | 22 | **50.0%** |
| `PyMuPDF` | 12 | 3 | 4 | 37 | **21.4%** |
| `pymupdf4llm` | 33 | 3 | 3 | 17 | **58.9%** |

### Per-Category Q&A Accuracy Breakdown

| Extraction Method | Factoid | Table Lookup | Footnote | Figure Caption |
|---|---:|---:|---:|---:|
| `canonical-ai.md` | 17/17 (100%) | 24/24 (100%) | 12/12 (100%) | 3/3 (100%) |
| `pypdf` | 14/17 (82%) | 11/24 (46%) | 0/12 (0%) | 0/3 (0%) |
| `pdfplumber` | 16/17 (94%) | 12/24 (50%) | 0/12 (0%) | 0/3 (0%) |
| `PyMuPDF` | 12/17 (71%) | 0/24 (0%) | 0/12 (0%) | 0/3 (0%) |
| `pymupdf4llm` | 17/17 (100%) | 16/24 (67%) | 0/12 (0%) | 0/3 (0%) |

## Per-Document Breakdown

| Document | Type | Method | Norm. Lev. | Table Cells | Footnotes | Tokens |
|---|---|---|---:|---:|---:|---:|
| `01-simple-narrative` | Narrative Policy | `canonical-ai.md` | 1.0000 | N/A | N/A | 268 |
| `01-simple-narrative` | Narrative Policy | `pypdf` | 0.7663 | N/A | N/A | 331 |
| `01-simple-narrative` | Narrative Policy | `pdfplumber` | 0.7760 | N/A | N/A | 306 |
| `01-simple-narrative` | Narrative Policy | `PyMuPDF` | 0.7663 | N/A | N/A | 335 |
| `01-simple-narrative` | Narrative Policy | `pymupdf4llm` | 0.7735 | N/A | N/A | 368 |
| `02-complex-cals-tables-footnotes` | CALS/Code Audit Fixture | `canonical-ai.md` | 1.0000 | 12/12 | 3/3 | 306 |
| `02-complex-cals-tables-footnotes` | CALS/Code Audit Fixture | `pypdf` | 0.7363 | 6/12 | 0/3 | 310 |
| `02-complex-cals-tables-footnotes` | CALS/Code Audit Fixture | `pdfplumber` | 0.7357 | 8/12 | 0/3 | 293 |
| `02-complex-cals-tables-footnotes` | CALS/Code Audit Fixture | `PyMuPDF` | 0.7373 | 3/12 | 0/3 | 314 |
| `02-complex-cals-tables-footnotes` | CALS/Code Audit Fixture | `pymupdf4llm` | 0.7287 | 8/12 | 0/3 | 377 |
| `02-table-heavy` | Table-Heavy Manual (32-row split + spans) | `canonical-ai.md` | 1.0000 | 187/187 | 2/2 | 1,587 |
| `02-table-heavy` | Table-Heavy Manual (32-row split + spans) | `pypdf` | 0.7909 | 120/187 | 0/2 | 1,600 |
| `02-table-heavy` | Table-Heavy Manual (32-row split + spans) | `pdfplumber` | 0.7844 | 118/187 | 0/2 | 1,552 |
| `02-table-heavy` | Table-Heavy Manual (32-row split + spans) | `PyMuPDF` | 0.7917 | 43/187 | 0/2 | 1,734 |
| `02-table-heavy` | Table-Heavy Manual (32-row split + spans) | `pymupdf4llm` | 0.7588 | 118/187 | 0/2 | 2,027 |
| `03-figure-footnote-heavy` | Figures, Footnotes, DL & Code | `canonical-ai.md` | 1.0000 | N/A | 7/7 | 982 |
| `03-figure-footnote-heavy` | Figures, Footnotes, DL & Code | `pypdf` | 0.5309 | N/A | 0/7 | 1,197 |
| `03-figure-footnote-heavy` | Figures, Footnotes, DL & Code | `pdfplumber` | 0.5267 | N/A | 0/7 | 1,096 |
| `03-figure-footnote-heavy` | Figures, Footnotes, DL & Code | `PyMuPDF` | 0.5309 | N/A | 0/7 | 1,203 |
| `03-figure-footnote-heavy` | Figures, Footnotes, DL & Code | `pymupdf4llm` | 0.5298 | N/A | 0/7 | 1,227 |

## External Real-World PDF Cross-Parser Divergence (IBM Docs, Unsigned)

- **Source PDF**: `test-corpus/04-ibm-real-world/ibm_csl_users_guide_funuga10.pdf` (`AEM Guides` DITA-to-PDF, 25 pp., 10 tables; no `/AF` seal)
- **Reference Proxy**: `PyMuPDF` (pairwise divergence only; not `canonical-ai.md` ground truth)

| Parser | Similarity vs. `PyMuPDF` | Tokens | Characters |
|---|---:|---:|---:|
| `pypdf` | 0.9991 | 10,120 | 46,785 |
| `pdfplumber` | 0.9784 | 9,311 | 44,243 |
| `PyMuPDF` | 1.0000 | 10,091 | 46,772 |
| `pymupdf4llm` | 0.9760 | 9,935 | 48,596 |

## Running Full Generative LLM & Optional Docling Sweep

```bash
ollama pull qwen2.5:7b-instruct-q4_K_M
ollama pull llama3.1:8b-instruct-q4_K_M
.venv/bin/python evaluation/rag_benchmark.py --use-ollama --include-docling
```
