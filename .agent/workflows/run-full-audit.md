---
description: Build embedder, compile DITA test corpus, and run pytest security suite
---

# Full QA, Cryptography & DITA-OT Security Audit Workflow

## 1. Detect Python & Toolchain Paths
- **Windows (PowerShell)**:
  ```powershell
  $PY = if (Test-Path .venv\Scripts\python.exe) { ".\.venv\Scripts\python.exe" } else { "python" }
  $PYTEST = if (Test-Path .venv\Scripts\pytest.exe) { ".\.venv\Scripts\pytest.exe" } else { "pytest" }
  $DITA = if (Test-Path .tools\dita-ot\bin\dita.bat) { ".\.tools\dita-ot\bin\dita.bat" } else { "dita" }
  ```
- **macOS / Linux (Bash)**:
  ```bash
  PY=$([ -x .venv/bin/python ] && echo ".venv/bin/python" || echo "python3")
  PYTEST=$([ -x .venv/bin/pytest ] && echo ".venv/bin/pytest" || echo "pytest")
  DITA=$([ -x .tools/dita-ot/bin/dita ] && echo ".tools/dita-ot/bin/dita" || echo "dita")
  ```

## 2. Build PDFBox 3.0.8 Embedder & Package Plugin
```bash
mvn -f embedder/pom.xml -B clean package
mkdir -p plugins/io.github.whatisbilalupto.pdf-ai-trust/lib
cp embedder/target/pdf-ai-trust-embedder.jar plugins/io.github.whatisbilalupto.pdf-ai-trust/lib/pdf-ai-trust-embedder.jar
$PY scripts/package_plugin.py
```

## 3. Install Plugin into DITA-OT & Compile All `test-corpus/` Maps
```bash
$DITA install dist/io.github.whatisbilalupto.pdf-ai-trust-1.0.0.zip --force
# Compile every .ditamap under test-corpus/ into out/<corpus-name>/
$DITA -i test-corpus/01-simple-narrative/policy.ditamap -f pdf-ai-trust -o out/01-simple-narrative
$DITA -i test-corpus/02-complex-cals-tables-footnotes/complex_audit.ditamap -f pdf-ai-trust -o out/02-complex-cals-tables-footnotes
```

## 4. Verify Compiled PDFs with Gateway
```bash
$PY gateway/verify_gateway.py out/01-simple-narrative/policy.pdf --pubkey keys/ai-trust-public.pem
$PY gateway/verify_gateway.py out/02-complex-cals-tables-footnotes/complex_audit.pdf --pubkey keys/ai-trust-public.pem
```

## 5. Run Full Pytest Security & Audit Suite
```bash
$PYTEST tests/ -v
```
