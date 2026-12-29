# Performance & Overhead Benchmark (`pdf-ai-trust`)

- **Tokenization**: `tiktoken (cl100k_base)`
- **Build Runs / Doc**: `3` (mean wall-clock seconds)
- **Gateway Verify Iterations / Doc**: `50` (pure Python, no JVM)
- **Overall Verify Latency**: mean **11.22 ms** | p50 **10.69 ms** | p95 **14.05 ms**

## Build Time & Verification Latency

| Document | `dita2pdf2` (s) | `dita2pdf-ai-trust` (s) | Delta (s) | Verify p50 (ms) | Verify p95 (ms) | Verify Mean (ms) |
|---|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 14.78 | 12.54 | -2.24 | 9.54 | 13.16 | 10.05 |
| `02-complex-cals-tables-footnotes` | 11.47 | 10.93 | -0.54 | 9.69 | 13.74 | 11.46 |
| `02-table-heavy` | 8.54 | 9.73 | +1.19 | 10.44 | 12.64 | 10.47 |
| `03-figure-footnote-heavy` | 8.17 | 10.18 | +2.01 | 12.32 | 15.51 | 12.89 |

## Container Size Overhead

| Document | Base PDF (B) | Sealed PDF (B) | `canonical-ai.md` (B) | `integrity-record.json` (B) | `.sig` (B) | Overhead (%) |
|---|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 11,690 | 62,039 | 1,357 | 724 | 64 | +430.7% |
| `02-complex-cals-tables-footnotes` | 10,052 | 60,458 | 1,307 | 715 | 64 | +501.5% |
| `02-table-heavy` | 17,381 | 73,675 | 6,143 | 718 | 64 | +323.9% |
| `03-figure-footnote-heavy` | 164,204 | 226,289 | 4,521 | 718 | 64 | +37.8% |

## Token Efficiency & Chunking Stats

| Document | `canonical-ai.md` Tokens | `pypdf` Tokens | `pymupdf4llm` Tokens | Savings vs `pypdf` | Savings vs `pymupdf4llm` | Chunks | Avg Words/Chunk |
|---|---:|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 268 | 331 | 368 | +19.0% | +27.2% | 4 | 53.5 |
| `02-complex-cals-tables-footnotes` | 306 | 310 | 377 | +1.3% | +18.8% | 5 | 53.8 |
| `02-table-heavy` | 1,587 | 1,600 | 2,027 | +0.8% | +21.7% | 9 | 84.6 |
| `03-figure-footnote-heavy` | 982 | 1,197 | 1,227 | +18.0% | +20.0% | 7 | 93.7 |
