# `com.bilal.dita.pdf-ai-trust` — Machine-Authoritative Verifiable AI PDF Plugin for DITA-OT

**Author:** `bilal`  
**License:** `Apache-2.0`  
**Transtype:** `pdf-ai-trust` (extends `pdf2`)  
**Requires:** DITA-OT `>= 4.0.0` (tested on `4.4.2`)

> See the root [`README.md`](../../README.md) for the complete system architecture diagram, IEEE benchmark results, macOS reproduction guide (`scripts/repro_mac.sh`), and research paper.

## Overview

`com.bilal.dita.pdf-ai-trust` extends DITA-OT `pdf2` (Apache FOP) to emit **PDF/A-3b Associated Files (`/AF`)** containers embedding four cryptographically co-bound layers:

1. **Human-Visible Layer**: Strict PDF/A-3b (`veraPDF --flavour 3b` compliant) rendered PDF with embedded DejaVu TrueType fonts, sanitized direct `COSFloat` bounding boxes (`sanitizePdfA3Boxes`), and PDF/A-3 XMP extension schemas.
2. **Canonical AI Layer (`canonical-ai.md`, `/AFRelationship /Alternative`)**: Deterministically serialized via `xsl/dita2canonical-md.xsl` from `_MERGED.xml` *before* FO pagination—preserving YAML frontmatter, heading hierarchy, compact unpadded GFM pipe tables (`|col1|col2|` and `|-|-|`, multi-row CALS spans), bound figure captions (`![caption](fig-id)`), inline footnote anchors (`[^n]`) + definitions (with `_Connect_42_` merge fragment normalization), and typed fenced code blocks while stripping running headers, footers, page numbers, index terms, and soft hyphens.
3. **Integrity Record (`integrity-record.json` + 64-byte `integrity-record.sig`, `/Data`)**: Strict **RFC 8785 (JCS)** uncompressed JSON (`PdfAiTrustEmbedder.rfc8785Canonicalize`) binding the whole-PDF byte-range digest (`sealing_mode: "whole-pdf-byterange-v1"`, hashing all bytes outside the two uncompressed metadata streams), canonical layer SHA-256, and manifest SHA-256 into `whole_document_binding_sha256`, signed with **Ed25519** (`key_id` = SHA-256 of SubjectPublicKeyInfo DER). Verified in pure Python by `VerificationGateway` (`gateway/verify_gateway.py`) via `/Catalog -> /AF -> xref` stream offsets.
4. **Negotiation Manifest (`negotiation-manifest.json`, `/Data`)**: Explicit schema version (`1.0.0`), canonical MIME variant (`text/markdown; variant=canonical-dita-v1`), required capabilities (`["gfm_tables", "bound_captions", "semantic_footnotes"]`), and `REJECT_ON_MISMATCH` fallback policy.

## Installation

```bash
# Build shaded PDFBox 3.0.8 embedder JAR first
mvn -f embedder/pom.xml -B clean package
mkdir -p plugins/com.bilal.dita.pdf-ai-trust/lib
cp embedder/target/pdf-ai-trust-embedder.jar plugins/com.bilal.dita.pdf-ai-trust/lib/pdf-ai-trust-embedder.jar

# Package & install into DITA-OT 4.4.2
python3 scripts/package_plugin.py
dita install dist/com.bilal.dita.pdf-ai-trust.zip --force
```

## Usage & DITA-OT Properties

```bash
dita -i path/to/map.ditamap -f pdf-ai-trust -o out/
```

| Ant / CLI Parameter | Description |
|---|---|
| `-Dai.trust.private.key` | Ed25519 private signing key path, raw PKCS#8 PEM string, or Base64 DER/PKCS#8 value |
| `-Dai.trust.issuer.url` | Optional publisher trust key discovery URL recorded in `integrity-record.json` |
| `-Dai.trust.keys.dir` | Directory for auto-generated local dev Ed25519 keypairs (defaults to `keys/`) |

### Signing Key Resolution Priority

1. `-Dai.trust.private.key` CLI property
2. `AI_TRUST_PRIVATE_KEY` environment variable
3. Auto-generated local development Ed25519 keypair under `keys/` (gitignored)

The private key is **never** embedded inside the PDF.
