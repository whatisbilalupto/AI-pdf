#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="$ROOT_DIR/test-corpus/04-ibm-real-world"
OUT_PDF="$OUT_DIR/ibm_csl_users_guide_funuga10.pdf"
URL="https://www.ibm.com/docs/en/SS2KR5_1.1.0/pdf/funuga10.pdf"
EXPECTED_SHA="ae0ccf77ddf0dbb4dfde46316fe643eeeed1ff1a2190187e108c1aa5a6e2f0d2"

mkdir -p "$OUT_DIR"
curl -fL --retry 3 -o "$OUT_PDF" "$URL"
ACTUAL_SHA="$(sha256sum "$OUT_PDF" | awk '{print $1}')"
if [ "$ACTUAL_SHA" != "$EXPECTED_SHA" ]; then
  echo "WARNING: IBM PDF SHA-256 changed upstream: got $ACTUAL_SHA (expected $EXPECTED_SHA)" >&2
else
  echo "Verified IBM PDF SHA-256: $ACTUAL_SHA"
fi
