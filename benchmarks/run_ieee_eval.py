#!/usr/bin/env python3
"""
IEEE-Grade Empirical Benchmark Suite for pdf-ai-trust (Major Revision).

Evaluates 6 DITA-OT corpora (4 Controlled Micro + 2 External Real-World Macro):
  1. Strict veraPDF PDF/A-3b validation (100% pass verification & JSON audit)
  2. Exact pre-embedding FOP PDF/A-3b baseline vs. /AF overhead & Embed latency
  3. Gateway verification latency: Legacy JVM PDFTextStripper vs. Pure-Python
     Whole-PDF Byte-Range Sealing (Cold & Warm)
  4. Token consumption (o200k_base & cl100k_base) of payload_for_llm against 6 baselines:
     pypdf, pdfplumber, PyMuPDF (fitz), pdfplumber(layout=True), pymupdf4llm, Docling
     reporting both Macro-Mean and Micro-Mean (corpus-weighted) reductions
  5. Cross-parser divergence (Jaccard + rapidfuzz C++ normalized Levenshtein)
  6. Non-circular Structural Fidelity (table single-line ordered cell tuples +
     inline-anchored footnote definitions) against DITA ground truth
  7. Expanded N=52 visible-content Q&A benchmark across 2 reproducible public Ollama
     models (qwen2.5:7b-instruct-q4_K_M, llama3.1:8b-instruct-q4_K_M) and 3 ingestion
     conditions (PyMuPDF, pymupdf4llm, Canonical AI), with BM25 retrieval on external
     macro corpora and two-sided exact McNemar significance testing
  8. Publication artifacts (CSV, JSON aggregates, LaTeX tables, 300-DPI PNGs)
"""

from __future__ import annotations

import argparse
import csv
import gc
import hashlib
import json
import math
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib.pyplot as plt
import numpy as np
import pdfplumber
import pymupdf
import pymupdf4llm
import pypdf
import requests
import tiktoken
from rapidfuzz.distance import Levenshtein as rf_lev

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from gateway.verify_gateway import VerificationGateway, TrustDecision  # noqa: E402

PAPER_RESULTS = ROOT / "paper-results"
PAPER_FIGURES = ROOT / "paper" / "figures"
CACHE_DIR = PAPER_RESULTS / "extractors_cache"
KEYS_DIR = ROOT / "keys"
JAR_PATH = ROOT / "plugins" / "com.bilal.dita.pdf-ai-trust" / "lib" / "pdf-ai-trust-embedder.jar"
FOP_XCONF = ROOT / "plugins" / "com.bilal.dita.pdf-ai-trust" / "cfg" / "fop.xconf"
def _resolve_tool(local_path: Path, cmd_name: str) -> Path:
    if local_path.exists():
        return local_path
    found = shutil.which(cmd_name)
    return Path(found) if found else local_path


JAVA_BIN = _resolve_tool(ROOT / ".tools" / "jdk" / "bin" / ("java.exe" if os.name == "nt" else "java"), "java")
DITA_BIN = _resolve_tool(ROOT / ".tools" / "dita-ot" / "bin" / ("dita.bat" if os.name == "nt" else "dita"), "dita")
VERAPDF_BIN = _resolve_tool(ROOT / ".tools" / "verapdf" / ("verapdf.bat" if os.name == "nt" else "verapdf"), "verapdf")
JDK_HOME = ROOT / ".tools" / "jdk"
BASELINE_PDF_DIR = ROOT / "temp" / "baseline_pdf2"

CORPUS_SPECS: List[Tuple[str, str, str, str, Path, Path]] = [
    (
        "01-simple-narrative",
        "Enterprise Policy",
        "Policy",
        "Controlled",
        ROOT / "test-corpus" / "01-simple-narrative" / "policy.ditamap",
        ROOT / "out" / "01-simple-narrative" / "policy.pdf",
    ),
    (
        "02-complex-tables",
        "Refinery Manual",
        "Refinery",
        "Controlled",
        ROOT / "test-corpus" / "02-complex-tables" / "manual.ditamap",
        ROOT / "out" / "02-complex-tables" / "manual.pdf",
    ),
    (
        "03-figures-footnotes",
        "Compliance MSA",
        "Compliance",
        "Controlled",
        ROOT / "test-corpus" / "03-figures-footnotes" / "compliance.ditamap",
        ROOT / "out" / "03-figures-footnotes" / "compliance.pdf",
    ),
    (
        "04-enterprise-mixed",
        "Enterprise Spec",
        "Spec",
        "Controlled",
        ROOT / "test-corpus" / "04-enterprise-mixed" / "spec.ditamap",
        ROOT / "out" / "04-enterprise-mixed" / "spec.pdf",
    ),
    (
        "05-ditaot-userguide",
        "DITA-OT User Guide",
        "User Guide",
        "External",
        ROOT / "test-corpus-external" / "dita-ot-docs" / "ext-userguide-book.ditamap",
        ROOT / "out" / "05-ditaot-userguide" / "ext-userguide-book.pdf",
    ),
    (
        "06-ditaot-reference",
        "DITA-OT Reference",
        "Reference",
        "External",
        ROOT / "test-corpus-external" / "dita-ot-docs" / "ext-reference-book.ditamap",
        ROOT / "out" / "06-ditaot-reference" / "ext-reference-book.pdf",
    ),
]

QA_MODELS = [
    "qwen2.5:7b-instruct-q4_K_M",
    "llama3.1:8b-instruct-q4_K_M",
]
QA_CONDITIONS = ["pymupdf", "pymupdf4llm", "docling", "canonical"]
LATENCY_TRIALS = 30
BOOTSTRAP_RESAMPLES = 10000

QA_PROMPT_TEMPLATE = (
    "You are a precision technical engineering and compliance auditor.\n"
    "Answer the question strictly and concisely using ONLY the provided document excerpt.\n"
    "State exact numbers, units, percentages, identifiers, or command/parameter names verbatim.\n\n"
    "DOCUMENT EXCERPT:\n{context}\n\n"
    "QUESTION: {question}\n"
    "CONCISE ANSWER:"
)


def capture_env_metadata() -> Dict[str, Any]:
    """Capture host CPU, RAM, OS, Python, JVM, and Ollama model digest metadata."""
    cpu_model = platform.processor() or "Unknown CPU"
    phys_cores = os.cpu_count()
    logical_cores = os.cpu_count()
    ram_gb = None
    if os.name == "nt":
        try:
            ps_cmd = (
                "$cpu = Get-CimInstance Win32_Processor | Select-Object -First 1 Name,NumberOfCores,NumberOfLogicalProcessors; "
                "$cs = Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory; "
                "[PSCustomObject]@{name=$cpu.Name;cores=$cpu.NumberOfCores;logical=$cpu.NumberOfLogicalProcessors;ram=$cs.TotalPhysicalMemory} | ConvertTo-Json -Compress"
            )
            p = subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], capture_output=True, text=True, check=False)
            if p.returncode == 0 and p.stdout.strip():
                info = json.loads(p.stdout.strip())
                cpu_model = str(info.get("name") or cpu_model).strip()
                phys_cores = int(info.get("cores") or phys_cores or 0)
                logical_cores = int(info.get("logical") or logical_cores or 0)
                if info.get("ram"):
                    ram_gb = round(int(info["ram"]) / (1024 ** 3), 2)
        except Exception:
            pass
    elif sys.platform == "darwin":
        try:
            def _sysctl(key: str) -> str:
                return subprocess.check_output(["sysctl", "-n", key], text=True, stderr=subprocess.DEVNULL).strip()
            cpu_model = _sysctl("machdep.cpu.brand_string") or cpu_model
            phys_cores = int(_sysctl("hw.physicalcpu") or phys_cores or 0)
            logical_cores = int(_sysctl("hw.logicalcpu") or logical_cores or 0)
            mem_bytes = _sysctl("hw.memsize")
            if mem_bytes:
                ram_gb = round(int(mem_bytes) / (1024 ** 3), 2)
        except Exception:
            pass
    elif sys.platform.startswith("linux"):
        try:
            cpuinfo = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="ignore")
            for line in cpuinfo.splitlines():
                if line.lower().startswith("model name"):
                    cpu_model = line.split(":", 1)[1].strip()
                    break
            meminfo = Path("/proc/meminfo").read_text(encoding="utf-8", errors="ignore")
            for line in meminfo.splitlines():
                if line.startswith("MemTotal:"):
                    kb = int(re.findall(r"\d+", line)[0])
                    ram_gb = round(kb / (1024 ** 2), 2)
                    break
        except Exception:
            pass

    jvm_ver = "unknown"
    try:
        jp = subprocess.run([str(JAVA_BIN), "-version"], capture_output=True, text=True, env=_tool_env(), check=False)
        txt = (jp.stderr or jp.stdout or "").strip().splitlines()
        if txt:
            jvm_ver = " | ".join(txt[:2])
    except Exception:
        pass

    ollama_models: Dict[str, str] = {}
    try:
        tags = requests.get("http://localhost:11434/api/tags", timeout=3).json().get("models", [])
        for m in tags:
            if m.get("name") in QA_MODELS:
                ollama_models[m["name"]] = m.get("digest", "")
    except Exception:
        pass

    meta = {
        "os": platform.platform(),
        "cpu_model": cpu_model,
        "physical_cores": phys_cores,
        "logical_cores": logical_cores,
        "ram_gb": ram_gb,
        "python_version": platform.python_version(),
        "jvm_version": jvm_ver,
        "ollama_model_digests": ollama_models,
        "latency_trials": LATENCY_TRIALS,
        "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
    }
    PAPER_RESULTS.mkdir(parents=True, exist_ok=True)
    (PAPER_RESULTS / "env_metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


def _tool_env() -> Dict[str, str]:
    env = os.environ.copy()
    if JDK_HOME.exists():
        env["JAVA_HOME"] = str(JDK_HOME)
        jdk_bin = str(JDK_HOME / "bin")
        if jdk_bin not in env.get("PATH", ""):
            env["PATH"] = jdk_bin + os.pathsep + env.get("PATH", "")
    return env


# ---------------------------------------------------------------------------
# 1. veraPDF PDF/A-3b Validation Audit
# ---------------------------------------------------------------------------

def run_verapdf_audit(force: bool = False) -> Dict[str, Any]:
    out_path = PAPER_RESULTS / "verapdf_report.json"
    if out_path.exists() and not force:
        try:
            existing = json.loads(out_path.read_text(encoding="utf-8"))
            if all(c in existing.get("corpora", {}) for c, *_ in CORPUS_SPECS):
                newest_pdf = max(p.stat().st_mtime for *_, p in CORPUS_SPECS)
                if out_path.stat().st_mtime >= newest_pdf and existing.get("all_compliant"):
                    print("[verapdf] Using fresh cached verapdf_report.json (6/6 compliant).")
                    return existing
        except Exception:
            pass
    elif sys.platform == "darwin":
        try:
            def _sysctl(key: str) -> str:
                return subprocess.check_output(["sysctl", "-n", key], text=True, stderr=subprocess.DEVNULL).strip()
            cpu_model = _sysctl("machdep.cpu.brand_string") or cpu_model
            phys_cores = int(_sysctl("hw.physicalcpu") or phys_cores or 0)
            logical_cores = int(_sysctl("hw.logicalcpu") or logical_cores or 0)
            mem_bytes = _sysctl("hw.memsize")
            if mem_bytes:
                ram_gb = round(int(mem_bytes) / (1024 ** 3), 2)
        except Exception:
            pass
    elif sys.platform.startswith("linux"):
        try:
            cpuinfo = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="ignore")
            for line in cpuinfo.splitlines():
                if line.lower().startswith("model name"):
                    cpu_model = line.split(":", 1)[1].strip()
                    break
            meminfo = Path("/proc/meminfo").read_text(encoding="utf-8", errors="ignore")
            for line in meminfo.splitlines():
                if line.startswith("MemTotal:"):
                    kb = int(re.findall(r"\d+", line)[0])
                    ram_gb = round(kb / (1024 ** 2), 2)
                    break
        except Exception:
            pass

    if not VERAPDF_BIN.exists():
        raise FileNotFoundError(f"veraPDF CLI not found at {VERAPDF_BIN}")

    results: Dict[str, Any] = {}
    env = _tool_env()
    for name, label, short_lbl, tier, _, pdf_path in CORPUS_SPECS:
        t0 = time.perf_counter()
        proc = subprocess.run(
            [str(VERAPDF_BIN), "--flavour", "3b", "--format", "json", str(pdf_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            check=False,
        )
        dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        if not proc.stdout.strip():
            raise RuntimeError(f"veraPDF produced empty stdout for {pdf_path}: {proc.stderr}")
        parsed = json.loads(proc.stdout)
        job = parsed["report"]["jobs"][0]
        vr = job["validationResult"][0]
        details = vr.get("details", {})
        entry = {
            "corpus": name,
            "label": label,
            "tier": tier,
            "pdf": str(pdf_path.relative_to(ROOT)).replace("\\", "/"),
            "flavour": "3b",
            "profile_name": vr.get("profileName"),
            "compliant": bool(vr.get("compliant")),
            "passed_rules": int(details.get("passedRules", 0)),
            "failed_rules": int(details.get("failedRules", 0)),
            "passed_checks": int(details.get("passedChecks", 0)),
            "failed_checks": int(details.get("failedChecks", 0)),
            "validation_time_ms": dt_ms,
        }
        results[name] = entry
        status = "PASS" if entry["compliant"] else "FAIL"
        print(
            f"[verapdf] {name}: {status} (passedChecks={entry['passed_checks']}, "
            f"failedChecks={entry['failed_checks']}, {dt_ms}ms)"
        )

    payload = {
        "verapdf_flavour": "PDF/A-3B",
        "all_compliant": all(v["compliant"] for v in results.values()),
        "total_corpora": len(results),
        "compliant_count": sum(1 for v in results.values() if v["compliant"]),
        "corpora": results,
    }
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    if not payload["all_compliant"]:
        raise RuntimeError("One or more PDFs failed veraPDF PDF/A-3b validation! See paper-results/verapdf_report.json")
    return payload


# ---------------------------------------------------------------------------
# 2. Extractors & Caching
# ---------------------------------------------------------------------------

def _extract_pypdf(pdf_path: Path) -> str:
    reader = pypdf.PdfReader(str(pdf_path))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def _extract_pdfplumber(pdf_path: Path, layout: bool = False) -> str:
    chunks: List[str] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            chunks.append(page.extract_text(layout=layout) or "")
    return "\n".join(chunks)


def _extract_pymupdf(pdf_path: Path) -> str:
    with pymupdf.open(str(pdf_path)) as doc:
        return "\n".join(page.get_text("text") for page in doc)


def _extract_pymupdf4llm(pdf_path: Path) -> str:
    return pymupdf4llm.to_markdown(str(pdf_path))


def _extract_docling(pdf_path: Path) -> str:
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.datamodel.pipeline_options import PdfPipelineOptions, AcceleratorOptions, AcceleratorDevice
    from docling.datamodel.base_models import InputFormat

    opts = PdfPipelineOptions(
        do_ocr=False,
        do_table_structure=True,
        accelerator_options=AcceleratorOptions(num_threads=8, device=AcceleratorDevice.CPU),
    )
    conv = DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)})
    res = conv.convert(str(pdf_path))
    return res.document.export_to_markdown()


def get_cached_or_extract(
    corpus: str,
    pdf_path: Path,
    key: str,
    extractor_fn,
    ext: str = "txt",
    force: bool = False,
) -> str:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{corpus}.{key}.{ext}"
    if cache_file.exists() and cache_file.stat().st_size > 0 and not force:
        if cache_file.stat().st_mtime >= pdf_path.stat().st_mtime - 5.0:
            return cache_file.read_text(encoding="utf-8")
    t0 = time.perf_counter()
    print(f"[extract] Extracting {corpus} with {key}...", flush=True)
    txt = extractor_fn(pdf_path)
    dt = time.perf_counter() - t0
    cache_file.write_text(txt, encoding="utf-8")
    print(f"[extract] {corpus} ({key}): done in {dt:.2f}s ({len(txt)} chars)", flush=True)
    return txt


# ---------------------------------------------------------------------------
# 3. Byte Overhead, Build Embed & Verification Latency
# ---------------------------------------------------------------------------

def _ensure_baseline_pdf2(corpus: str, ditamap: Path, out_pdf: Path) -> Path:
    target_dir = BASELINE_PDF_DIR / corpus
    base_pdf = target_dir / out_pdf.name
    if base_pdf.exists() and base_pdf.stat().st_size > 0:
        return base_pdf
    target_dir.mkdir(parents=True, exist_ok=True)
    temp_work = ROOT / "temp" / f"dita-base-{corpus}"
    if temp_work.exists():
        shutil.rmtree(temp_work, ignore_errors=True)
    print(f"[baseline-pdf2] Compiling unembedded FOP PDF/A-3b baseline for {corpus}...", flush=True)
    cmd = [
        str(DITA_BIN),
        "-i", str(ditamap),
        "-f", "pdf2",
        f"-Dargs.fo.userconfig={FOP_XCONF}",
        "-o", str(target_dir),
        "-t", str(temp_work),
    ]
    proc = subprocess.run(cmd, env=_tool_env(), capture_output=True, text=True)
    shutil.rmtree(temp_work, ignore_errors=True)
    if proc.returncode != 0 or not base_pdf.exists():
        raise RuntimeError(f"Failed compiling pdf2 baseline for {corpus}: {proc.stderr}\n{proc.stdout[-800:]}")
    return base_pdf


def _measure_af_stream_bytes(pdf_path: Path) -> Dict[str, int]:
    """Measure raw and compressed bytes of embedded /AF files inside PDFBox output."""
    raw_total = 0
    comp_total = 0
    with pymupdf.open(str(pdf_path)) as doc:
        names = doc.embfile_names()
        for nm in names:
            info = doc.embfile_info(nm)
            raw_total += int(info.get("size", 0))
        # Inspect /EF /F streams via safe xref walk (skipping free/orphaned xref slots)
        for xref in range(1, doc.xref_length()):
            try:
                obj_str = doc.xref_object(xref, compressed=False)
                if "/Type /EmbeddedFile" in obj_str or "/Type/EmbeddedFile" in obj_str:
                    raw_s = doc.xref_stream_raw(xref)
                    if raw_s is not None:
                        comp_total += len(raw_s)
            except Exception:
                continue
    return {"af_raw_bytes": raw_total, "af_stream_bytes": comp_total}


def _measure_pdfbox_control_bytes(base_pdf: Path) -> int:
    """Save unembedded FOP PDF through PDFBox 3.0.8 without adding /AF to isolate true /AF byte overhead."""
    java_src = (
        "import org.apache.pdfbox.Loader;\n"
        "import org.apache.pdfbox.pdmodel.PDDocument;\n"
        "import java.io.File;\n"
        "public class PdfboxResave {\n"
        "    public static void main(String[] args) throws Exception {\n"
        "        try (PDDocument doc = Loader.loadPDF(new File(args[0]))) {\n"
        "            doc.save(new File(args[1]));\n"
        "        }\n"
        "    }\n"
        "}\n"
    )
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        helper = td_p / "PdfboxResave.java"
        ctrl_pdf = td_p / "ctrl.pdf"
        helper.write_text(java_src, encoding="utf-8")
        proc = subprocess.run(
            [str(JAVA_BIN), "-cp", str(JAR_PATH), str(helper), str(base_pdf), str(ctrl_pdf)],
            capture_output=True,
            text=True,
            env=_tool_env(),
        )
        if proc.returncode != 0 or not ctrl_pdf.exists():
            raise RuntimeError(f"PDFBox control save failed for {base_pdf}: {proc.stderr}")
        return ctrl_pdf.stat().st_size


def measure_embed_and_verify(
    corpus: str,
    ditamap: Path,
    pdf_path: Path,
    canonical_full: str,
    embed_cache: Dict[str, Any],
    force_embed: bool = False,
) -> Dict[str, Any]:
    af_sizes = _measure_af_stream_bytes(pdf_path)
    pdf_total_bytes = pdf_path.stat().st_size

    cached = embed_cache.get(corpus)
    if (
        cached
        and not force_embed
        and cached.get("pdf_total_bytes") == pdf_total_bytes
        and cached.get("base_pdf_bytes", 0) > 0
        and cached.get("pdfbox_control_bytes", 0) > 0
    ):
        base_pdf_bytes = int(cached["base_pdf_bytes"])
        pdfbox_ctrl_bytes = int(cached["pdfbox_control_bytes"])
        build_embed_ms = float(cached["build_embed_latency_ms"])
        legacy_jvm_ms = float(cached["legacy_jvm_verify_ms"])
    else:
        base_pdf = _ensure_baseline_pdf2(corpus, ditamap, pdf_path)
        base_pdf_bytes = base_pdf.stat().st_size
        pdfbox_ctrl_bytes = _measure_pdfbox_control_bytes(base_pdf)
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            can_file = td_p / "canonical-ai.md"
            out_tmp = td_p / "embedded.pdf"
            can_file.write_text(canonical_full, encoding="utf-8")
            # Build Embed + Sign timing (Java PDFBox 3.0.8)
            t0 = time.perf_counter()
            proc = subprocess.run(
                [
                    str(JAVA_BIN),
                    "-jar", str(JAR_PATH),
                    "--input-pdf", str(base_pdf),
                    "--output-pdf", str(out_tmp),
                    "--canonical-md", str(can_file),
                    "--keys-dir", str(KEYS_DIR),
                ],
                capture_output=True,
                text=True,
                env=_tool_env(),
            )
            build_embed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            if proc.returncode != 0:
                raise RuntimeError(f"Embedder timing failed for {corpus}: {proc.stderr}")

        # Legacy JVM verification timing (PDFBox PDFTextStripper subprocess + Python sig/AF parse)
        t_leg0 = time.perf_counter()
        proc_v = subprocess.run(
            [str(JAVA_BIN), "-jar", str(JAR_PATH), "--visible-hash", str(pdf_path)],
            capture_output=True,
            text=True,
            env=_tool_env(),
        )
        if proc_v.returncode != 0:
            raise RuntimeError(f"Legacy visible-hash failed for {corpus}: {proc_v.stderr}")
        gw_tmp = VerificationGateway(keys_dir=KEYS_DIR)
        _ = gw_tmp.verify(pdf_path)
        legacy_jvm_ms = round((time.perf_counter() - t_leg0) * 1000.0, 2)

        embed_cache[corpus] = {
            "pdf_total_bytes": pdf_total_bytes,
            "base_pdf_bytes": base_pdf_bytes,
            "pdfbox_control_bytes": pdfbox_ctrl_bytes,
            "build_embed_latency_ms": build_embed_ms,
            "legacy_jvm_verify_ms": legacy_jvm_ms,
        }

    byte_overhead = pdf_total_bytes - pdfbox_ctrl_bytes
    pct_overhead = round((byte_overhead / pdfbox_ctrl_bytes) * 100.0, 2) if pdfbox_ctrl_bytes else 0.0
    fop_net_delta = pdf_total_bytes - base_pdf_bytes
    fop_net_delta_pct = round((fop_net_delta / base_pdf_bytes) * 100.0, 2) if base_pdf_bytes else 0.0

    # Pure-Python whole-PDF byte-range verification over N=30 repeated trials:
    # (a) Cold-instantiation trials (fresh VerificationGateway + trust-store load)
    # (b) Warm in-process trials (reused VerificationGateway instance after warmup)
    gw_warm = VerificationGateway(keys_dir=KEYS_DIR)
    warm_chk = gw_warm.verify(pdf_path)
    if warm_chk.status != TrustDecision.TRUSTED:
        raise RuntimeError(f"Gateway failed on {pdf_path}: {warm_chk.status} — {warm_chk.reason}")

    cold_trials: List[float] = []
    for _ in range(LATENCY_TRIALS):
        gc.collect()
        t_c0 = time.perf_counter()
        gw_c = VerificationGateway(keys_dir=KEYS_DIR)
        res_c = gw_c.verify(pdf_path)
        cold_trials.append((time.perf_counter() - t_c0) * 1000.0)
        if res_c.status != TrustDecision.TRUSTED:
            raise RuntimeError(f"Cold verify failed on {pdf_path}")

    warm_trials: List[float] = []
    for _ in range(LATENCY_TRIALS):
        t_w0 = time.perf_counter()
        res_w = gw_warm.verify(pdf_path)
        warm_trials.append((time.perf_counter() - t_w0) * 1000.0)
        if res_w.status != TrustDecision.TRUSTED:
            raise RuntimeError(f"Warm verify failed on {pdf_path}")

    cold_med = round(float(np.median(cold_trials)), 2)
    cold_iqr = round(float(np.percentile(cold_trials, 75) - np.percentile(cold_trials, 25)), 2)
    warm_med = round(float(np.median(warm_trials)), 2)
    warm_iqr = round(float(np.percentile(warm_trials, 75) - np.percentile(warm_trials, 25)), 2)

    return {
        "base_pdf_bytes": base_pdf_bytes,
        "pdfbox_control_bytes": pdfbox_ctrl_bytes,
        "pdf_total_bytes": pdf_total_bytes,
        "af_raw_bytes": af_sizes["af_raw_bytes"],
        "af_stream_bytes": af_sizes["af_stream_bytes"],
        "pdf_byte_delta_bytes": byte_overhead,
        "pdf_byte_overhead_pct": pct_overhead,
        "fop_net_delta_pct": fop_net_delta_pct,
        "build_embed_latency_ms": build_embed_ms,
        "legacy_jvm_verify_ms": legacy_jvm_ms,
        "verify_cold_ms": cold_med,
        "verify_cold_iqr_ms": cold_iqr,
        "verify_warm_ms": warm_med,
        "verify_warm_iqr_ms": warm_iqr,
        "_cold_trials_ms": [round(x, 3) for x in cold_trials],
        "_warm_trials_ms": [round(x, 3) for x in warm_trials],
    }


# ---------------------------------------------------------------------------
# 4. Tokenization & Cross-Parser Divergence
# ---------------------------------------------------------------------------

def _word_tokens(text: str) -> List[str]:
    norm = unicodedata.normalize("NFKC", text).replace("\u00ad", "").lower()
    return re.findall(r"\S+", norm)


def compute_divergence_metrics(texts: Dict[str, str]) -> Dict[str, float]:
    tok_pypdf = _word_tokens(texts["pypdf"])
    tok_plumb = _word_tokens(texts["pdfplumber"])
    tok_fitz = _word_tokens(texts["pymupdf"])

    def _jaccard(a: Sequence[str], b: Sequence[str]) -> float:
        sa, sb = set(a), set(b)
        if not sa and not sb:
            return 1.0
        return len(sa & sb) / len(sa | sb)

    def _lev(a: Sequence[str], b: Sequence[str]) -> float:
        if not a and not b:
            return 1.0
        return float(rf_lev.normalized_similarity(a, b))

    j_pp = _jaccard(tok_pypdf, tok_plumb)
    j_pf = _jaccard(tok_pypdf, tok_fitz)
    j_lf = _jaccard(tok_plumb, tok_fitz)

    l_pp = _lev(tok_pypdf, tok_plumb)
    l_pf = _lev(tok_pypdf, tok_fitz)
    l_lf = _lev(tok_plumb, tok_fitz)

    return {
        "jacc_pypdf_pdfplumber": round(j_pp, 4),
        "jacc_pypdf_pymupdf": round(j_pf, 4),
        "jacc_pdfplumber_pymupdf": round(j_lf, 4),
        "mean_baseline_jaccard": round((j_pp + j_pf + j_lf) / 3.0, 4),
        "min_baseline_jaccard": round(min(j_pp, j_pf, j_lf), 4),
        "lev_pypdf_pdfplumber": round(l_pp, 4),
        "lev_pypdf_pymupdf": round(l_pf, 4),
        "lev_pdfplumber_pymupdf": round(l_lf, 4),
        "mean_baseline_levenshtein": round((l_pp + l_pf + l_lf) / 3.0, 4),
        "min_baseline_levenshtein": round(min(l_pp, l_pf, l_lf), 4),
    }


# ---------------------------------------------------------------------------
# 5. Non-Circular Structural Fidelity Rubric
# ---------------------------------------------------------------------------

def _norm_struct(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("&amp;", "&").replace("–", "-").replace("—", "-")
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("`", "").replace("**", "")
    return re.sub(r"\s+", " ", s).strip()


def _norm_keep_nl(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("&amp;", "&").replace("–", "-").replace("—", "-")
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("`", "").replace("**", "")
    return "\n".join(re.sub(r"[ \t]+", " ", ln).strip() for ln in s.splitlines())


def score_structural_fidelity(text: str, gt_entry: Dict[str, Any]) -> Dict[str, Any]:
    """
    Non-circular structural fidelity rubric against DITA XML ground truth:
      1) Table Row Tuple Preservation (F_tbl):
         For each ground-truth row (c1, c2, ..., cm) with >= 2 non-empty cells,
         at least one single physical/logical line contains v1..vm in left-to-right order.
      2) Footnote Binding Preservation (F_fn):
         For each ground-truth footnote (idx, anchor_hint, fn_snippet), BOTH:
           (a) an inline citation marker [^idx] or isolated idx immediately follows
               anchor_hint on the same sentence/paragraph before Table/Figure/Section headers, AND
           (b) a dedicated definition line starting with [^idx]: or idx[.:]? <space>
               contains fn_snippet.
      3) Combined Structural Fidelity F_struct = (hits_tbl + hits_fn) / (n_tbl + n_fn) * 100.
    """
    lines = [_norm_struct(ln) for ln in text.splitlines() if ln.strip()]
    txt_nl = _norm_keep_nl(text)

    tbl_rows = gt_entry.get("table_rows", [])
    tbl_total = len(tbl_rows)
    tbl_hits = 0
    for row in tbl_rows:
        cells = [_norm_struct(c) for c in row if _norm_struct(c)]
        if len(cells) < 2:
            continue
        for ln in lines:
            pos = 0
            ok = True
            for c in cells:
                idx = ln.find(c, pos)
                if idx < 0:
                    ok = False
                    break
                pos = idx + len(c)
            if ok:
                tbl_hits += 1
                break

    fns = gt_entry.get("footnotes", [])
    fn_total = len(fns)
    fn_hits = 0
    for fn in fns:
        f_idx = str(fn["index"])
        anchor = _norm_struct(fn["anchor_hint"])
        snip = _norm_struct(fn["fn_snippet"])

        anchor_ok = False
        for m in re.finditer(re.escape(anchor), txt_nl):
            win = txt_nl[m.end() : m.end() + 22]
            same_line_win = win.split("\n", 1)[0]
            # Accept explicit Markdown [^n], HTML <sup>n</sup>, or separated isolated digit
            if re.match(rf"^[.,:;)'\"%\s]*(?:\[\^{re.escape(f_idx)}\]|<sup>{re.escape(f_idx)}</sup>)", same_line_win):
                anchor_ok = True
                break
            if re.match(
                rf"^(?:[.,:;)'\"%]|\s+)\s*{re.escape(f_idx)}(?![0-9.])",
                same_line_win,
            ):
                prefix_ctx = txt_nl[max(0, m.end() - 12) : m.end() + len(same_line_win)]
                if not re.search(rf"\b(?:table|figure|section|chapter)\s+{re.escape(f_idx)}\b", prefix_ctx):
                    anchor_ok = True
                    break

        def_ok = any(
            snip in ln and bool(re.match(rf"^(?:>|-|\*)?\s*(?:\[\^{re.escape(f_idx)}\]:?|{re.escape(f_idx)}[.:]?\s+)", ln))
            for ln in lines
        )
        if anchor_ok and def_ok:
            fn_hits += 1

    denom = tbl_total + fn_total
    combined = round(((tbl_hits + fn_hits) / denom) * 100.0, 1) if denom > 0 else None
    tbl_pct = round((tbl_hits / tbl_total) * 100.0, 1) if tbl_total > 0 else None
    fn_pct = round((fn_hits / fn_total) * 100.0, 1) if fn_total > 0 else None
    return {
        "tbl_hits": tbl_hits,
        "tbl_total": tbl_total,
        "tbl_pct": tbl_pct,
        "fn_hits": fn_hits,
        "fn_total": fn_total,
        "fn_pct": fn_pct,
        "combined_pct": combined,
    }


# ---------------------------------------------------------------------------
# 6. Deterministic BM25 Chunk Retrieval & N=52 Multi-Model Q&A Evaluation
# ---------------------------------------------------------------------------

def _chunk_document(text: str, target_words: int = 320, overlap_words: int = 45) -> List[str]:
    lines = text.splitlines()
    chunks: List[str] = []
    cur_lines: List[str] = []
    cur_words = 0
    for ln in lines:
        w = len(ln.split())
        if cur_words + w > target_words and cur_lines:
            chunks.append("\n".join(cur_lines))
            # Retain trailing overlap lines up to overlap_words
            ov_lines: List[str] = []
            ov_w = 0
            for prev_ln in reversed(cur_lines):
                pw = len(prev_ln.split())
                if ov_w + pw > overlap_words and ov_lines:
                    break
                ov_lines.insert(0, prev_ln)
                ov_w += pw
            cur_lines = ov_lines
            cur_words = ov_w
        cur_lines.append(ln)
        cur_words += w
    if cur_lines:
        chunks.append("\n".join(cur_lines))
    return chunks or [text]


def _bm25_tok(text: str) -> List[str]:
    norm = unicodedata.normalize("NFKC", text).lower()
    return re.findall(r"[a-z0-9_.\-/]+", norm)


def _select_bm25_context(text: str, query: str, top_k: int = 3) -> str:
    chunks = _chunk_document(text)
    if len(chunks) <= top_k:
        return text
    tokenized = [_bm25_tok(c) for c in chunks]
    N = len(tokenized)
    avgdl = sum(len(d) for d in tokenized) / max(1, N)
    df: Counter[str] = Counter()
    for d in tokenized:
        for t in set(d):
            df[t] += 1

    q_toks = _bm25_tok(query)
    k1, b = 1.5, 0.75
    scored: List[Tuple[float, int]] = []
    for idx, doc_toks in enumerate(tokenized):
        tf = Counter(doc_toks)
        dl = len(doc_toks)
        score = 0.0
        for qt in q_toks:
            if qt not in tf:
                continue
            n_q = df[qt]
            idf = math.log((N - n_q + 0.5) / (n_q + 0.5) + 1.0)
            freq = tf[qt]
            score += idf * (freq * (k1 + 1.0)) / (freq + k1 * (1.0 - b + b * dl / avgdl))
        scored.append((score, idx))

    scored.sort(key=lambda x: (-x[0], x[1]))
    chosen_idxs = sorted(idx for _, idx in scored[:top_k])
    return "\n\n---\n\n".join(chunks[i] for i in chosen_idxs)


def _query_ollama(model: str, context: str, question: str) -> str:
    prompt = QA_PROMPT_TEMPLATE.format(context=context, question=question)
    resp = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.0, "seed": 42, "num_ctx": 6144, "num_predict": 120},
        },
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json().get("response", "").strip()


def _text_sha16(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def paired_clustered_bootstrap(
    can_matrix: np.ndarray,
    base_matrix: np.ndarray,
    n_resamples: int = BOOTSTRAP_RESAMPLES,
    seed: int = 42,
) -> Dict[str, Any]:
    """Paired item-clustered bootstrap over question IDs (rows=questions, cols=models).

    Resamples question clusters with replacement (preserving intra-item correlation across
    evaluated LLMs) and computes observed percentage-point difference, 95% percentile CI,
    and two-sided paired bootstrap p-value.
    """
    n_q, n_models = can_matrix.shape
    obs_diff_pp = float((can_matrix.mean() - base_matrix.mean()) * 100.0)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n_q, size=(n_resamples, n_q))
    boot_can = can_matrix[idx].mean(axis=(1, 2))
    boot_base = base_matrix[idx].mean(axis=(1, 2))
    diffs_pp = (boot_can - boot_base) * 100.0
    ci_low = float(np.percentile(diffs_pp, 2.5))
    ci_high = float(np.percentile(diffs_pp, 97.5))
    # Two-sided paired bootstrap null p-value
    p_le = float(np.mean(diffs_pp <= 0.0))
    p_ge = float(np.mean(diffs_pp >= 0.0))
    p_two = min(1.0, 2.0 * min(p_le, p_ge))
    return {
        "n_clusters": int(n_q),
        "n_models": int(n_models),
        "n_obs": int(n_q * n_models),
        "n_resamples": int(n_resamples),
        "canonical_pct": round(float(can_matrix.mean() * 100.0), 2),
        "baseline_pct": round(float(base_matrix.mean() * 100.0), 2),
        "diff_pp": round(obs_diff_pp, 2),
        "ci95_low_pp": round(ci_low, 2),
        "ci95_high_pp": round(ci_high, 2),
        "p_value": round(p_two, 4),
    }


def _answer_matches(answer: str, required_tokens: Sequence[str]) -> bool:
    norm = unicodedata.normalize("NFKC", answer).lower()
    norm = norm.replace(",", "")
    compact = re.sub(r"\s+", "", norm)
    for tok in required_tokens:
        alts = [a.strip() for a in str(tok).split("|") if a.strip()]
        if not alts:
            continue
        matched = False
        for alt in alts:
            t = unicodedata.normalize("NFKC", alt).lower().replace(",", "")
            t_comp = re.sub(r"\s+", "", t)
            if t in norm or t_comp in compact:
                matched = True
                break
        if not matched:
            return False
    return True


def mcnemar_exact_pvalue(a_hits: Sequence[bool], b_hits: Sequence[bool]) -> Tuple[int, int, float]:
    """Two-sided exact McNemar test over paired boolean correctness vectors (a vs b).
    Returns (n_10_a_only, n_01_b_only, p_value).
    """
    b = sum(1 for a, bb in zip(a_hits, b_hits) if a and not bb)  # a right, b wrong
    c = sum(1 for a, bb in zip(a_hits, b_hits) if not a and bb)  # a wrong, b right
    n = b + c
    if n == 0:
        return b, c, 1.0
    m = min(b, c)
    tail = sum(math.comb(n, i) for i in range(m + 1)) * (0.5 ** n)
    return b, c, min(1.0, 2.0 * tail)


def run_qa_benchmark(
    corpora_texts: Dict[str, Dict[str, str]],
    force_qa: bool = False,
) -> Dict[str, Any]:
    qa_path = ROOT / "benchmarks" / "qa_ground_truth.json"
    questions = json.loads(qa_path.read_text(encoding="utf-8"))
    details_path = PAPER_RESULTS / "qa_eval_details.json"
    summary_path = PAPER_RESULTS / "qa_summary.json"

    existing_cache: Dict[str, Dict[str, Any]] = {}
    if details_path.exists() and not force_qa:
        try:
            prev = json.loads(details_path.read_text(encoding="utf-8"))
            for rec in prev.get("records", []):
                k = f"{rec['model']}::{rec['corpus']}::{rec['id']}::{rec['condition']}"
                existing_cache[k] = rec
        except Exception:
            existing_cache = {}

    # Check Ollama models
    available_models: List[str] = []
    try:
        tags = requests.get("http://localhost:11434/api/tags", timeout=3).json().get("models", [])
        tag_names = {m.get("name", "") for m in tags}
        available_models = [m for m in QA_MODELS if m in tag_names]
    except Exception:
        available_models = []

    if not available_models and not existing_cache:
        print("[qa] Ollama unavailable and no Q&A cache present; skipping live Q&A.")
        return {"mode": "unavailable", "models": []}

    models_to_run = available_models or sorted({r["model"] for r in existing_cache.values()})
    records: List[Dict[str, Any]] = []
    total_queries = len(models_to_run) * len(questions) * len(QA_CONDITIONS)
    done = 0

    for model in models_to_run:
        for cond in QA_CONDITIONS:
            for q in questions:
                qid = q["id"]
                cname = q["corpus"]
                is_external = cname.startswith("05-") or cname.startswith("06-")
                ck = f"{model}::{cname}::{qid}::{cond}"
                done += 1
                full_text = corpora_texts[cname][cond]
                cur_sha = _text_sha16(full_text)

                cached_rec = existing_cache.get(ck)
                # Reuse cache only if prompt context matches (invalidate modified 03/04 if pre-ctx_sha256)
                cache_valid = False
                if cached_rec is not None and not force_qa:
                    if cached_rec.get("ctx_sha256") == cur_sha:
                        cache_valid = True
                    elif not cached_rec.get("ctx_sha256") and cname not in ("03-figures-footnotes", "04-enterprise-mixed"):
                        cache_valid = True
                        cached_rec["ctx_sha256"] = cur_sha

                if cache_valid and cached_rec is not None:
                    cached_rec["passed"] = _answer_matches(cached_rec["answer"], q["required_tokens"])
                    records.append(cached_rec)
                    continue

                ctx = _select_bm25_context(full_text, q["question"], top_k=3) if is_external else full_text
                t0 = time.perf_counter()
                ans = _query_ollama(model, ctx, q["question"])
                lat_ms = round((time.perf_counter() - t0) * 1000.0, 1)
                passed = _answer_matches(ans, q["required_tokens"])
                rec = {
                    "model": model,
                    "id": qid,
                    "corpus": cname,
                    "tier": "External" if is_external else "Controlled",
                    "category": q["category"],
                    "condition": cond,
                    "retrieval": "bm25_k3" if is_external else "full_doc",
                    "ctx_sha256": cur_sha,
                    "question": q["question"],
                    "expected": q["expected_answer"],
                    "required_tokens": q["required_tokens"],
                    "answer": ans,
                    "passed": passed,
                    "latency_ms": lat_ms,
                }
                records.append(rec)
                existing_cache[ck] = rec
                if done % 5 == 0 or not passed:
                    flag = "PASS" if passed else "FAIL"
                    print(f"[qa {done}/{total_queries}] {model} {qid} ({cond}): {flag} ({lat_ms}ms)", flush=True)
                if done % 5 == 0:
                    details_path.write_text(json.dumps({"records": records}, indent=2, ensure_ascii=False), encoding="utf-8")

    details_path.write_text(json.dumps({"records": records}, indent=2, ensure_ascii=False), encoding="utf-8")

    # Compute per-model accuracy and per-model exact McNemar's test (NO invalid pooled McNemar)
    by_model: Dict[str, Any] = {}
    q_order = [q["id"] for q in questions]
    baselines_to_compare = [c for c in QA_CONDITIONS if c != "canonical"]

    for model in models_to_run:
        m_recs = [r for r in records if r["model"] == model]
        lookup = {(r["id"], r["condition"]): r for r in m_recs}

        cond_stats: Dict[str, Any] = {}
        for cond in QA_CONDITIONS:
            hits_all = [bool(lookup[(qid, cond)]["passed"]) for qid in q_order]
            hits_ctrl = [bool(lookup[(qid, cond)]["passed"]) for qid in q_order if lookup[(qid, cond)]["tier"] != "External"]
            hits_ext = [bool(lookup[(qid, cond)]["passed"]) for qid in q_order if lookup[(qid, cond)]["tier"] == "External"]
            cond_stats[cond] = {
                "overall_hits": sum(hits_all),
                "overall_total": len(hits_all),
                "overall_pct": round(100.0 * sum(hits_all) / len(hits_all), 2),
                "controlled_hits": sum(hits_ctrl),
                "controlled_total": len(hits_ctrl),
                "controlled_pct": round(100.0 * sum(hits_ctrl) / len(hits_ctrl), 2),
                "external_hits": sum(hits_ext),
                "external_total": len(hits_ext),
                "external_pct": round(100.0 * sum(hits_ext) / len(hits_ext), 2),
                "hits_vector": hits_all,
            }

        mcnemar = {}
        can_vec = cond_stats["canonical"]["hits_vector"]
        for base_cond in baselines_to_compare:
            base_vec = cond_stats[base_cond]["hits_vector"]
            b, c, p = mcnemar_exact_pvalue(can_vec, base_vec)
            mcnemar[f"canonical_vs_{base_cond}"] = {
                "canonical_only": b,
                "baseline_only": c,
                "p_value": round(p, 4),
            }

        for cond in QA_CONDITIONS:
            del cond_stats[cond]["hits_vector"]

        by_model[model] = {
            "conditions": cond_stats,
            "mcnemar": mcnemar,
        }

    # Repeated-measures item-clustered bootstrap (10,000 resamples over N=52 question clusters)
    clustered_bootstrap: Dict[str, Any] = {}
    can_mat = np.array(
        [
            [
                int(any(r["passed"] for r in records if r["model"] == m and r["id"] == qid and r["condition"] == "canonical"))
                for m in models_to_run
            ]
            for qid in q_order
        ],
        dtype=float,
    )
    for base_cond in baselines_to_compare:
        base_mat = np.array(
            [
                [
                    int(any(r["passed"] for r in records if r["model"] == m and r["id"] == qid and r["condition"] == base_cond))
                    for m in models_to_run
                ]
                for qid in q_order
            ],
            dtype=float,
        )
        clustered_bootstrap[f"canonical_vs_{base_cond}"] = paired_clustered_bootstrap(can_mat, base_mat)

    # Per-corpus breakdown per model
    per_corpus: Dict[str, Any] = {}
    for name, *_ in CORPUS_SPECS:
        per_corpus[name] = {}
        for model in models_to_run:
            sub = [r for r in records if r["corpus"] == name and r["model"] == model]
            if not sub:
                continue
            per_corpus[name][model] = {
                cond: {
                    "hits": sum(1 for r in sub if r["condition"] == cond and r["passed"]),
                    "total": sum(1 for r in sub if r["condition"] == cond),
                    "pct": round(
                        100.0
                        * sum(1 for r in sub if r["condition"] == cond and r["passed"])
                        / max(1, sum(1 for r in sub if r["condition"] == cond)),
                        1,
                    ),
                }
                for cond in QA_CONDITIONS
            }

    summary = {
        "n_questions": len(questions),
        "models": models_to_run,
        "conditions": QA_CONDITIONS,
        "prompt_template": QA_PROMPT_TEMPLATE,
        "grading_rubric": "NFKC-lowercased, comma-stripped, exact/whitespace-collapsed match on all required_tokens (supporting explicit | alternatives)",
        "by_model": by_model,
        "clustered_bootstrap": clustered_bootstrap,
        "per_corpus": per_corpus,
    }
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


# ---------------------------------------------------------------------------
# 7. Aggregates & Exported Tables / Charts
# ---------------------------------------------------------------------------

def _pct_delta(base: float, can: float) -> float:
    """Signed percentage change (Canon - Base) / Base * 100; negative denotes token savings."""
    return round(((can - base) / base) * 100.0, 2) if base > 0 else 0.0


def compute_aggregates(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    groups = {
        "controlled": [r for r in rows if r["tier"] == "Controlled"],
        "external": [r for r in rows if r["tier"] == "External"],
        "overall": rows,
    }
    out: Dict[str, Any] = {}
    for gname, grows in groups.items():
        if not grows:
            continue
        struct_rows = [r for r in grows if r["struct_canonical_pct"] is not None]
        agg: Dict[str, Any] = {
            "count": len(grows),
            "pages_sum": sum(r["pages"] for r in grows),
            "pages_mean": round(statistics.mean(r["pages"] for r in grows), 1),
            "macro_overhead_pct": round(statistics.mean(r["pdf_byte_overhead_pct"] for r in grows), 2),
            "micro_overhead_pct": round(
                100.0
                * sum(r["pdf_byte_delta_bytes"] for r in grows)
                / sum(r["pdfbox_control_bytes"] for r in grows),
                2,
            ),
            "macro_fop_net_delta_pct": round(statistics.mean(r["fop_net_delta_pct"] for r in grows), 2),
            "macro_embed_ms": round(statistics.mean(r["build_embed_latency_ms"] for r in grows), 1),
            "macro_legacy_jvm_ms": round(statistics.mean(r["legacy_jvm_verify_ms"] for r in grows), 1),
            "macro_verify_cold_ms": round(statistics.mean(r["verify_cold_ms"] for r in grows), 1),
            "macro_verify_warm_ms": round(statistics.mean(r["verify_warm_ms"] for r in grows), 1),
            "macro_mean_jacc": round(statistics.mean(r["mean_baseline_jaccard"] for r in grows), 3),
            "macro_mean_lev": round(statistics.mean(r["mean_baseline_levenshtein"] for r in grows), 3),
        }
        for enc in ("o200k", "cl100k"):
            keys = [
                f"tok_{enc}_canonical",
                f"tok_{enc}_canonical_full",
                f"tok_{enc}_pypdf",
                f"tok_{enc}_pdfplumber",
                f"tok_{enc}_pymupdf",
                f"tok_{enc}_baseline_mean",
                f"tok_{enc}_pdfplumber_layout",
                f"tok_{enc}_pymupdf4llm",
                f"tok_{enc}_docling",
            ]
            sums = {k: round(sum(r[k] for r in grows), 1) for k in keys}
            means = {k: round(statistics.mean(r[k] for r in grows), 1) for k in keys}
            can_sum = sums[f"tok_{enc}_canonical"]
            agg[f"{enc}_sums"] = sums
            agg[f"{enc}_means"] = means
            agg[f"{enc}_micro_red"] = {
                "vs_raw": _pct_delta(sums[f"tok_{enc}_baseline_mean"], can_sum),
                "vs_layout": _pct_delta(sums[f"tok_{enc}_pdfplumber_layout"], can_sum),
                "vs_4llm": _pct_delta(sums[f"tok_{enc}_pymupdf4llm"], can_sum),
                "vs_docling": _pct_delta(sums[f"tok_{enc}_docling"], can_sum),
            }
            agg[f"{enc}_macro_red"] = {
                "vs_raw": round(statistics.mean(r[f"red_{enc}_raw_pct"] for r in grows), 2),
                "vs_layout": round(statistics.mean(r[f"red_{enc}_layout_pct"] for r in grows), 2),
                "vs_4llm": round(statistics.mean(r[f"red_{enc}_pymupdf4llm_pct"] for r in grows), 2),
                "vs_docling": round(statistics.mean(r[f"red_{enc}_docling_pct"] for r in grows), 2),
            }

        if struct_rows:
            agg["structural_fidelity"] = {}
            for src in ("pymupdf", "pdfplumber_layout", "pymupdf4llm", "docling", "canonical"):
                macro_f = round(statistics.mean(r[f"struct_{src}_pct"] for r in struct_rows), 1)
                tot_hits = sum(r[f"struct_{src}_tbl_hits"] + r[f"struct_{src}_fn_hits"] for r in struct_rows)
                tot_denom = sum(r["struct_tbl_total"] + r["struct_fn_total"] for r in struct_rows)
                micro_f = round(100.0 * tot_hits / tot_denom, 1) if tot_denom else 0.0
                agg["structural_fidelity"][src] = {
                    "macro_pct": macro_f,
                    "micro_pct": micro_f,
                    "hits": tot_hits,
                    "total": tot_denom,
                }
        out[gname] = agg
    return out


def generate_charts(rows: List[Dict[str, Any]]) -> None:
    PAPER_RESULTS.mkdir(parents=True, exist_ok=True)
    PAPER_FIGURES.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ------------------------------------------------------------------
    # Fig 1: Structured-to-Structured Token Consumption (o200k_base)
    # ------------------------------------------------------------------
    ctrl = [r for r in rows if r["tier"] == "Controlled"]
    ext = [r for r in rows if r["tier"] == "External"]

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.2, 4.6), gridspec_kw={"width_ratios": [1.58, 1.0]}
    )
    series = [
        ("Raw Mean", "tok_o200k_baseline_mean", "#94a3b8"),
        ("pdfplumber (layout)", "tok_o200k_pdfplumber_layout", "#f59e0b"),
        ("pymupdf4llm", "tok_o200k_pymupdf4llm", "#3b82f6"),
        ("Docling", "tok_o200k_docling", "#8b5cf6"),
        ("Canonical AI (Ours)", "tok_o200k_canonical", "#059669"),
    ]
    width = 0.15
    offsets = np.linspace(-2 * width, 2 * width, len(series))

    def _plot_tok_panel(ax, subset, title, scale_k=False):
        x = np.arange(len(subset))
        handles = []
        for idx, (lbl, col, color) in enumerate(series):
            vals = [r[col] / (1000.0 if scale_k else 1.0) for r in subset]
            bars = ax.bar(x + offsets[idx], vals, width=width * 0.90, label=lbl, color=color, edgecolor="black", linewidth=0.45)
            handles.append(bars)
        ax.set_xticks(x)
        ax.set_xticklabels([f"{r['short_label']}\n({r['pages']}p)" for r in subset])
        ax.set_title(title, pad=8)
        ax.set_ylabel("o200k_base Tokens (Thousands)" if scale_k else "o200k_base Tokens")
        ax.grid(axis="y", linestyle="--", alpha=0.35)
        ymax = max(r["tok_o200k_pdfplumber_layout"] / (1000.0 if scale_k else 1.0) for r in subset)
        ymax = max(ymax, max(r["tok_o200k_docling"] / (1000.0 if scale_k else 1.0) for r in subset))
        ax.set_ylim(0, ymax * 1.24)
        can_idx = len(series) - 1
        for i, r in enumerate(subset):
            cval = r["tok_o200k_canonical"] / (1000.0 if scale_k else 1.0)
            pct = r["red_o200k_pymupdf4llm_pct"]
            ax.text(
                x[i] + offsets[can_idx],
                cval + ymax * 0.025,
                f"{pct:+.1f}%",
                ha="center",
                va="bottom",
                fontsize=7.1,
                fontweight="bold",
                color="#065f46",
                rotation=90,
                bbox=dict(boxstyle="round,pad=0.10", fc="white", ec="none", alpha=0.88),
            )
        return handles

    _plot_tok_panel(ax1, ctrl, "(a) Controlled Enterprise Micro-Benchmark (3–12 pages)")
    _plot_tok_panel(ax2, ext, "(b) Real-World External DITA-OT Maps (152–238 pages)", scale_k=True)

    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.93),
        ncol=5,
        frameon=True,
        framealpha=0.95,
    )
    fig.suptitle(
        "Token Consumption Across Extractors (o200k_base); Vertical Labels Show Change vs. pymupdf4llm",
        y=0.99,
        fontsize=11,
        fontweight="bold",
    )
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.14, top=0.78, wspace=0.18)
    for dest in (PAPER_RESULTS / "fig1_token_reduction.png", PAPER_FIGURES / "fig1_token_reduction.png"):
        fig.savefig(dest, dpi=300, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Fig 2: Empirical Cross-Parser Divergence (Baselines Only, No Tautology)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(8.4, 4.0))
    x = np.arange(len(rows))
    w = 0.25
    j_mean = [r["mean_baseline_jaccard"] for r in rows]
    l_mean = [r["mean_baseline_levenshtein"] for r in rows]
    l_min = [r["min_baseline_levenshtein"] for r in rows]

    b1 = ax.bar(x - w, j_mean, width=w * 0.92, label="Mean Pairwise Jaccard", color="#64748b", edgecolor="black", linewidth=0.45)
    b2 = ax.bar(x, l_mean, width=w * 0.92, label="Mean Pairwise Levenshtein", color="#f97316", edgecolor="black", linewidth=0.45)
    b3 = ax.bar(x + w, l_min, width=w * 0.92, label="Worst-Pair Levenshtein", color="#dc2626", edgecolor="black", linewidth=0.45)

    ax.axhline(1.0, color="#059669", linestyle="--", linewidth=1.3, zorder=2, label="Deterministic Identity (1.000)")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r['short_label']}\n({r['pages']}p)" for r in rows])
    ax.set_ylabel("Pairwise Token Sequence Similarity")
    ax.set_ylim(0.50, 1.15)
    ax.set_title("Cross-Parser Divergence Across Baseline Extractors", pad=10)
    ax.grid(axis="y", linestyle="--", alpha=0.35)

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                h + 0.015,
                f"{h:.2f}",
                ha="center",
                va="bottom",
                fontsize=6.8,
                zorder=5,
                bbox=dict(boxstyle="round,pad=0.06", fc="white", ec="none", alpha=0.90),
            )

    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=True)
    fig.subplots_adjust(left=0.09, right=0.97, bottom=0.24, top=0.89)
    for dest in (PAPER_RESULTS / "fig2_parser_divergence.png", PAPER_FIGURES / "fig2_parser_divergence.png"):
        fig.savefig(dest, dpi=300, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Fig 3: PDF/A-3 Byte Overhead & Verification Latency (N=30 medians)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4))
    x = np.arange(len(rows))
    short_ticks = [f"{r['short_label']}\n({r['pages']}p)" for r in rows]

    ov_vals = [r["pdf_byte_overhead_pct"] for r in rows]
    bar_colors = ["#0284c7" if r["tier"] == "Controlled" else "#0d9488" for r in rows]
    b_ov = ax1.bar(x, ov_vals, width=0.55, color=bar_colors, edgecolor="black", linewidth=0.5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(short_ticks)
    ax1.set_ylabel("Embedded /AF Container Overhead (%)")
    ax1.set_title("(a) PDF/A-3 /AF Byte Overhead vs. Clean PDFBox Baseline", pad=8)
    ax1.set_ylim(0, max(1.0, max(ov_vals)) * 1.24)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    for bar, v in zip(b_ov, ov_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2.0, v + 0.20, f"+{v:.2f}%", ha="center", va="bottom", fontsize=7.6, fontweight="bold")

    w_lat = 0.20
    lat_series = [
        ("Build Embed+Sign (JVM)", [r["build_embed_latency_ms"] for r in rows], "#475569"),
        ("Legacy JVM Verify", [r["legacy_jvm_verify_ms"] for r in rows], "#e11d48"),
        ("Python Byte-Range (Cold, Med.)", [r["verify_cold_ms"] for r in rows], "#2563eb"),
        ("Python Byte-Range (Warm, Med.)", [r["verify_warm_ms"] for r in rows], "#059669"),
    ]
    lat_off = np.linspace(-1.5 * w_lat, 1.5 * w_lat, len(lat_series))
    for i, (lbl, vals, col) in enumerate(lat_series):
        bars = ax2.bar(x + lat_off[i], vals, width=w_lat * 0.92, label=lbl, color=col, edgecolor="black", linewidth=0.45)
        if "Legacy JVM" in lbl or "Warm" in lbl:
            for bar, val in zip(bars, vals):
                ax2.text(
                    bar.get_x() + bar.get_width() / 2.0,
                    val * 1.15,
                    f"{int(round(val))}",
                    ha="center",
                    va="bottom",
                    fontsize=6.8,
                )

    ax2.set_yscale("log")
    ax2.set_ylim(3, max(r["legacy_jvm_verify_ms"] for r in rows) * 3.5)
    ax2.set_xticks(x)
    ax2.set_xticklabels(short_ticks)
    ax2.set_ylabel("Latency (ms, log scale)")
    ax2.set_title("(b) Signing & Verification Latency (JVM vs. Pure-Python N=30)", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, which="both")
    ax2.legend(loc="upper left", fontsize=7.2, frameon=True)

    fig.suptitle(
        "Container Storage Overhead and Cryptographic Verification Latency Across 3–238 Page PDFs",
        y=0.96,
        fontsize=11,
        fontweight="bold",
    )
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.14, top=0.82, wspace=0.22)
    for dest in (PAPER_RESULTS / "fig3_overhead_latency.png", PAPER_FIGURES / "fig3_overhead_latency.png"):
        fig.savefig(dest, dpi=300, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)

    # Programmatic margin check verifying zero clipped pixels in top/right 10px borders
    for fname in ("fig1_token_reduction.png", "fig2_parser_divergence.png", "fig3_overhead_latency.png"):
        img = plt.imread(str(PAPER_FIGURES / fname))
        rgb = img[:, :, :3]
        top_min = float(rgb[:10, :, :].min())
        right_min = float(rgb[:, -10:, :].min())
        if top_min < 0.98 or right_min < 0.98:
            raise RuntimeError(
                f"Clipped non-white pixels in {fname} border: top_min={top_min:.3f}, right_min={right_min:.3f}"
            )
        print(f"[chart-check] {fname}: pure-white 10px top/right margins verified (min={min(top_min, right_min):.3f})")


# ---------------------------------------------------------------------------
# 8. Export LaTeX Tables, CSV, and Summary Markdown
# ---------------------------------------------------------------------------

def write_outputs(
    rows: List[Dict[str, Any]],
    agg: Dict[str, Any],
    verapdf: Dict[str, Any],
    qa_summary: Dict[str, Any],
) -> None:
    PAPER_RESULTS.mkdir(parents=True, exist_ok=True)
    # Extract trial vectors into latency_trials.json cleanly before CSV export
    latency_trials = {
        r["corpus"]: {
            "cold_median_ms": r["verify_cold_ms"],
            "cold_iqr_ms": r["verify_cold_iqr_ms"],
            "warm_median_ms": r["verify_warm_ms"],
            "warm_iqr_ms": r["verify_warm_iqr_ms"],
            "cold_trials_ms": r.pop("_cold_trials_ms", []),
            "warm_trials_ms": r.pop("_warm_trials_ms", []),
        }
        for r in rows
    }
    (PAPER_RESULTS / "latency_trials.json").write_text(json.dumps(latency_trials, indent=2), encoding="utf-8")

    csv_path = PAPER_RESULTS / "results_summary.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    (PAPER_RESULTS / "aggregate_summary.json").write_text(json.dumps(agg, indent=2), encoding="utf-8")

    # Auto-generate crisp IEEEtran LaTeX reference tables in paper-results/ieee_tables.tex
    lines: List[str] = [
        "% Auto-generated by benchmarks/run_ieee_eval.py (Final Camera-Ready Revision)",
        "% Verified verbatim against paper-results/results_summary.csv and aggregate_summary.json",
        "",
        "\\begin{table*}[t]",
        "\\centering",
        "\\caption{Token Consumption (\\texttt{o200k\\_base}), Isolated \\texttt{/AF} Byte Overhead (+), Token Change (-), and Verification Latency (N=30 Median \\(\\pm\\) IQR)}",
        "\\label{tab:token-overhead}",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{@{}lrrrrrrrrrrr@{}}",
        "\\toprule",
        "\\textbf{Corpus} & \\textbf{Pages} & \\textbf{Canon.} & \\textbf{Raw Mean} & \\textbf{Layout} & \\textbf{4llm} & \\textbf{Docling} & \\textbf{vs.\\ 4llm} & \\textbf{vs.\\ Doc.} & \\textbf{/AF Overhd.} & \\textbf{JVM Ver.} & \\textbf{Py Cold / Warm (IQR)} \\\\",
        "\\midrule",
    ]
    for r in rows:
        lines.append(
            f"\\texttt{{{r['short_label']}}} & {r['pages']} & {r['tok_o200k_canonical']:,} & "
            f"{r['tok_o200k_baseline_mean']:.1f} & {r['tok_o200k_pdfplumber_layout']:,} & "
            f"{r['tok_o200k_pymupdf4llm']:,} & {r['tok_o200k_docling']:,} & "
            f"{r['red_o200k_pymupdf4llm_pct']:+.1f}\\% & {r['red_o200k_docling_pct']:+.1f}\\% & "
            f"+{r['pdf_byte_overhead_pct']:.2f}\\% & {r['legacy_jvm_verify_ms']:.1f} & "
            f"{r['verify_cold_ms']:.1f} ({r['verify_cold_iqr_ms']:.1f}) / {r['verify_warm_ms']:.1f} ({r['verify_warm_iqr_ms']:.1f}) \\\\"
        )
    c_agg = agg["controlled"]
    o_agg = agg["overall"]
    lines += [
        "\\midrule",
        f"\\textbf{{Controlled Macro-Mean}} & {c_agg['pages_mean']:.1f} & {c_agg['o200k_means']['tok_o200k_canonical']:,.1f} & "
        f"{c_agg['o200k_means']['tok_o200k_baseline_mean']:,.1f} & {c_agg['o200k_means']['tok_o200k_pdfplumber_layout']:,.1f} & "
        f"{c_agg['o200k_means']['tok_o200k_pymupdf4llm']:,.1f} & {c_agg['o200k_means']['tok_o200k_docling']:,.1f} & "
        f"{c_agg['o200k_macro_red']['vs_4llm']:+.1f}\\% & {c_agg['o200k_macro_red']['vs_docling']:+.1f}\\% & "
        f"+{c_agg['macro_overhead_pct']:.2f}\\% & {c_agg['macro_legacy_jvm_ms']:.1f} & "
        f"{c_agg['macro_verify_cold_ms']:.1f} / {c_agg['macro_verify_warm_ms']:.1f} \\\\",
        f"\\textbf{{Overall Macro-Mean}} & {o_agg['pages_mean']:.1f} & {o_agg['o200k_means']['tok_o200k_canonical']:,.1f} & "
        f"{o_agg['o200k_means']['tok_o200k_baseline_mean']:,.1f} & {o_agg['o200k_means']['tok_o200k_pdfplumber_layout']:,.1f} & "
        f"{o_agg['o200k_means']['tok_o200k_pymupdf4llm']:,.1f} & {o_agg['o200k_means']['tok_o200k_docling']:,.1f} & "
        f"{o_agg['o200k_macro_red']['vs_4llm']:+.1f}\\% & {o_agg['o200k_macro_red']['vs_docling']:+.1f}\\% & "
        f"+{o_agg['macro_overhead_pct']:.2f}\\% & {o_agg['macro_legacy_jvm_ms']:.1f} & "
        f"{o_agg['macro_verify_cold_ms']:.1f} / {o_agg['macro_verify_warm_ms']:.1f} \\\\",
        f"\\textbf{{Overall Micro (Pool Sum)}} & {o_agg['pages_sum']} & {int(o_agg['o200k_sums']['tok_o200k_canonical']):,} & "
        f"{o_agg['o200k_sums']['tok_o200k_baseline_mean']:,.1f} & {int(o_agg['o200k_sums']['tok_o200k_pdfplumber_layout']):,} & "
        f"{int(o_agg['o200k_sums']['tok_o200k_pymupdf4llm']):,} & {int(o_agg['o200k_sums']['tok_o200k_docling']):,} & "
        f"{o_agg['o200k_micro_red']['vs_4llm']:+.1f}\\% & {o_agg['o200k_micro_red']['vs_docling']:+.1f}\\% & "
        f"+{o_agg['micro_overhead_pct']:.2f}\\% & --- & --- \\\\",
        "\\bottomrule",
        "\\end{tabular}%",
        "}",
        "\\end{table*}",
        "",
    ]
    (PAPER_RESULTS / "ieee_tables.tex").write_text("\n".join(lines), encoding="utf-8")

    # Summary Markdown
    md = [
        "# IEEE Benchmark Summary (Final Revision)\n",
        f"- **veraPDF PDF/A-3b Validation**: `{verapdf['compliant_count']}/{verapdf['total_corpora']}` compliant\n",
        "\n## Per-Corpus Metrics (`o200k_base`)\n",
        "| Corpus | Tier | Pages | Canon. | Raw Mean | Layout | 4llm | Docling | vs 4llm | vs Docling | /AF Overhead | JVM Verify (ms) | Py Cold Med (IQR) | Py Warm Med (IQR) |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        md.append(
            f"| {r['short_label']} | {r['tier']} | {r['pages']} | {r['tok_o200k_canonical']:,} | "
            f"{r['tok_o200k_baseline_mean']:.1f} | {r['tok_o200k_pdfplumber_layout']:,} | "
            f"{r['tok_o200k_pymupdf4llm']:,} | {r['tok_o200k_docling']:,} | "
            f"{r['red_o200k_pymupdf4llm_pct']:+.2f}% | {r['red_o200k_docling_pct']:+.2f}% | "
            f"+{r['pdf_byte_overhead_pct']:.2f}% | {r['legacy_jvm_verify_ms']:.1f} | "
            f"{r['verify_cold_ms']:.1f} ({r['verify_cold_iqr_ms']:.1f}) | {r['verify_warm_ms']:.1f} ({r['verify_warm_iqr_ms']:.1f}) |"
        )
    if qa_summary.get("models"):
        md.append("\n## Expanded Q&A Accuracy, Per-Model McNemar & Item-Clustered Bootstrap (N=" + str(qa_summary["n_questions"]) + ")\n")
        for m, info in qa_summary["by_model"].items():
            c = info["conditions"]
            mc = info["mcnemar"]
            md.append(
                f"- **{m}**: PyMuPDF `{c['pymupdf']['overall_pct']}%` (`{c['pymupdf']['overall_hits']}/{c['pymupdf']['overall_total']}`), "
                f"pymupdf4llm `{c['pymupdf4llm']['overall_pct']}%` (`{c['pymupdf4llm']['overall_hits']}/{c['pymupdf4llm']['overall_total']}`), "
                f"Docling `{c['docling']['overall_pct']}%` (`{c['docling']['overall_hits']}/{c['docling']['overall_total']}`), "
                f"Canonical `{c['canonical']['overall_pct']}%` (`{c['canonical']['overall_hits']}/{c['canonical']['overall_total']}`) "
                f"| McNemar p: vs fitz=`{mc['canonical_vs_pymupdf']['p_value']}`, vs 4llm=`{mc['canonical_vs_pymupdf4llm']['p_value']}`, vs docling=`{mc['canonical_vs_docling']['p_value']}`"
            )
        md.append("\n### Paired Item-Clustered Bootstrap (10,000 Resamples over 52 Question IDs)\n")
        for k, b in qa_summary.get("clustered_bootstrap", {}).items():
            md.append(
                f"- **{k}**: diff=`{b['diff_pp']:+.2f} pp` (95% CI `[{b['ci95_low_pp']:+.2f}, {b['ci95_high_pp']:+.2f}]`, two-sided `p={b['p_value']}`)"
            )
    (PAPER_RESULTS / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Main Driver
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Run Major Revision IEEE benchmark suite.")
    parser.add_argument("--force-extract", action="store_true", help="Re-extract cached baseline texts.")
    parser.add_argument("--force-embed", action="store_true", help="Re-run FOP baseline & embed timing.")
    parser.add_argument("--force-verapdf", action="store_true", help="Re-run veraPDF CLI validation.")
    parser.add_argument("--force-qa", action="store_true", help="Re-query Ollama Q&A ignoring cache.")
    parser.add_argument("--skip-qa", action="store_true", help="Skip Q&A benchmark step.")
    args = parser.parse_args()

    PAPER_RESULTS.mkdir(parents=True, exist_ok=True)
    PAPER_FIGURES.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    env_meta = capture_env_metadata()
    print(f"[env] {env_meta['cpu_model']} ({env_meta['physical_cores']}C/{env_meta['logical_cores']}T, {env_meta['ram_gb']} GB RAM)")
    verapdf_rep = run_verapdf_audit(force=args.force_verapdf)

    embed_cache_path = PAPER_RESULTS / "embed_measurements.json"
    embed_cache: Dict[str, Any] = {}
    if embed_cache_path.exists() and not args.force_embed:
        try:
            embed_cache = json.loads(embed_cache_path.read_text(encoding="utf-8"))
        except Exception:
            embed_cache = {}

    struct_gt = json.loads((ROOT / "benchmarks" / "structural_ground_truth.json").read_text(encoding="utf-8"))
    enc_o200k = tiktoken.get_encoding("o200k_base")
    enc_cl100k = tiktoken.get_encoding("cl100k_base")
    gw = VerificationGateway(keys_dir=KEYS_DIR)

    rows: List[Dict[str, Any]] = []
    corpora_texts: Dict[str, Dict[str, str]] = {}

    for name, label, short_label, tier, ditamap, pdf_path in CORPUS_SPECS:
        print(f"\n=== Evaluating {name} ({label}) ===", flush=True)
        res = gw.verify(pdf_path)
        if res.status != TrustDecision.TRUSTED:
            raise RuntimeError(f"Gateway failed on {pdf_path}: {res.status} — {res.reason}")

        can_full = res.canonical_markdown or ""
        can_pay = res.payload_for_llm or gw.strip_yaml_frontmatter(can_full)
        (CACHE_DIR / f"{name}.canonical_full.md").write_text(can_full, encoding="utf-8")
        (CACHE_DIR / f"{name}.canonical.md").write_text(can_pay, encoding="utf-8")

        with pymupdf.open(str(pdf_path)) as doc:
            pages = len(doc)

        ext_texts = {
            "pypdf": get_cached_or_extract(name, pdf_path, "pypdf", _extract_pypdf, "txt", args.force_extract),
            "pdfplumber": get_cached_or_extract(
                name, pdf_path, "pdfplumber", lambda p: _extract_pdfplumber(p, False), "txt", args.force_extract
            ),
            "pdfplumber_layout": get_cached_or_extract(
                name, pdf_path, "pdfplumber_layout", lambda p: _extract_pdfplumber(p, True), "txt", args.force_extract
            ),
            "pymupdf": get_cached_or_extract(name, pdf_path, "pymupdf", _extract_pymupdf, "txt", args.force_extract),
            "pymupdf4llm": get_cached_or_extract(
                name, pdf_path, "pymupdf4llm", _extract_pymupdf4llm, "md", args.force_extract
            ),
            "docling": get_cached_or_extract(name, pdf_path, "docling", _extract_docling, "md", args.force_extract),
            "canonical": can_pay,
        }
        corpora_texts[name] = {
            "pymupdf": ext_texts["pymupdf"],
            "pymupdf4llm": ext_texts["pymupdf4llm"],
            "docling": ext_texts["docling"],
            "canonical": can_pay,
        }

        ov = measure_embed_and_verify(name, ditamap, pdf_path, can_full, embed_cache, args.force_embed)
        embed_cache_path.write_text(json.dumps(embed_cache, indent=2), encoding="utf-8")

        div = compute_divergence_metrics(ext_texts)

        # Tokens (both encodings)
        tok: Dict[str, Any] = {}
        for enc_name, enc in (("o200k", enc_o200k), ("cl100k", enc_cl100k)):
            t_can = len(enc.encode(can_pay, disallowed_special=()))
            t_full = len(enc.encode(can_full, disallowed_special=()))
            t_pypdf = len(enc.encode(ext_texts["pypdf"], disallowed_special=()))
            t_plumb = len(enc.encode(ext_texts["pdfplumber"], disallowed_special=()))
            t_fitz = len(enc.encode(ext_texts["pymupdf"], disallowed_special=()))
            t_lay = len(enc.encode(ext_texts["pdfplumber_layout"], disallowed_special=()))
            t_4llm = len(enc.encode(ext_texts["pymupdf4llm"], disallowed_special=()))
            t_doc = len(enc.encode(ext_texts["docling"], disallowed_special=()))
            t_raw_mean = round((t_pypdf + t_plumb + t_fitz) / 3.0, 1)
            tok[f"tok_{enc_name}_canonical_full"] = t_full
            tok[f"tok_{enc_name}_canonical"] = t_can
            tok[f"tok_{enc_name}_pypdf"] = t_pypdf
            tok[f"tok_{enc_name}_pdfplumber"] = t_plumb
            tok[f"tok_{enc_name}_pymupdf"] = t_fitz
            tok[f"tok_{enc_name}_baseline_mean"] = t_raw_mean
            tok[f"tok_{enc_name}_pdfplumber_layout"] = t_lay
            tok[f"tok_{enc_name}_pymupdf4llm"] = t_4llm
            tok[f"tok_{enc_name}_docling"] = t_doc
            tok[f"red_{enc_name}_raw_pct"] = _pct_delta(t_raw_mean, t_can)
            tok[f"red_{enc_name}_layout_pct"] = _pct_delta(t_lay, t_can)
            tok[f"red_{enc_name}_pymupdf4llm_pct"] = _pct_delta(t_4llm, t_can)
            tok[f"red_{enc_name}_docling_pct"] = _pct_delta(t_doc, t_can)

        # Structural fidelity across 5 extractors
        gt_entry = struct_gt[name]
        struct_cols: Dict[str, Any] = {
            "struct_tbl_total": len(gt_entry.get("table_rows", [])),
            "struct_fn_total": len(gt_entry.get("footnotes", [])),
        }
        for src in ("pymupdf", "pdfplumber_layout", "pymupdf4llm", "docling", "canonical"):
            sc = score_structural_fidelity(ext_texts[src], gt_entry)
            struct_cols[f"struct_{src}_tbl_hits"] = sc["tbl_hits"]
            struct_cols[f"struct_{src}_tbl_pct"] = sc["tbl_pct"]
            struct_cols[f"struct_{src}_fn_hits"] = sc["fn_hits"]
            struct_cols[f"struct_{src}_fn_pct"] = sc["fn_pct"]
            struct_cols[f"struct_{src}_pct"] = sc["combined_pct"]

        row = {
            "corpus": name,
            "label": label,
            "short_label": short_label,
            "tier": tier,
            "pages": pages,
            "verapdf_3b_compliant": verapdf_rep["corpora"][name]["compliant"],
            **ov,
            **tok,
            **div,
            **struct_cols,
        }
        rows.append(row)
        print(
            f"[done] {name}: o200k canon={row['tok_o200k_canonical']} vs 4llm={row['tok_o200k_pymupdf4llm']} "
            f"({row['red_o200k_pymupdf4llm_pct']:+.2f}%) vs docling={row['tok_o200k_docling']} "
            f"({row['red_o200k_docling_pct']:+.2f}%), struct canon={row['struct_canonical_pct']}%, "
            f"verify cold/warm={row['verify_cold_ms']}/{row['verify_warm_ms']}ms",
            flush=True,
        )

    qa_summary = {} if args.skip_qa else run_qa_benchmark(corpora_texts, force_qa=args.force_qa)
    agg = compute_aggregates(rows)
    generate_charts(rows)
    write_outputs(rows, agg, verapdf_rep, qa_summary)
    print("\n[complete] All benchmark artifacts written to paper-results/ and paper/figures/")


if __name__ == "__main__":
    main()
