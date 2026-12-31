# `io.github.whatisbilalupto.pdf-ai-trust` — Machine-Authoritative Verifiable AI PDF Plugin for DITA-OT

**License:** `Apache-2.0`  
**Transtype:** `pdf-ai-trust` (extends `pdf2`)  
**Requires:** DITA-OT `>= 4.0.0` (tested on `4.4.2`)

> See the root [`README.md`](../../README.md) for the complete architecture diagram, verification gateway details, and quick start guide.

## Overview

`io.github.whatisbilalupto.pdf-ai-trust` extends DITA-OT `pdf2` (Apache FOP) to emit **ISO 19005-3 PDF/A-3b Associated Files (`/AF`)** containers embedding four cryptographically co-bound layers:

1. **Human-Visible Layer**: Strict PDF/A-3b (`veraPDF --flavour 3b` compliant) rendered PDF with embedded DejaVu TrueType fonts, sanitized direct `COSFloat` bounding boxes (`sanitizePdfA3Boxes`), and PDF/A-3 XMP extension schemas.
2. **Canonical AI Layer (`canonical-ai.md`, `/AFRelationship /Alternative`)**: Deterministically serialized via `xsl/dita2canonical-md.xsl` from `_MERGED.xml` *before* FO pagination—preserving YAML frontmatter, heading hierarchy, compact unpadded GFM pipe tables (`|col1|col2|` and `|-|-|`, multi-row CALS spans), bound figure captions (`![caption](fig-id)`), inline footnote anchors (`[^n]`) + definitions (with `_Connect_42_` merge fragment normalization), and typed fenced code blocks while stripping running headers, footers, page numbers, index terms, and soft hyphens.
3. **Integrity Record (`integrity-record.json` + 3,309-byte `integrity-record.sig`, `/Data`)**: Strict **RFC 8785 (JCS)** uncompressed JSON (`PdfAiTrustEmbedder.rfc8785Canonicalize`) binding the whole-PDF byte-range digest (`sealing_mode: "whole-pdf-byterange-v1"`, hashing all bytes outside the two uncompressed metadata streams), canonical layer SHA-256, and manifest SHA-256 into `whole_document_binding_sha256`, signed with **FIPS 204 `ML-DSA-65`** by default (`ML-DSA-44` [2,420 B], `ML-DSA-87` [4,627 B], and deprecated legacy `Ed25519` [64 B] also supported; `key_id` = SHA-256 of SubjectPublicKeyInfo DER). Verified in pure Python by `VerificationGateway` (`gateway/verify_gateway.py`) via `/Catalog -> /AF -> xref` stream offsets.
4. **Negotiation Manifest (`negotiation-manifest.json`, `/Data`)**: Explicit schema version (`1.0.0`), canonical MIME variant (`text/markdown; variant=canonical-dita-v1`), required capabilities (`["gfm_tables", "bound_captions", "semantic_footnotes"]`), and `REJECT_ON_MISMATCH` fallback policy.

## Installation

```bash
# Build shaded PDFBox 3.0.8 embedder JAR first
mvn -f embedder/pom.xml -B clean package
mkdir -p plugins/io.github.whatisbilalupto.pdf-ai-trust/lib
cp embedder/target/pdf-ai-trust-embedder.jar plugins/io.github.whatisbilalupto.pdf-ai-trust/lib/pdf-ai-trust-embedder.jar

# Package & install into DITA-OT 4.4.2
python3 scripts/package_plugin.py
dita install dist/io.github.whatisbilalupto.pdf-ai-trust-1.0.0.zip --force
```

## Usage & DITA-OT Properties

```bash
dita -i path/to/map.ditamap -f pdf-ai-trust -o out/
```

| Ant / CLI Parameter | Description |
|---|---|
| `-Dai.trust.private.key` | ML-DSA-65/44/87 (or legacy Ed25519) private signing key path, RFC 9881/BC PKCS#8 PEM string, or Base64 seed/DER value |
| `-Dai.trust.signature.algorithm` | Signature algorithm: `ML-DSA-65` (default, FIPS 204), `ML-DSA-44`, `ML-DSA-87`, or deprecated legacy `Ed25519` |
| `-Dai.trust.issuer.url` | Optional publisher trust key discovery URL recorded in `integrity-record.json` |
| `-Dai.trust.keys.dir` | Directory for auto-generated local dev keypairs (`ai-trust-mldsa65-*.pem` by default under `keys/`) |

## Key Management & Public Key Hosting

1. **Generate an ML-DSA-65 keypair (OpenSSL 3.5+ / 4.x) and compute `key_id` (SHA-256 of X.509 SPKI DER)**:
   ```bash
   openssl genpkey -algorithm ML-DSA-65 -out ai-trust-mldsa65-private.pem
   openssl pkey -in ai-trust-mldsa65-private.pem -pubout -out public.pem
   openssl pkey -pubin -in public.pem -outform DER | sha256sum
   ```
   *(Legacy `Ed25519` is deprecated immediately per NIST's Dec 30, 2026 announcement and disallowed for new signatures after Dec 31, 2027. `VerificationGateway` rejects `Ed25519` by default unless `--allow-legacy-ed25519` is passed.)*
2. **Supply the private key at build time** (never embedded inside PDFs):
   - `-Dai.trust.private.key=/path/to/ai-trust-mldsa65-private.pem` (highest priority)
   - `AI_TRUST_PRIVATE_KEY` environment variable (recommended for CI/CD secrets)
   - Local gitignored `keys/` directory (auto-generated fallback for local development)
3. **Host `public.pem` at a public HTTPS URL** (e.g., `https://docs.example.com/.well-known/pdf-ai-trust/public.pem` or GitHub Pages) and optionally record it in builds with `-Dai.trust.issuer.url=<https-url>`.
4. **Validate a PDF against the hosted public key**:
   ```bash
   python gateway/verify_gateway.py out/manual.pdf --public-key-url https://docs.example.com/.well-known/pdf-ai-trust/public.pem
   ```
   *(Pass `--allow-insecure-local` only when testing against `http://127.0.0.1` or `http://localhost`, and `--allow-legacy-ed25519` only for pre-migration archival PDFs.)*
