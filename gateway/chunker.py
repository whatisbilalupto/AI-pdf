#!/usr/bin/env python3
"""Structure-aware Markdown chunker for verified pdf-ai-trust canonical payloads.

Zero-external-dependency chunker implementing:
  1. Heading-boundary splitting (#, ##, ###)
  2. Hierarchical breadcrumb injection ([Context: H1 > H2 > H3])
  3. Header-repeating GFM pipe table splits
  4. Atomic block protection (fenced code blocks & numbered step lists)
  5. Automatic footnote co-location ([Co-located Footnotes])
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_FN_DEF_RE = re.compile(r"^\[\^([^\]]+)\]:\s*(.*)$")
_FN_REF_RE = re.compile(r"\[\^([^\]]+)\]")
_FENCE_RE = re.compile(r"^(`{3,}|~{3,})(.*)$")
_STEP_RE = re.compile(r"^\d+[.)]\s+")
_PIPE_ROW_RE = re.compile(r"^\s*\|.*\|\s*$")
_PIPE_SEP_RE = re.compile(r"^\s*\|(?:\s*:?-+:?\s*\|)+\s*$")


def _word_count(text: str) -> int:
    return len(text.split())


def _extract_footnotes(lines: List[str]) -> Tuple[List[str], Dict[str, str]]:
    """Separate [^n]: footnote definitions from body lines (ignoring fenced code blocks)."""
    body: List[str] = []
    footnotes: Dict[str, str] = {}
    i = 0
    n = len(lines)
    fence_char: str | None = None
    fence_len = 0
    while i < n:
        line = lines[i]
        mf = _FENCE_RE.match(line.strip())
        if mf:
            tok_char = mf.group(1)[0]
            tok_len = len(mf.group(1))
            if fence_char is None:
                fence_char, fence_len = tok_char, tok_len
            elif tok_char == fence_char and tok_len >= fence_len and not mf.group(2).strip():
                fence_char, fence_len = None, 0
            body.append(line)
            i += 1
            continue
        if fence_char is not None:
            body.append(line)
            i += 1
            continue
        m = _FN_DEF_RE.match(line)
        if m:
            fid = m.group(1).strip()
            parts = [line.rstrip()]
            i += 1
            while i < n and (lines[i].startswith("  ") or lines[i].startswith("\t")):
                parts.append(lines[i].rstrip())
                i += 1
            footnotes[fid] = "\n".join(parts)
            continue
        body.append(line)
        i += 1
    return body, footnotes


def _parse_blocks(lines: List[str]) -> List[Dict]:
    """Parse body lines into typed structural blocks (heading, table, code, steps, paragraph)."""
    blocks: List[Dict] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue

        # 1. Heading (#, ##, ###)
        mh = _HEADING_RE.match(line)
        if mh:
            blocks.append({
                "type": "heading",
                "level": len(mh.group(1)),
                "title": mh.group(2).strip(),
                "text": line.strip(),
            })
            i += 1
            continue

        # 2. Fenced code block (atomic)
        mf = _FENCE_RE.match(line.strip())
        if mf:
            fence_char = mf.group(1)[0]
            fence_len = len(mf.group(1))
            code_lines = [line.rstrip()]
            i += 1
            while i < n:
                code_lines.append(lines[i].rstrip())
                end_m = _FENCE_RE.match(lines[i].strip())
                if end_m and end_m.group(1)[0] == fence_char and len(end_m.group(1)) >= fence_len and not end_m.group(2).strip():
                    i += 1
                    break
                i += 1
            blocks.append({"type": "code", "text": "\n".join(code_lines)})
            continue

        # 3. GFM pipe table
        if _PIPE_ROW_RE.match(line) and i + 1 < n and _PIPE_SEP_RE.match(lines[i + 1]):
            header = line.strip()
            sep = lines[i + 1].strip()
            rows: List[str] = []
            i += 2
            while i < n and _PIPE_ROW_RE.match(lines[i]):
                rows.append(lines[i].strip())
                i += 1
            blocks.append({"type": "table", "header": header, "sep": sep, "rows": rows})
            continue

        # 4. Contiguous numbered step list (atomic)
        if _STEP_RE.match(line.lstrip()):
            step_lines = [line.rstrip()]
            i += 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    # Include blank line only if immediately followed by another numbered step
                    if i + 1 < n and _STEP_RE.match(lines[i + 1].lstrip()):
                        step_lines.append("")
                        i += 1
                        continue
                    break
                if _STEP_RE.match(nxt.lstrip()) or nxt.startswith("  ") or nxt.startswith("\t"):
                    step_lines.append(nxt.rstrip())
                    i += 1
                    continue
                break
            blocks.append({"type": "steps", "text": "\n".join(step_lines)})
            continue

        # 5. Generic paragraph / prose / bullet / blockquote block
        para_lines = [line.rstrip()]
        i += 1
        while i < n:
            nxt = lines[i]
            if not nxt.strip():
                break
            if _HEADING_RE.match(nxt) or _FENCE_RE.match(nxt.strip()) or _STEP_RE.match(nxt.lstrip()):
                break
            if _PIPE_ROW_RE.match(nxt) and i + 1 < n and _PIPE_SEP_RE.match(lines[i + 1]):
                break
            para_lines.append(nxt.rstrip())
            i += 1
        blocks.append({"type": "paragraph", "text": "\n".join(para_lines)})

    return blocks


def _split_table_block(block: Dict, budget_words: int) -> List[str]:
    """Split an oversized GFM table strictly between rows, repeating header + separator."""
    header = block["header"]
    sep = block["sep"]
    rows = block["rows"]
    head_block = f"{header}\n{sep}"
    head_wc = _word_count(head_block)

    if not rows:
        return [head_block]

    full_table = head_block + "\n" + "\n".join(rows)
    if _word_count(full_table) <= budget_words:
        return [full_table]

    chunks: List[str] = []
    cur_rows: List[str] = []
    cur_wc = head_wc
    for row in rows:
        rwc = _word_count(row)
        if cur_rows and cur_wc + rwc > budget_words:
            chunks.append(head_block + "\n" + "\n".join(cur_rows))
            cur_rows = [row]
            cur_wc = head_wc + rwc
        else:
            cur_rows.append(row)
            cur_wc += rwc
    if cur_rows:
        chunks.append(head_block + "\n" + "\n".join(cur_rows))
    return chunks


def _format_chunk(
    chunk_index: int,
    breadcrumb: str,
    body_text: str,
    footnotes: Dict[str, str],
) -> Dict:
    """Assemble final chunk text with breadcrumb prefix and co-located footnotes."""
    parts = [f"[Context: {breadcrumb}]", body_text.strip()]
    refs_seen: List[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in body_text.splitlines():
        mf = _FENCE_RE.match(line.strip())
        if mf:
            tok_char = mf.group(1)[0]
            tok_len = len(mf.group(1))
            if fence_char is None:
                fence_char, fence_len = tok_char, tok_len
            elif tok_char == fence_char and tok_len >= fence_len and not mf.group(2).strip():
                fence_char, fence_len = None, 0
            continue
        if fence_char is not None or _FN_DEF_RE.match(line):
            continue
        for m in _FN_REF_RE.finditer(line):
            fid = m.group(1).strip()
            if fid in footnotes and fid not in refs_seen:
                refs_seen.append(fid)

    if refs_seen:
        fn_lines = ["[Co-located Footnotes]"] + [footnotes[fid] for fid in refs_seen]
        parts.append("\n".join(fn_lines))

    final_text = "\n\n".join(p for p in parts if p)
    return {
        "chunk_index": chunk_index,
        "breadcrumb": breadcrumb,
        "text": final_text,
        "word_count": _word_count(final_text),
        "footnote_refs": refs_seen,
    }


def chunk_markdown(text: str, max_words: int = 320) -> List[Dict]:
    """Split verified Canonical AI Markdown into structure-preserving, self-contained chunks."""
    if max_words < 20:
        raise ValueError("max_words must be >= 20")

    normalized = text.replace("\r\n", "\n").strip()
    if not normalized:
        return []

    body_lines, footnotes = _extract_footnotes(normalized.splitlines())
    blocks = _parse_blocks(body_lines)
    if not blocks:
        return []

    headings = ["", "", "", "", "", ""]
    chunks: List[Dict] = []
    cur_parts: List[str] = []
    cur_wc = 0
    cur_crumb = "Document"

    def _active_crumb() -> str:
        active = [h for h in headings if h]
        return " > ".join(active) if active else "Document"

    def _flush() -> None:
        nonlocal cur_parts, cur_wc
        if not cur_parts:
            return
        body_text = "\n\n".join(cur_parts).strip()
        if body_text:
            chunks.append(_format_chunk(len(chunks), cur_crumb, body_text, footnotes))
        cur_parts = []
        cur_wc = 0

    for blk in blocks:
        btype = blk["type"]
        if btype == "heading":
            _flush()
            lvl = blk["level"]
            headings[lvl - 1] = blk["title"]
            for deeper in range(lvl, 6):
                headings[deeper] = ""
            cur_crumb = _active_crumb()
            cur_parts.append(blk["text"])
            cur_wc += _word_count(blk["text"])
            continue

        crumb_overhead = _word_count(f"[Context: {cur_crumb}]")
        eff_budget = max(20, max_words - crumb_overhead)

        if btype == "table":
            table_pieces = _split_table_block(blk, eff_budget)
            for idx, piece in enumerate(table_pieces):
                pwc = _word_count(piece)
                if cur_parts and (cur_wc + pwc > eff_budget or idx > 0):
                    _flush()
                cur_parts.append(piece)
                cur_wc += pwc
                if len(table_pieces) > 1 and idx < len(table_pieces) - 1:
                    _flush()
            continue

        # Atomic blocks (code, steps) & paragraphs
        btext = blk["text"]
        bwc = _word_count(btext)
        if cur_parts and cur_wc + bwc > eff_budget:
            _flush()
        cur_parts.append(btext)
        cur_wc += bwc

    _flush()
    return chunks


def main() -> int:
    parser = argparse.ArgumentParser(description="Structure-aware chunker for Canonical AI Markdown.")
    parser.add_argument("input", help="Path to Markdown file (or '-' for stdin)")
    parser.add_argument("--max-words", type=int, default=320, help="Target max words per chunk (default: 320)")
    parser.add_argument("--json", action="store_true", help="Emit JSON array instead of formatted text")
    args = parser.parse_args()

    raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
    result = chunk_markdown(raw, max_words=args.max_words)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for c in result:
            print(f"=== Chunk {c['chunk_index']} ({c['word_count']} words) | {c['breadcrumb']} ===")
            print(c["text"])
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
