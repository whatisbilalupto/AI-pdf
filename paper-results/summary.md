# IEEE Benchmark Summary (Final Revision)

- **veraPDF PDF/A-3b Validation**: `6/6` compliant


## Per-Corpus Metrics (`o200k_base`)

| Corpus | Tier | Pages | Canon. | Raw Mean | Layout | 4llm | Docling | vs 4llm | vs Docling | /AF Overhead | JVM Verify (ms) | Py Cold Med (IQR) | Py Warm Med (IQR) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Policy | Controlled | 3 | 264 | 309.0 | 667 | 362 | 307 | -27.07% | -14.01% | +3.95% | 840.2 | 5.3 (0.7) | 4.6 (0.7) |
| Refinery | Controlled | 6 | 2,197 | 2302.0 | 3,005 | 2,870 | 2,808 | -23.45% | -21.76% | +5.73% | 963.6 | 5.8 (0.5) | 5.3 (0.7) |
| Compliance | Controlled | 5 | 947 | 1150.0 | 1,720 | 1,405 | 1,027 | -32.60% | -7.79% | +2.05% | 738.8 | 6.6 (0.6) | 6.1 (0.8) |
| Spec | Controlled | 12 | 4,230 | 4555.3 | 5,844 | 5,651 | 4,702 | -25.15% | -10.04% | +3.34% | 1005.7 | 8.2 (0.7) | 7.8 (0.9) |
| User Guide | External | 238 | 81,818 | 99237.0 | 119,681 | 110,123 | 96,099 | -25.70% | -14.86% | +10.14% | 3626.0 | 11.7 (0.7) | 11.8 (2.0) |
| Reference | External | 152 | 56,827 | 63632.3 | 77,645 | 69,873 | 62,296 | -18.67% | -8.78% | +6.94% | 3233.7 | 10.7 (0.9) | 10.5 (0.8) |

## Expanded Q&A Accuracy, Per-Model McNemar & Item-Clustered Bootstrap (N=52)

- **qwen2.5:7b-instruct-q4_K_M**: PyMuPDF `86.54%` (`45/52`), pymupdf4llm `88.46%` (`46/52`), Docling `94.23%` (`49/52`), Canonical `94.23%` (`49/52`) | McNemar p: vs fitz=`0.2188`, vs 4llm=`0.375`, vs docling=`1.0`
- **llama3.1:8b-instruct-q4_K_M**: PyMuPDF `98.08%` (`51/52`), pymupdf4llm `92.31%` (`48/52`), Docling `96.15%` (`50/52`), Canonical `98.08%` (`51/52`) | McNemar p: vs fitz=`1.0`, vs 4llm=`0.375`, vs docling=`1.0`

### Paired Item-Clustered Bootstrap (10,000 Resamples over 52 Question IDs)

- **canonical_vs_pymupdf**: diff=`+3.85 pp` (95% CI `[-1.92, +10.58]`, two-sided `p=0.2504`)
- **canonical_vs_pymupdf4llm**: diff=`+5.77 pp` (95% CI `[+0.00, +12.50]`, two-sided `p=0.0706`)
- **canonical_vs_docling**: diff=`+0.96 pp` (95% CI `[-1.92, +4.81]`, two-sided `p=0.7848`)
