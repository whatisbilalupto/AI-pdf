# Copy-Paste Ready IEEE Access Evaluation Tables

All numbers below are generated directly from reproducible scripts in `evaluation/` and verified on `2026-12-29` (`veraPDF 1.30.4` 4/4 PDF/A-3b PASS, `tiktoken cl100k_base`, Python 3.12.16, DITA-OT 4.4.2).

---

## Table 1: Parser Divergence & Structural Fidelity (`canonical-ai.md` Ground Truth, 4 DITA-OT Corpora)

| Extraction Method | Mean Norm. Levenshtein | Table Cell Accuracy | Footnote Binding (`[^n]`) | Footnote Content Recall | Total Tokens (`cl100k_base`) |
|---|---:|---:|---:|---:|---:|
| **`canonical-ai.md` (Ours)** | **1.0000** | **199/199 (100.0%)** | **12/12 (100.0%)** | **12/12 (100.0%)** | **3,143** |
| `pypdf` | 0.7061 | 126/199 (63.3%) | 0/12 (0.0%) | 9/12 (75.0%) | 3,438 |
| `pdfplumber` | 0.7057 | 126/199 (63.3%) | 0/12 (0.0%) | 12/12 (100.0%) | 3,247 |
| `PyMuPDF` (`fitz`) | 0.7066 | 46/199 (23.1%)* | 0/12 (0.0%) | 9/12 (75.0%) | 3,586 |
| `pymupdf4llm` | 0.6977 | 126/199 (63.3%) | 0/12 (0.0%) | 12/12 (100.0%) | 3,999 |

*\*Augmenting `PyMuPDF` with `page.find_tables()` improves table cell accuracy only marginally to **50/199 (25.1%)** (`7/12` on `02-complex-cals-tables-footnotes`, `43/187` on `02-table-heavy`). Note also that `pdfplumber` and `pymupdf4llm` recover 100% of footnote prose words but lose 100% of machine-readable anchor-to-definition bindings (`0/12`).*

*External Real-World Cross-Parser Divergence (IBM Docs `funuga10.pdf`, `AEM Guides`, 25 pp., 10 tables, unsigned — proxy reference `PyMuPDF`)*: `pypdf` 0.9991 (10,120 tok), `pdfplumber` 0.9784 (9,311 tok), `PyMuPDF` 1.0000 (10,091 tok), `pymupdf4llm` 0.9760 (9,935 tok).

---

## Table 2: Q&A Accuracy Sweep (56 Questions Across 4 Corpora)

*Evaluation mode: `deterministic_mock` extractive structure-aware evaluator (`evaluation/questions.jsonl`). Re-run on laptop with `--use-ollama` for generative dual-model scores (`qwen2.5:7b-instruct-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`).*

| Extraction Method | Correct | Hallucinated | Refused | Wrong Source | Accuracy | Factoid (17) | Table (24) | Footnote (12) | Fig. Caption (3) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`canonical-ai.md` (Ours)** | **56** | **0** | **0** | **0** | **100.0%** | **100%** | **100%** | **100%** | **100%** |
| `pymupdf4llm` | 33 | 3 | 3 | 17 | 58.9% | 100% | 67% | 0% | 0% |
| `pdfplumber` | 28 | 3 | 3 | 22 | 50.0% | 94% | 50% | 0% | 0% |
| `pypdf` | 25 | 3 | 4 | 24 | 44.6% | 82% | 46% | 0% | 0% |
| `PyMuPDF` (`fitz`) | 12 | 3 | 4 | 37 | 21.4% | 71% | 0% | 0% | 0% |

---

## Table 3: Security Ablation — Unsigned PDF/A-3b (`/AF` Only) vs. Sealed `pdf-ai-trust`

| Attack Vector | Unsigned PDF/A-3b Result | Sealed `pdf-ai-trust` Result | Caught By |
|---|---|---|---|
| **C1:** Post-signing visible text edit (`insert_text`) | ACCEPTED (naive ingester trusts stale `/AF`) | **REJECTED** (`payload_for_llm=None`) | **Stage 4** (`H_pdf` byte seal) |
| **C5:** Opaque white rectangle overlay (`saveIncr()`) | ACCEPTED (text-stripper & naive `/AF` blind) | **REJECTED** (`payload_for_llm=None`) | **Stage 4** (`P[b1:L]` covers incremental update) |
| **C6:** Decoy `canonical-ai.md` prepended to `/AF` | ACCEPTED (naive ingester returns **spoofed** payload) | **REJECTED** (`payload_for_llm=None`) | **Stage 1** (duplicate `/AF` rejection) |
| **C2:** Edit `canonical-ai.md` + recompute SHA-256 (no key) | *(N/A — no signature)* | **TRUST_REVOKED** (`payload_for_llm=None`) | **Stage 3** (`ML-DSA-65` verify first) |
| **C3:** Signed `schema_version` bumped to `"9.9.0"` | *(N/A — no manifest check)* | **CONTROLLED_FALLBACK** | **Stage 5** (schema negotiation) |
| **C4:** Missing required `"gfm_tables"` capability | *(N/A — no capability check)* | **CONTROLLED_FALLBACK** | **Stage 5** (capability negotiation) |
| **C6b:** Earlier decoy bytes / 3,310 B `.sig` / JCS space pad | *(N/A — raw scan / no JCS)* | **REJECTED** (`payload_for_llm=None`) | **Stage 1** (xref + exact len) / **Stage 2** (JCS) |
| **PQC Downgrade:** Legacy `Ed25519` PDF without opt-in flag | *(N/A — no alg policy)* | **TRUST_REVOKED** (`payload_for_llm=None`) | **Stage 3** (NIST Dec 30, 2026 policy) |
| **PQC Alg Confusion:** `ML-DSA-44` w/ 3,309 B `.sig` | *(N/A — no alg check)* | **REJECTED** (`payload_for_llm=None`) | **Stage 3** (per-alg length check) |
| **PQC Key Mismatch:** `Ed25519` key class w/ `ML-DSA-65` | *(N/A — no key check)* | **TRUST_REVOKED** (`payload_for_llm=None`) | **Stage 3** (`isinstance` key-type guard) |

---

## Table 4: Build Time, Verification Latency, Size Overhead, Token Savings & Chunking

*Build protocol = 1 discarded warm-up + 3 timed DITA-OT 4.4.2 runs/doc (mean ± SD; pre-upgrade `pdf2`/embedder baseline). Verification latency = 50 iterations/doc in pure Python with **FIPS 204 `ML-DSA-65`** (200 total runs; **overall mean 12.05 ± 4.90 ms, p50 10.89 ms, p95 18.08 ms** — just +0.14 ms median over legacy `Ed25519` p50 10.75 ms).*

| Document | `pdf2` (s) | `pdf-ai-trust` (s) | Delta (s) | Verify p50 / p95 / Mean ± SD (ms) | Base → Sealed (B) | Overhead* | `canonical` vs `pypdf` / `pymupdf4llm` Tokens | Savings vs `pymupdf4llm` | Chunks (Avg Wds) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 8.41 ± 0.27 | 9.70 ± 0.32 | +1.29 | 9.60 / 13.90 / 10.35 ± 1.91 | 11,690 → 65,290 | +458.5% | 268 vs 331 / 368 | **+27.2%** | 4 (53.5) |
| `02-complex-cals-tables-footnotes` | 7.39 ± 0.26 | 8.59 ± 0.05 | +1.20 | 10.80 / 19.50 / 12.83 ± 6.53 | 10,052 → 63,707 | +533.8% | 306 vs 310 / 377 | **+18.8%** | 5 (53.8) |
| `02-table-heavy` | 9.75 ± 1.10 | 10.24 ± 0.46 | +0.49 | 9.96 / 13.71 / 11.03 ± 3.08 | 17,381 → 76,929 | +342.6% | 1,587 vs 1,600 / 2,027 | **+21.7%** | 9 (84.6) |
| `03-figure-footnote-heavy` | 8.39 ± 0.19 | 10.92 ± 1.29 | +2.53 | 12.37 / 19.13 / 13.96 ± 5.78 | 164,204 → 229,539 | +39.8% | 982 vs 1,197 / 1,227 | **+20.0%** | 7 (96.0) |

*\*Size overhead comprises a fixed ~50 KB PDF/A-3b archival baseline (embedded DejaVu TrueType fonts + sRGB ICC output intent + XMP extension schema), Flate-compressed `canonical-ai.md` (1.3–6.1 KB raw), `integrity-record.json` (717–726 B), and the raw **3,309-byte `ML-DSA-65`** signature (+3,245 B over legacy 64 B `Ed25519`). On image-bearing documents (`03-figure-footnote-heavy`), total overhead is +39.8% (+2.0 pp vs. legacy `Ed25519` at +37.8%).*
