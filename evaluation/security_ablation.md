# Security Ablation Study: Unsigned PDF/A-3b vs. Sealed `pdf-ai-trust`

To prove that the cryptographic whole-PDF byte seal (`whole-pdf-byterange-v1`) and `/Catalog -> /AF -> xref` anti-shadow resolution—not mere PDF/A-3b `/AF` embedding—are what detect adversarial tampering, we executed controlled ablation tests in [`tests/test_challenges.py`](../tests/test_challenges.py).

For each attack below, the exact same mutation is applied to:
1. **Unsigned PDF/A-3b (`/AF` only, NO seal)**: Retains the `canonical-ai.md` `/AF` attachment inside an otherwise valid PDF/A-3b container, consumed by a naive `/AF` first-match ingester (`_naive_af_ingester`).
2. **Sealed `pdf-ai-trust` Container**: Verified via `VerificationGateway.verify()` (6-stage fail-closed pipeline).

## Ablation Results Table

| Attack | Unsigned PDF/A-3b Result | Sealed `pdf-ai-trust` Result | Caught By (Stage X) |
|---|---|---|---|
| **Challenge 1**: Post-signing visible byte/text edit (`page.insert_text`) | **ACCEPTED / TRUSTED** (naive ingester returns `canonical-ai.md` unaware of visible edit) | **REJECTED** (`payload_for_llm=None`) | **Stage 4** (Whole-PDF SHA-256 `H_pdf = SHA256(P_sealed)` mismatch) |
| **Challenge 5**: Opaque white rectangle incremental overlay (`doc.saveIncr()`) | **ACCEPTED / TRUSTED** (naive ingester & text-stripper remain blind to visual overlay) | **REJECTED** (`payload_for_llm=None`) | **Stage 4** (`P[b1:L]` covers incremental update bytes; `H_pdf` mismatch) |
| **Challenge 6**: Decoy `canonical-ai.md` prepended to `/AF` array | **ACCEPTED / SPOOFED** (naive first-match ingester returns attacker's spoofed Markdown) | **REJECTED** (`payload_for_llm=None`) | **Stage 1** (Duplicate `/AF` entry detection via `/Catalog -> /AF` traversal) |

*(Additional non-ablation Challenge Suite protections verified in `tests/test_challenges.py` and `tests/test_audit_extensions.py`:)*

| Attack | Sealed `pdf-ai-trust` Result | Caught By (Stage X) |
|---|---|---|
| **Challenge 2**: Edit `canonical-ai.md` + recompute SHA-256 without private key | **TRUST_REVOKED** (`payload_for_llm=None`) | **Stage 3** (`ML-DSA-65` verify fails before trusting hashes) |
| **Challenge 3**: Validly signed manifest `schema_version` bumped to `"9.9.0"` | **CONTROLLED_FALLBACK** (`payload_for_llm=None`) | **Stage 5** (Schema version negotiation) |
| **Challenge 4**: Consumer missing required `"gfm_tables"` capability | **CONTROLLED_FALLBACK** (`payload_for_llm=None`) | **Stage 5** (Capability enforcement) |
| **Challenge 6b**: Earlier decoy `integrity-record.json` bytes + 3,310 B `.sig` + JCS space pad | **REJECTED** (`payload_for_llm=None`) | **Stage 1** (xref offset span + exact length guard) / **Stage 2** (strict RFC 8785 JCS) |
| **PQC Downgrade**: Validly signed legacy `Ed25519` PDF without opt-in flag | **TRUST_REVOKED** (`payload_for_llm=None`) | **Stage 3** (NIST Dec 30, 2026 deprecation policy) |
| **PQC Alg Confusion**: `ML-DSA-44` claimed with 3,309 B `ML-DSA-65` `.sig` | **REJECTED** (`payload_for_llm=None`) | **Stage 3** (Per-algorithm exact signature length) |
| **PQC Key-Type Mismatch**: `Ed25519` key class under `ML-DSA-65` `key_id` | **TRUST_REVOKED** (`payload_for_llm=None`) | **Stage 3** (`isinstance(pub_key, expected_key_cls)`) |

## Reproducing the Ablation Suite

```bash
.venv/bin/pytest tests/test_challenges.py -k ablation -v
```
