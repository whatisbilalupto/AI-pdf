# Formal Threat Model — `pdf-ai-trust`

This document defines the adversary model, trust assumptions, attack-to-defense mapping across the 6-stage verification gateway ([`gateway/verify_gateway.py`](../gateway/verify_gateway.py)), and explicit non-goals for `io.github.whatisbilalupto.pdf-ai-trust`.

## 1. Security Goals

`pdf-ai-trust` provides two security guarantees for publisher-controlled PDF/A-3b documents ingested by Retrieval-Augmented Generation (RAG) and LLM agent pipelines:

1. **Authenticity & Non-Equivocation of Machine Truth**: The `canonical-ai.md` payload released to an LLM (`payload_for_llm`) originates from an authorized publisher holding the pinned **FIPS 204 `ML-DSA-65`** private signing key (with crypto-agile support for `ML-DSA-44` and `ML-DSA-87`).
2. **Visual-to-Machine Byte Binding**: Any post-signing modification to *any* byte of the PDF container outside the two uncompressed integrity streams (`integrity-record.json` and `integrity-record.sig`)—including page content streams, fonts, images, vector overlays, XMP metadata, Catalog entries, `xref` tables, or incremental appends after `%%EOF`—invalidates the whole-PDF seal (`H_pdf`) and blocks ingestion fail-closed.

## 2. Adversary Capabilities (In-Scope)

An attacker who intercepts a signed PDF/A-3b document in transit, at rest, or in an untrusted repository **CAN**:

- Modify visible page text, content streams, images, fonts, or metadata anywhere in the PDF post-signing (**Challenge 1**).
- Append incremental PDF updates (`saveIncr()`) including opaque white/colored rectangle overlays that obscure text visually while leaving `PDFTextStripper` text extraction unchanged (**Challenge 5**).
- Modify `canonical-ai.md` or `negotiation-manifest.json` inside `/AF`, recompute SHA-256 digests (`H_can`, `H_man`, `H_bind`), and rewrite `integrity-record.json` without possessing the publisher's ML-DSA private key (**Challenge 2**).
- Inject decoy byte sequences identical to `integrity-record.json` or `integrity-record.sig` at earlier object offsets, add duplicate `/AF` entries, diverge `/EF /F` vs `/EF /UF` references, compress metadata streams, pad `integrity-record.json` with trailing spaces, or append an extra byte to `integrity-record.sig` (**Challenge 6**).
- Attempt **algorithm/length confusion** (e.g., claiming `ML-DSA-44` [2,420 B] with a 3,309-byte `ML-DSA-65` signature), **key-type confusion** (pairing an `Ed25519` public key with `ML-DSA-65`), or **algorithm downgrade** to deprecated legacy `Ed25519`.
- Corrupt the PDF `xref` table offsets or declare mismatched `/Length` values.
- Attempt HTTP downgrade or 302 redirect attacks when the consumer fetches a pinned public key via `--public-key-url`.
- Replace a validly signed PDF with a different validly signed PDF using an unsupported `schema_version` (**Challenge 3**) or requiring capabilities the consumer does not implement (**Challenge 4**).

## 3. Adversary Limitations (Assumed Infeasible)

Under standard post-quantum cryptographic assumptions, the attacker **CANNOT**:

- Extract, steal, or forge the publisher's `ML-DSA-65` (or `ML-DSA-44` / `ML-DSA-87`) private signing key.
- Compromise the out-of-band pinned public key distribution channel (e.g., HTTPS endpoint using post-quantum/hybrid TLS with `ML-KEM`, CI secret store, or pre-deployed `keys/*.pem`).
- Break **SHA-256 (FIPS 180-4)** collision/preimage resistance or **ML-DSA (FIPS 204)** EUF-CMA security under classical or cryptographically relevant quantum adversaries (CRQCs). Note: Per NIST's Dec 30, 2026 accelerating transition announcement, ECC `< 384` bits (`Ed25519`, `P-256`) is deprecated immediately and disallowed for new signatures after Dec 31, 2027; `Ed25519` is therefore **rejected by default** at Stage 3.
- Modify the verification gateway executable or consumer runtime memory.

## 4. Trust Assumptions

1. **Trusted Publisher & Build Environment**: The DITA source files (`_MERGED.xml`), XSLT 3.0 stylesheet (`dita2canonical-md.xsl`), Apache FOP renderer, and `PdfAiTrustEmbedder` running in CI are trusted at build time.
2. **Out-of-Band Key Pinning**: Verifiers obtain publisher ML-DSA public keys out-of-band via `--pubkey`, `--public-key-url` (HTTPS enforced; HTTP redirects blocked; 64 KiB cap — note `ML-DSA-65` SPKI DER is 1,974 B), `AI_TRUST_PUBLIC_KEY`, or `--keys-dir`. Keys are indexed exclusively by `key_id = SHA-256(SubjectPublicKeyInfo DER)`.
3. **Fail-Closed Consumer Integration**: Downstream RAG pipelines ingest *only* `VerificationResult.payload_for_llm` when `status == TrustDecision.TRUSTED` and never fall back silently to raw glyph scraping upon `REJECTED` or `TRUST_REVOKED`.

## 5. Attack-to-Defense Mapping (Stages 1–5)

| Attack Vector | Challenge / Test | Gateway Stage | Mechanism | Terminal Verdict |
|---|---|---|---|---|
| Post-signing visible text / byte edit | Challenge 1 | **Stage 4** | Whole-PDF SHA-256 `H_pdf = SHA256(P_sealed)` mismatch | `REJECTED` |
| Edit `canonical-ai.md` + recompute SHA-256 without key | Challenge 2 | **Stage 3** | `ML-DSA_Verify(pk, sig, record)` fails *before* trusting hashes | `TRUST_REVOKED` |
| Deprecated legacy `Ed25519` downgrade attempt | PQC Policy Test | **Stage 3** | Rejected unless explicit `--allow-legacy-ed25519` opt-in | `TRUST_REVOKED` |
| Unknown `key_id`, unsupported `signature_algorithm`, or key-type mismatch | Stage 3 Guard | **Stage 3** | Pinned `key_id` lookup, allowlist, & `isinstance(pub_key, cls)` check | `TRUST_REVOKED` |
| Algorithm-length confusion (e.g., `ML-DSA-44` w/ 3,309 B sig) | PQC Policy Test | **Stage 3** | Exact per-algorithm signature length check (`2420 / 3309 / 4627 / 64`) | `REJECTED` |
| Signed `schema_version` bumped (e.g. `"9.9.0"`) | Challenge 3 | **Stage 5** | `schema_version in supported_versions` check | `CONTROLLED_FALLBACK` |
| Missing required consumer capability (e.g. `gfm_tables`) | Challenge 4 | **Stage 5** | `required_capabilities <= capabilities` subset check | `CONTROLLED_FALLBACK` |
| Opaque rectangle overlay via `saveIncr()` | Challenge 5 | **Stage 4** | `P[b1:L]` includes incremental update; `H_pdf` mismatch | `REJECTED` |
| Earlier decoy `integrity-record.json` / `.sig` bytes in PDF | Challenge 6 | **Stage 1 + Stage 4** | `/Catalog -> /AF -> xref` offset resolution (never raw-byte scan) + `H_pdf` mismatch | `REJECTED` |
| Duplicate `/AF` entry or `/EF /F != /EF /UF` divergence | Stage 1 Guard | **Stage 1** | Unique filename map & indirect ref `(idnum, gen)` equality | `REJECTED` |
| 3,310-byte `integrity-record.sig` or compressed `/Filter` | Challenge 6 | **Stage 1** | Exact allowlisted span (`2420/3309/4627/64` B) & uncompressed enforcement | `REJECTED` |
| Trailing whitespace / non-canonical JSON key order | Challenge 6 | **Stage 2** | Byte-exact RFC 8785 (JCS) equality check | `REJECTED` |
| Corrupted PDF `xref` offset table | Audit Extension | **Stage 1** | Object header, `/Length`, slice, and `endstream` assertions | `REJECTED` |
| HTTP downgrade / SSRF redirect on `--public-key-url` | URL Tests | **Stage 3** | HTTPS-only scheme + `_NoRedirectHandler` + 64 KiB cap | Raises `ValueError` |

## 6. Non-Goals / Out of Scope

- **Key Revocation Infrastructure**: Online CRL/OCSP checks, transparency logs, or automated key-rotation registries are out of scope (handled operationally by updating the consumer's pinned key store).
- **Cryptographic Timestamping (RFC 3161)**: Signatures do not prove signing time against a trusted Time Stamping Authority (TSA).
- **PAdES Long-Term Validation (LTV)**: No `/DSS` dictionary, X.509 CA chain embedding, or ETSI EN 319 142-1 conformance.
- **Malicious Publisher Protection**: Because the publisher is trusted at build time, semantic disagreement authored deliberately inside the source DITA XML before signing is out of scope.
- **Digital Rights Management (DRM) & Confidentiality**: `pdf-ai-trust` ensures *integrity and authenticity*, not secrecy or copy protection.
- **Prompt Injection Defense Against Validated Content**: Legitimate prose authored by the trusted publisher is passed verbatim in `payload_for_llm`; downstream application guardrails remain responsible for prompt isolation.
