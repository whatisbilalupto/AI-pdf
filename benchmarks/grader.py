#!/usr/bin/env python3
"""Hardened deterministic Q&A grader for pdf-ai-trust empirical benchmarks.

Implements:
  - NFKC normalization, lowercasing, Markdown escape/delimiter stripping, whitespace collapse
  - Word/token-boundary matching (prevents 'image.list' inside 'flagimage.list' or '2' inside 'Table 2.1')
  - Negation-echo rejection (rejects 'not present', 'not mentioned', 'not found in the excerpt', etc.)
  - Implied-unit normalization (e.g., accepts '2' for '2 seconds' when question asks 'how many seconds')
"""

from __future__ import annotations

import re
import unicodedata
from typing import Sequence


_MD_UNESCAPE_RE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|])")
_ITALIC_UNDERSCORE_RE = re.compile(r"(?<![A-Za-z0-9])_+|_+(?![A-Za-z0-9])")

_NEGATION_ECHO_RE = re.compile(
    r"\b(?:"
    r"not\s+(?:present|mentioned|found|specified|stated|provided|included|available|given|listed)"
    r"|no\s+mention\s+of"
    r"|does\s+not\s+(?:contain|mention|specify|state|include)"
    r"|cannot\s+be\s+determined"
    r"|unable\s+to\s+(?:find|determine|locate)"
    r")\b",
    re.IGNORECASE,
)

_NUM_UNIT_RE = re.compile(r"^([+-]?\d+(?:\.\d+)?)\s*([a-zA-Z%°µ]+(?:/[a-zA-Z0-9]+)?)$")


def normalize_text(text: str, strip_underscores: bool = False) -> str:
    """Normalize text via NFKC, lowercasing, Markdown unescaping, and whitespace collapse."""
    s = unicodedata.normalize("NFKC", text).lower()
    s = _MD_UNESCAPE_RE.sub(r"\1", s)
    s = s.replace("`", "").replace("*", "").replace(",", "")
    if strip_underscores:
        s = _ITALIC_UNDERSCORE_RE.sub("", s)
    return re.sub(r"\s+", " ", s).strip()


def _boundary_match(candidate: str, haystack: str) -> bool:
    """Match candidate inside haystack respecting alphanumeric/dot boundaries."""
    if not candidate:
        return False
    parts = [re.escape(p) for p in candidate.split()]
    body = r"\s+".join(parts)
    prefix = r"(?<![A-Za-z0-9_])(?<!\d\.)" if candidate[0].isalnum() else ""
    suffix = r"(?![A-Za-z0-9_]|\.[A-Za-z0-9])" if candidate[-1].isalnum() else ""
    pattern = prefix + body + suffix
    if re.search(pattern, haystack):
        return True
    # Compact fallback (e.g. '16.84 mpa(g)' vs '16.84mpa(g)')
    if " " in candidate:
        comp_cand = candidate.replace(" ", "")
        comp_hay = haystack.replace(" ", "")
        c_pref = r"(?<![A-Za-z0-9_])(?<!\d\.)" if comp_cand[0].isalnum() else ""
        c_suff = r"(?![A-Za-z0-9_]|\.[A-Za-z0-9])" if comp_cand[-1].isalnum() else ""
        return bool(re.search(c_pref + re.escape(comp_cand) + c_suff, comp_hay))
    return False


def _implied_unit_number(alt_norm: str, question_norm: str) -> str | None:
    """If alt is '<num> <unit>' and unit already appears in question, return '<num>'."""
    if not question_norm:
        return None
    m = _NUM_UNIT_RE.match(alt_norm)
    if not m:
        return None
    num, unit = m.group(1), m.group(2)
    unit_stem = unit.rstrip("s")
    if len(unit_stem) >= 2 and re.search(rf"\b{re.escape(unit_stem)}s?\b", question_norm):
        return num
    if unit == "%" and ("percent" in question_norm or "%" in question_norm):
        return num
    return None


def answer_matches(answer: str, required_tokens: Sequence[str], question: str = "") -> bool:
    """Return True iff answer contains all required tokens without negation-echo failure."""
    if not answer or not answer.strip():
        return False

    norm = normalize_text(answer, strip_underscores=False)
    norm_no_italic = normalize_text(answer, strip_underscores=True)
    q_norm = normalize_text(question, strip_underscores=True) if question else ""

    # Reject answers asserting the requested fact is missing/not mentioned unless token expects negation
    expects_neg = any("not " in str(t).lower() or str(t).strip().lower() == "not" for t in required_tokens)
    if not expects_neg and _NEGATION_ECHO_RE.search(norm):
        return False

    for tok in required_tokens:
        alts = [a.strip() for a in str(tok).split("|") if a.strip()]
        if not alts:
            continue
        matched = False
        for alt in alts:
            t_norm = normalize_text(alt, strip_underscores=False)
            t_no_italic = normalize_text(alt, strip_underscores=True)
            if _boundary_match(t_norm, norm) or _boundary_match(t_no_italic, norm_no_italic):
                matched = True
                break
            implied_num = _implied_unit_number(t_norm, q_norm)
            if implied_num and (_boundary_match(implied_num, norm) or _boundary_match(implied_num, norm_no_italic)):
                matched = True
                break
        if not matched:
            return False
    return True
