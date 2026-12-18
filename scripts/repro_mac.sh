#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLS_DIR="$ROOT_DIR/.tools"
DL_DIR="$TOOLS_DIR/_downloads"
VENV_DIR="$ROOT_DIR/.venv"
mkdir -p "$TOOLS_DIR" "$DL_DIR" "$ROOT_DIR/out"

echo "=== [1/7] Checking Java 17+, Maven, and Python 3.10+ ==="
if ! command -v java >/dev/null 2>&1; then
  echo "ERROR: Java 17+ is required. Install via Homebrew: brew install openjdk@17" >&2
  exit 1
fi
JAVA_VER="$(java -version 2>&1 | head -n 1)"
echo "[java] $JAVA_VER"
JAVA_MAJOR="$(java -version 2>&1 | sed -n 's/.*version "\([0-9]*\).*/\1/p' | head -n 1)"
if [ -n "$JAVA_MAJOR" ] && [ "$JAVA_MAJOR" -lt 17 ]; then
  echo "ERROR: Java 17+ required, found major version $JAVA_MAJOR. Try: brew install openjdk@17" >&2
  exit 1
fi

if ! command -v mvn >/dev/null 2>&1; then
  echo "ERROR: Apache Maven is required. Install via Homebrew: brew install maven" >&2
  exit 1
fi
echo "[maven] $(mvn -version | head -n 1)"

PYTHON_BIN=""
for cand in python3.11 python3.10 python3; do
  if command -v "$cand" >/dev/null 2>&1; then
    if "$cand" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" 2>/dev/null; then
      PYTHON_BIN="$cand"
      break
    fi
  fi
done
if [ -z "$PYTHON_BIN" ]; then
  echo "ERROR: Python 3.10+ is required. Install via Homebrew: brew install python@3.11" >&2
  exit 1
fi
echo "[python] $($PYTHON_BIN --version)"

echo "=== [2/7] Setting up .venv and Python dependencies ==="
if [ ! -x "$VENV_DIR/bin/python" ]; then
  "$PYTHON_BIN" -m venv "$VENV_DIR"
fi
"$VENV_DIR/bin/python" -m pip install --upgrade pip --quiet
"$VENV_DIR/bin/python" -m pip install -r "$ROOT_DIR/requirements.txt" --quiet
"$VENV_DIR/bin/python" -c "import pypdf, pdfplumber, pymupdf, pymupdf4llm, docling, rapidfuzz, tiktoken, cryptography, pytest, matplotlib, pandas, requests; print('[venv] All Python packages verified.')"

echo "=== [3/7] Installing DITA-OT 4.4.2 and veraPDF into .tools/ ==="
if [ ! -x "$TOOLS_DIR/dita-ot/bin/dita" ]; then
  curl -fL --retry 3 -o "$DL_DIR/dita-ot-4.4.2.zip" \
    "https://github.com/dita-ot/dita-ot/releases/download/4.4.2/dita-ot-4.4.2.zip"
  rm -rf "$DL_DIR/extract_dita"
  unzip -q "$DL_DIR/dita-ot-4.4.2.zip" -d "$DL_DIR/extract_dita"
  mv "$DL_DIR/extract_dita/dita-ot-4.4.2" "$TOOLS_DIR/dita-ot"
  chmod +x "$TOOLS_DIR/dita-ot/bin/dita"
fi
echo "[dita-ot] $("$TOOLS_DIR/dita-ot/bin/dita" --version 2>&1 | head -n 1)"

if [ ! -x "$TOOLS_DIR/verapdf/verapdf" ] && ! command -v verapdf >/dev/null 2>&1; then
  echo "[verapdf] Downloading veraPDF installer..."
  curl -fL --retry 3 -o "$DL_DIR/verapdf-installer.zip" \
    "https://software.verapdf.org/rel/verapdf-installer.zip"
  rm -rf "$DL_DIR/extract_verapdf"
  unzip -q "$DL_DIR/verapdf-installer.zip" -d "$DL_DIR/extract_verapdf"
  VERAPDF_JAR="$(find "$DL_DIR/extract_verapdf" -maxdepth 3 -name 'verapdf-izpack-installer-*.jar' | head -n 1)"
  if [ -n "$VERAPDF_JAR" ]; then
    cat > "$DL_DIR/verapdf-auto.xml" <<EOF
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<AutomatedInstallation langpack="eng">
  <com.izforge.izpack.panels.hello.HelloPanel id="HelloPanel_0"/>
  <com.izforge.izpack.panels.htmlinfo.HTMLInfoPanel id="InfoPanel_1"/>
  <com.izforge.izpack.panels.target.TargetPanel id="TargetPanel_2">
    <installpath>$TOOLS_DIR/verapdf</installpath>
  </com.izforge.izpack.panels.target.TargetPanel>
  <com.izforge.izpack.panels.packs.PacksPanel id="PacksPanel_3">
    <pack index="0" name="veraPDF GUI" selected="true"/>
    <pack index="1" name="veraPDF Batch" selected="true"/>
    <pack index="2" name="veraPDF Documentation" selected="false"/>
    <pack index="3" name="veraPDF Sample Plugins" selected="false"/>
  </com.izforge.izpack.panels.packs.PacksPanel>
  <com.izforge.izpack.panels.install.InstallPanel id="InstallPanel_4"/>
  <com.izforge.izpack.panels.finish.FinishPanel id="FinishPanel_5"/>
</AutomatedInstallation>
EOF
    java -jar "$VERAPDF_JAR" "$DL_DIR/verapdf-auto.xml"
    chmod +x "$TOOLS_DIR/verapdf/verapdf"
  else
    echo "WARNING: Could not locate veraPDF IzPack JAR automatically; install via 'brew install verapdf'." >&2
  fi
fi
rm -rf "$DL_DIR"

echo "=== [4/7] Building PDFBox 3.0.8 embedder & installing DITA-OT plugin ==="
mvn -f "$ROOT_DIR/embedder/pom.xml" -B clean package
mkdir -p "$ROOT_DIR/plugins/com.bilal.dita.pdf-ai-trust/lib"
cp "$ROOT_DIR/embedder/target/pdf-ai-trust-embedder.jar" \
   "$ROOT_DIR/plugins/com.bilal.dita.pdf-ai-trust/lib/pdf-ai-trust-embedder.jar"
"$VENV_DIR/bin/python" "$ROOT_DIR/scripts/package_plugin.py"
"$TOOLS_DIR/dita-ot/bin/dita" install "$ROOT_DIR/dist/com.bilal.dita.pdf-ai-trust.zip" --force

echo "=== [5/7] Compiling all 6 DITA corpora with -f pdf-ai-trust ==="
compile_corpus() {
  local name="$1"
  local map="$2"
  echo "[compile] $name -> out/$name"
  "$TOOLS_DIR/dita-ot/bin/dita" -i "$map" -f pdf-ai-trust -o "$ROOT_DIR/out/$name"
}

compile_corpus "01-simple-narrative"  "$ROOT_DIR/test-corpus/01-simple-narrative/policy.ditamap"
compile_corpus "02-complex-tables"    "$ROOT_DIR/test-corpus/02-complex-tables/manual.ditamap"
compile_corpus "03-figures-footnotes" "$ROOT_DIR/test-corpus/03-figures-footnotes/compliance.ditamap"
compile_corpus "04-enterprise-mixed"  "$ROOT_DIR/test-corpus/04-enterprise-mixed/spec.ditamap"
compile_corpus "05-ditaot-userguide"  "$ROOT_DIR/test-corpus-external/dita-ot-docs/ext-userguide-book.ditamap"
compile_corpus "06-ditaot-reference"  "$ROOT_DIR/test-corpus-external/dita-ot-docs/ext-reference-book.ditamap"

echo "=== [6/7] Running Verification Gateway & Challenge Security Suite ==="
"$VENV_DIR/bin/python" -m pytest "$ROOT_DIR/tests/" -v

echo "=== [7/7] Running strict veraPDF PDF/A-3b check & IEEE Benchmark Suite ==="
VERAPDF_CMD="${TOOLS_DIR}/verapdf/verapdf"
if [ ! -x "$VERAPDF_CMD" ]; then
  VERAPDF_CMD="$(command -v verapdf)"
fi
for pdf in \
  "$ROOT_DIR/out/01-simple-narrative/policy.pdf" \
  "$ROOT_DIR/out/02-complex-tables/manual.pdf" \
  "$ROOT_DIR/out/03-figures-footnotes/compliance.pdf" \
  "$ROOT_DIR/out/04-enterprise-mixed/spec.pdf" \
  "$ROOT_DIR/out/05-ditaot-userguide/ext-userguide-book.pdf" \
  "$ROOT_DIR/out/06-ditaot-reference/ext-reference-book.pdf"; do
  echo "[verapdf] Validating $(basename "$pdf") (--flavour 3b)..."
  "$VERAPDF_CMD" --flavour 3b "$pdf" >/dev/null
done
echo "[verapdf] 6/6 PDFs passed PDF/A-3b validation."

QA_FLAG="--skip-qa"
if curl -sf "http://localhost:11434/api/tags" >/dev/null 2>&1; then
  QA_FLAG=""
  echo "[ollama] Live Ollama endpoint detected on :11434; running full dual-model Q&A sweep."
else
  echo "[ollama] Ollama not detected on :11434; running benchmark with --skip-qa (start Ollama to include Q&A)."
fi

"$VENV_DIR/bin/python" -u "$ROOT_DIR/benchmarks/run_ieee_eval.py" --force-verapdf --force-embed --force-extract $QA_FLAG
echo "=== macOS reproduction complete! Artifacts written to paper-results/ and paper/figures/ ==="
