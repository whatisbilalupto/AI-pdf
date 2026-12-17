# `com.bilal.dita.pdf-ai-trust` — Machine-Authoritative Verifiable AI PDF Plugin for DITA-OT

**Author:** `bilal`  
**License:** `Apache-2.0`  
**Transtype:** `pdf-ai-trust` (extends `pdf2`)  
**Requires:** DITA-OT `>= 4.0.0` (tested on `4.4.2`)

## Overview

`com.bilal.dita.pdf-ai-trust` extends DITA-OT `pdf2` (Apache FOP) to emit **PDF/A-3 Associated Files (`/AF`)** containers embedding four cryptographically bound layers:

1. **Human-Visible Layer**: PDF/A-3b rendered PDF with embedded TrueType fonts and XMP identification metadata.
2. **Canonical AI Layer (`canonical-ai.md`)**: Deterministically serialized via `xsl/dita2canonical-md.xsl` from `_MERGED.xml` *before* FO pagination—preserving YAML frontmatter, heading hierarchy, GFM pipe tables (including multi-row CALS headers), bound figure captions (`![caption](fig-id)`), inline footnote anchors (`[^n]`) + definitions, and typed fenced code blocks while stripping running headers, footers, page numbers, and soft hyphens.
3. **Integrity Record (`integrity-record.json` + `integrity-record.sig`)**: Cross-layer SHA-256 binding (`visible_text_sha256`, `canonical_layer_sha256`, `manifest_sha256`, `whole_document_binding_sha256`) signed using **Ed25519** (`key_id` = SHA-256 of SubjectPublicKeyInfo DER).
4. **Negotiation Manifest (`negotiation-manifest.json`)**: Explicit schema version (`1.0.0`), canonical MIME variant, required capabilities (`gfm_tables`, `bound_captions`, `semantic_footnotes`), and `REJECT_ON_MISMATCH` fallback policy.

## Installation

```bash
dita install plugins/com.bilal.dita.pdf-ai-trust
# or install from packaged zip:
dita install dist/com.bilal.dita.pdf-ai-trust.zip
```

## Usage

```bash
dita -i path/to/map.ditamap -f pdf-ai-trust -o out/
```

### Signing Key Priority

1. `-Dai.trust.private.key=/path/to/ed25519-private.pem` (or raw PEM / Base64 PKCS#8)
2. `AI_TRUST_PRIVATE_KEY` environment variable
3. Auto-generated local development Ed25519 keypair under `keys/` (gitignored)

The private key is **never** embedded inside the PDF.
