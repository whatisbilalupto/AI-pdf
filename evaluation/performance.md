# Performance & Overhead Benchmark (`pdf-ai-trust`)

- **Tokenization**: `tiktoken (cl100k_base)`
- **Build Protocol**: `1` discarded warm-up + `3` timed runs/doc (mean ± std dev)
- **Gateway Verify Iterations / Doc**: `50` (pure Python, no JVM)
- **Overall Verify Latency**: mean **12.05 ± 4.90 ms** | p50 **10.89 ms** | p95 **18.08 ms**

## Build Time & Verification Latency

| Document | `dita2pdf2` (s) | `dita2pdf-ai-trust` (s) | Delta (s) | Verify p50 (ms) | Verify p95 (ms) | Verify Mean ± SD (ms) |
|---|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 8.41 ± 0.27 | 9.70 ± 0.32 | +1.29 | 9.60 | 13.90 | 10.35 ± 1.91 |
| `02-complex-cals-tables-footnotes` | 7.39 ± 0.26 | 8.59 ± 0.05 | +1.20 | 10.80 | 19.50 | 12.83 ± 6.53 |
| `02-table-heavy` | 9.75 ± 1.10 | 10.24 ± 0.46 | +0.49 | 9.96 | 13.71 | 11.03 ± 3.08 |
| `03-figure-footnote-heavy` | 8.39 ± 0.19 | 10.92 ± 1.29 | +2.53 | 12.37 | 19.13 | 13.96 ± 5.78 |

## Container Size Overhead

| Document | Base PDF (B) | Sealed PDF (B) | `canonical-ai.md` (B) | `integrity-record.json` (B) | `.sig` (B) | Overhead (%) |
|---|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 11,690 | 65,290 | 1,357 | 726 | 3309 | +458.5% |
| `02-complex-cals-tables-footnotes` | 10,052 | 63,707 | 1,307 | 717 | 3309 | +533.8% |
| `02-table-heavy` | 17,381 | 76,929 | 6,143 | 720 | 3309 | +342.6% |
| `03-figure-footnote-heavy` | 164,204 | 229,539 | 4,521 | 720 | 3309 | +39.8% |

## Token Efficiency & Chunking Stats

| Document | `canonical-ai.md` Tokens | `pypdf` Tokens | `pymupdf4llm` Tokens | Savings vs `pypdf` | Savings vs `pymupdf4llm` | Chunks | Avg Words/Chunk |
|---|---:|---:|---:|---:|---:|---:|---:|
| `01-simple-narrative` | 268 | 331 | 368 | +19.0% | +27.2% | 4 | 53.5 |
| `02-complex-cals-tables-footnotes` | 306 | 310 | 377 | +1.3% | +18.8% | 5 | 53.8 |
| `02-table-heavy` | 1,587 | 1,600 | 2,027 | +0.8% | +21.7% | 9 | 84.6 |
| `03-figure-footnote-heavy` | 982 | 1,197 | 1,227 | +18.0% | +20.0% | 7 | 96.0 |
