#!/usr/bin/env python3
"""Deterministic checker for mechanical AI prose tells.

Uses Python 3 standard library only. Checks files or stdin for em dashes,
exclamation marks, curated high-precision AI cliches, formulaic contrast
parallelism, repeated paragraph openers, and uniform paragraph rhythm.

Exits 0 when zero hard flags (errors) exist; exits 1 when hard flags exist.
"""

from __future__ import annotations

import argparse
import bisect
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    col: int
    severity: str  # "error" or "warning"
    rule: str
    message: str


@dataclass(frozen=True)
class Paragraph:
    start_line: int
    end_line: int
    text: str
    word_count: int
    first_word: str
    group_id: int


# Curated high-precision single words and word families.
# Intentionally avoids ordinary English words that cause noisy false positives.
CLICHE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("delve", re.compile(r"\bdelv(?:e|es|ed|ing)\b", re.IGNORECASE)),
    ("tapestry", re.compile(r"\btapestr(?:y|ies)\b", re.IGNORECASE)),
    ("testament", re.compile(r"\btestaments?\b", re.IGNORECASE)),
    ("paramount", re.compile(r"\bparamount\b", re.IGNORECASE)),
    ("holistic", re.compile(r"\bholistic(?:ally)?\b", re.IGNORECASE)),
    ("utilize", re.compile(r"\butili[sz](?:e|es|ed|ing)\b", re.IGNORECASE)),
    ("seamlessly", re.compile(r"\bseamless(?:ly)?\b", re.IGNORECASE)),
    ("robust", re.compile(r"\brobust(?:ly)?\b", re.IGNORECASE)),
    ("comprehensive", re.compile(r"\bcomprehensive(?:ly)?\b", re.IGNORECASE)),
    ("transformative", re.compile(r"\btransformative\b", re.IGNORECASE)),
    ("pivotal", re.compile(r"\bpivotal\b", re.IGNORECASE)),
    ("realm", re.compile(r"\brealms?\b", re.IGNORECASE)),
    ("nuanced", re.compile(r"\bnuanced\b", re.IGNORECASE)),
    ("moreover", re.compile(r"\bmoreover\b", re.IGNORECASE)),
    ("furthermore", re.compile(r"\bfurthermore\b", re.IGNORECASE)),
    ("additionally", re.compile(r"\badditionally\b", re.IGNORECASE)),
    ("game-changer", re.compile(r"\bgame[\s-]chang(?:er|ers|ing)\b", re.IGNORECASE)),
    ("unlock", re.compile(r"\bunlock(?:s|ed|ing)?\b", re.IGNORECASE)),
    ("elevate", re.compile(r"\belevat(?:e|es|ed|ing)\b", re.IGNORECASE)),
    ("foster", re.compile(r"\bfoster(?:s|ed|ing)?\b", re.IGNORECASE)),
    (
        "it's worth noting",
        re.compile(r"\bit(?:'|’|\s+i)s\s+worth\s+noting\b|\bworth\s+noting\s+that\b", re.IGNORECASE),
    ),
    (
        "it is important to note",
        re.compile(
            r"\bit(?:'|’|\s+i)s\s+important\s+to\s+note\b|\bimportant\s+to\s+note\s+that\b",
            re.IGNORECASE,
        ),
    ),
    ("in conclusion", re.compile(r"\bin\s+conclusion\b", re.IGNORECASE)),
    ("in today's", re.compile(r"\bin\s+today['’]s\b", re.IGNORECASE)),
    ("at its core", re.compile(r"\bat\s+its\s+core\b", re.IGNORECASE)),
    (
        "dive into",
        re.compile(r"\b(?:dive|dives|dived|dove|diving)\s+into\b", re.IGNORECASE),
    ),
    ("needless to say", re.compile(r"\bneedless\s+to\s+say\b", re.IGNORECASE)),
    ("that being said", re.compile(r"\bthat\s+being\s+said\b", re.IGNORECASE)),
    ("when it comes to", re.compile(r"\bwhen\s+it\s+comes\s+to\b", re.IGNORECASE)),
    ("it goes without saying", re.compile(r"\bit\s+goes\s+without\s+saying\b", re.IGNORECASE)),
)

LEVERAGE_INFLECTED_RE = re.compile(r"\bleverag(?:es|ed|ing)\b", re.IGNORECASE)
LEVERAGE_BARE_RE = re.compile(r"\bleverage\b", re.IGNORECASE)

LEVERAGE_NOUN_PRECEDERS = frozenset(
    {
        "financial",
        "operating",
        "negotiating",
        "bargaining",
        "political",
        "economic",
        "market",
        "corporate",
        "debt",
        "equity",
        "mechanical",
        "high",
        "low",
        "more",
        "less",
        "little",
        "much",
        "no",
        "any",
        "enough",
        "sufficient",
        "extra",
        "additional",
        "real",
        "significant",
        "have",
        "has",
        "had",
        "having",
        "gain",
        "gains",
        "gained",
        "gaining",
        "lose",
        "loses",
        "lost",
        "losing",
        "give",
        "gives",
        "gave",
        "given",
        "with",
        "without",
        "of",
        "for",
        "the",
        "a",
        "an",
        "this",
        "that",
        "my",
        "our",
        "your",
        "his",
        "her",
        "its",
        "their",
    }
)

LEVERAGE_VERB_PRECEDERS = frozenset(
    {
        "to",
        "can",
        "could",
        "will",
        "would",
        "should",
        "must",
        "may",
        "might",
        "shall",
        "do",
        "does",
        "did",
        "i",
        "we",
        "you",
        "they",
        "also",
        "then",
        "better",
        "fully",
        "effectively",
        "directly",
        "easily",
        "simply",
    }
)

LEVERAGE_NON_OBJECT_FOLLOWERS = frozenset(
    {
        "over",
        "against",
        "in",
        "on",
        "at",
        "to",
        "for",
        "of",
        "with",
        "from",
        "by",
        "is",
        "are",
        "was",
        "were",
        "ratio",
        "ratios",
        "point",
        "points",
        "limit",
        "limits",
        "and",
        "or",
        "but",
    }
)

EM_DASH_RE = re.compile(r"\u2014")
SPACED_DOUBLE_HYPHEN_RE = re.compile(r"(?<=\S)[ \t]+(?<!-)(--)(?!-)(?=[ \t\n]|$)")
EXCLAMATION_RE = re.compile(r"!")

CONTRAST_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "not just ..., but ...",
        re.compile(
            r"\bnot\s+(?:just|merely)\b[^.!?\n]*(?:\n(?!\n)[^.!?\n]*){0,2}?,\s*but\b"
            r"|\bnot\s+(?:just|merely)\b[^.!?\n,;]{1,80}\s+but\b",
            re.IGNORECASE,
        ),
    ),
    (
        "not about ..., it's about ...",
        re.compile(
            r"\bnot\s+about\b[^.!?\n]*(?:\n(?!\n)[^.!?\n]*){0,2}?[,;]\s*"
            r"(?:(?:it['’]s|it\s+is|this\s+is|that['’]s|that\s+is)(?:\s+about)?|but\s+about)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "it's not ..., it's ...",
        re.compile(
            r"\b(?:it['’]s|it\s+is|this\s+is|that['’]s|that\s+is)\s+not\b"
            r"[^.!?\n]*(?:\n(?!\n)[^.!?\n]*){0,2}?[,;]\s*"
            r"(?:it['’]s|it\s+is|this\s+is|that['’]s|that\s+is)\b",
            re.IGNORECASE,
        ),
    ),
)

FENCE_OPEN_RE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{2,}:?\s*\|)+\s*:?-{2,}:?\s*\|?\s*$")
HEADING_RE = re.compile(r"^[ \t]{0,3}#{1,6}(?:[ \t]|$)")
SETEXT_UNDERLINE_RE = re.compile(r"^[ \t]{0,3}(?:=+|-+)[ \t]*$")
THEMATIC_BREAK_RE = re.compile(r"^[ \t]{0,3}(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,}|(?:_[ \t]*){3,})$")
LIST_ITEM_RE = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+")
BLOCKQUOTE_RE = re.compile(r"^[ \t]*>")
HTML_LINE_RE = re.compile(r"^[ \t]*</?[A-Za-z!]")
TABLE_ROW_RE = re.compile(r"^[ \t]*\|")

HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
GFM_ALERT_RE = re.compile(r"\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]")
MD_IMAGE_BANG_RE = re.compile(r"!(?=\[[^\n\]]*\](?:\([^)\n]+\)|\[[^\n\]]*\]))")
MD_LINK_DEST_RE = re.compile(r"\](\([^)\n]+\))")
BARE_URL_RE = re.compile(r"\b(?:https?|file|mailto):[^\s<>\"')\]\}]+", re.IGNORECASE)
DOUBLE_QUOTE_RE = re.compile(r'"(?:\\.|[^"\\\n]|\n(?!\n))*"')
CURLY_QUOTE_RE = re.compile(r"“(?:[^”\n]|\n(?!\n))*”")


def _mask_span(chars: list[str], start: int, end: int) -> None:
    for idx in range(start, end):
        if chars[idx] != "\n":
            chars[idx] = " "


def _mask_inline_code(chars: list[str]) -> None:
    text = "".join(chars)
    n = len(text)
    i = 0
    while i < n:
        if text[i] != "`":
            i += 1
            continue
        start = i
        while i < n and text[i] == "`":
            i += 1
        ticks = i - start
        # Search for matching run of exact length `ticks`, stopping at blank line.
        j = i
        found_end = -1
        while j < n:
            if text[j] == "\n" and j + 1 < n and text[j + 1] == "\n":
                break
            if text[j] == "`":
                close_start = j
                while j < n and text[j] == "`":
                    j += 1
                if j - close_start == ticks:
                    found_end = j
                    break
            else:
                j += 1
        if found_end != -1:
            _mask_span(chars, start, found_end)
            i = found_end


def mask_for_lexical_checks(text: str) -> str:
    """Replace code blocks, inline code, URLs, and quoted strings with spaces.

    Preserves exact string length and newline positions so line:col offsets
    match the original input.
    """
    chars = list(text)

    # 1. Mask fenced code blocks and markdown table separator lines.
    in_fence: tuple[str, int] | None = None
    offset = 0
    for line in text.splitlines(keepends=True):
        line_no_nl = line.rstrip("\n")
        line_end = offset + len(line)
        if in_fence is not None:
            fence_char, fence_len = in_fence
            _mask_span(chars, offset, line_end)
            close_match = re.match(
                rf"^[ \t]{{0,3}}{re.escape(fence_char)}{{{fence_len},}}[ \t]*$",
                line_no_nl,
            )
            if close_match:
                in_fence = None
        else:
            open_match = FENCE_OPEN_RE.match(line_no_nl)
            if open_match:
                marker, rest = open_match.group(1), open_match.group(2)
                if not (marker[0] == "`" and "`" in rest):
                    in_fence = (marker[0], len(marker))
                    _mask_span(chars, offset, line_end)
            elif TABLE_SEP_RE.match(line_no_nl):
                _mask_span(chars, offset, line_end)
        offset = line_end

    # 2. Mask HTML comments.
    current = "".join(chars)
    for match in HTML_COMMENT_RE.finditer(current):
        _mask_span(chars, match.start(), match.end())

    # 3. Mask inline code spans.
    _mask_inline_code(chars)

    # 4. Mask GFM callout tags, image syntax `!`, link destinations, and URLs.
    current = "".join(chars)
    for pattern in (GFM_ALERT_RE, MD_IMAGE_BANG_RE, BARE_URL_RE):
        for match in pattern.finditer(current):
            _mask_span(chars, match.start(), match.end())
    for match in MD_LINK_DEST_RE.finditer(current):
        _mask_span(chars, match.start(1), match.end(1))

    # 5. Mask double-quoted strings (straight and curly) so direct quotes pass.
    current = "".join(chars)
    for pattern in (DOUBLE_QUOTE_RE, CURLY_QUOTE_RE):
        for match in pattern.finditer(current):
            _mask_span(chars, match.start(), match.end())

    return "".join(chars)


def _build_line_starts(text: str) -> list[int]:
    starts = [0]
    for idx, ch in enumerate(text):
        if ch == "\n":
            starts.append(idx + 1)
    return starts


def _offset_to_line_col(line_starts: list[int], offset: int) -> tuple[int, int]:
    idx = bisect.bisect_right(line_starts, offset) - 1
    return idx + 1, offset - line_starts[idx] + 1


def _is_leverage_verb(text: str, start: int, end: int) -> bool:
    before = text[max(0, start - 40) : start]
    after = text[end : min(len(text), end + 40)]

    prev_match = re.search(r"([A-Za-z']+)([ \t]+)$", before)
    prev_word = prev_match.group(1).lower() if prev_match else ""

    if prev_word in LEVERAGE_NOUN_PRECEDERS:
        return False
    if prev_word in LEVERAGE_VERB_PRECEDERS:
        return True

    next_match = re.match(r"^[ \t]+([A-Za-z][A-Za-z0-9'-]*)", after)
    if not next_match:
        return False
    next_word = next_match.group(1).lower()
    if next_word in LEVERAGE_NON_OBJECT_FOLLOWERS:
        return False
    return True


def _strip_md_for_word_count(text: str) -> str:
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    cleaned = re.sub(r"[*_`~]", "", cleaned)
    return cleaned


def _count_words(text: str) -> int:
    cleaned = _strip_md_for_word_count(text)
    return sum(1 for tok in cleaned.split() if any(ch.isalnum() for ch in tok))


def _first_word(text: str) -> str:
    cleaned = _strip_md_for_word_count(text).lstrip(" \t\"'“‘([{-")
    match = re.match(r"[A-Za-z0-9']+", cleaned)
    return match.group(0).lower() if match else ""


def extract_prose_paragraphs(text: str) -> list[Paragraph]:
    """Extract prose paragraphs outside frontmatter, code fences, lists, headings, and tables."""
    lines = text.splitlines()
    n = len(lines)
    start_idx = 0

    # Skip leading YAML frontmatter.
    if n >= 2 and lines[0].strip() == "---":
        for idx in range(1, n):
            if lines[idx].strip() in ("---", "..."):
                start_idx = idx + 1
                break

    paragraphs: list[Paragraph] = []
    in_fence: tuple[str, int] | None = None
    in_list = False
    group_id = 0
    buf: list[str] = []
    buf_start = 0

    def flush_buf(end_line: int) -> None:
        nonlocal buf, buf_start
        if not buf:
            return
        para_text = " ".join(part.strip() for part in buf)
        wc = _count_words(para_text)
        fw = _first_word(para_text)
        if wc > 0:
            paragraphs.append(
                Paragraph(
                    start_line=buf_start,
                    end_line=end_line,
                    text=para_text,
                    word_count=wc,
                    first_word=fw,
                    group_id=group_id,
                )
            )
        buf = []
        buf_start = 0

    idx = start_idx
    while idx < n:
        line = lines[idx]
        line_no = idx + 1
        stripped = line.strip()

        if in_fence is not None:
            fence_char, fence_len = in_fence
            if re.match(rf"^[ \t]{{0,3}}{re.escape(fence_char)}{{{fence_len},}}[ \t]*$", line):
                in_fence = None
            idx += 1
            continue

        open_match = FENCE_OPEN_RE.match(line)
        if open_match:
            marker, rest = open_match.group(1), open_match.group(2)
            if not (marker[0] == "`" and "`" in rest):
                flush_buf(line_no - 1)
                group_id += 1
                in_fence = (marker[0], len(marker))
                in_list = False
                idx += 1
                continue

        if not stripped:
            flush_buf(line_no - 1)
            in_list = False
            idx += 1
            continue

        # Setext heading check: current line followed by === or --- underline.
        if (
            not buf
            and idx + 1 < n
            and SETEXT_UNDERLINE_RE.match(lines[idx + 1])
            and not LIST_ITEM_RE.match(line)
        ):
            group_id += 1
            in_list = False
            idx += 2
            continue

        if (
            HEADING_RE.match(line)
            or THEMATIC_BREAK_RE.match(line)
            or BLOCKQUOTE_RE.match(line)
            or TABLE_ROW_RE.match(line)
            or TABLE_SEP_RE.match(line)
            or HTML_LINE_RE.match(line)
        ):
            flush_buf(line_no - 1)
            group_id += 1
            in_list = False
            idx += 1
            continue

        if LIST_ITEM_RE.match(line):
            flush_buf(line_no - 1)
            group_id += 1
            in_list = True
            idx += 1
            continue

        if in_list and re.match(r"^[ \t]{2,}", line):
            idx += 1
            continue

        in_list = False
        if not buf:
            buf_start = line_no
        buf.append(line)
        idx += 1

    flush_buf(n)
    return paragraphs


def _sentence_word_counts(paragraphs: list[Paragraph]) -> list[int]:
    counts: list[int] = []
    for para in paragraphs:
        cleaned = _strip_md_for_word_count(para.text)
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“'(\[])", cleaned)
        for part in parts:
            wc = _count_words(part)
            if wc > 0:
                counts.append(wc)
    return counts


def _is_within_spread(word_counts: list[int], tolerance: float = 0.10) -> bool:
    if not word_counts:
        return False
    mean = sum(word_counts) / len(word_counts)
    if mean == 0:
        return False
    low = mean * (1.0 - tolerance)
    high = mean * (1.0 + tolerance)
    return all(low <= wc <= high for wc in word_counts)


def _check_uniform_rhythm(path: str, paragraphs: list[Paragraph]) -> list[Finding]:
    long_indexed = [(i, p) for i, p in enumerate(paragraphs) if p.word_count > 30]
    if len(long_indexed) < 4:
        return []

    all_counts = [p.word_count for _, p in long_indexed]
    if _is_within_spread(all_counts, tolerance=0.10):
        mean = sum(all_counts) / len(all_counts)
        first = long_indexed[0][1]
        return [
            Finding(
                path=path,
                line=first.start_line,
                col=1,
                severity="warning",
                rule="uniform_paragraph_length",
                message=(
                    f"{len(all_counts)} prose paragraphs (>30 words) have nearly identical "
                    f"length ({min(all_counts)}-{max(all_counts)} words, mean {mean:.1f}, "
                    f"within +/-10%)"
                ),
            )
        ]

    # Otherwise check contiguous blocks of >=4 prose paragraphs >30 words.
    findings: list[Finding] = []
    i = 0
    while i <= len(long_indexed) - 4:
        # Must be consecutive in the prose paragraph list.
        run = [long_indexed[i]]
        j = i + 1
        while j < len(long_indexed) and long_indexed[j][0] == run[-1][0] + 1:
            run.append(long_indexed[j])
            j += 1

        if len(run) >= 4:
            # Find longest sub-window of length >= 4 within +/-10%.
            k = 0
            while k <= len(run) - 4:
                best_end = -1
                for end in range(len(run), k + 3, -1):
                    window_counts = [p.word_count for _, p in run[k:end]]
                    if _is_within_spread(window_counts, tolerance=0.10):
                        best_end = end
                        break
                if best_end != -1:
                    window = run[k:best_end]
                    wcs = [p.word_count for _, p in window]
                    mean = sum(wcs) / len(wcs)
                    findings.append(
                        Finding(
                            path=path,
                            line=window[0][1].start_line,
                            col=1,
                            severity="warning",
                            rule="uniform_paragraph_length",
                            message=(
                                f"{len(wcs)} consecutive prose paragraphs (>30 words) have "
                                f"nearly identical length ({min(wcs)}-{max(wcs)} words, "
                                f"mean {mean:.1f}, within +/-10%)"
                            ),
                        )
                    )
                    k = best_end
                else:
                    k += 1
        i = j
    return findings


def _summary_stats(values: list[int]) -> dict[str, float | int]:
    if not values:
        return {"min": 0, "mean": 0.0, "max": 0}
    return {
        "min": min(values),
        "mean": round(sum(values) / len(values), 1),
        "max": max(values),
    }


def check_text(text: str, path: str = "<stdin>") -> dict[str, object]:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    masked = mask_for_lexical_checks(normalized)
    line_starts = _build_line_starts(normalized)

    errors: list[Finding] = []
    warnings: list[Finding] = []

    # Rule a: em dashes and spaced double-hyphens.
    for match in EM_DASH_RE.finditer(masked):
        line, col = _offset_to_line_col(line_starts, match.start())
        errors.append(
            Finding(path, line, col, "error", "em_dash", "em dash (—) in prose")
        )
    for match in SPACED_DOUBLE_HYPHEN_RE.finditer(masked):
        line, col = _offset_to_line_col(line_starts, match.start(1))
        errors.append(
            Finding(
                path,
                line,
                col,
                "error",
                "em_dash",
                "spaced double-hyphen (--) used as dash in prose",
            )
        )

    # Rule b: exclamation marks.
    for match in EXCLAMATION_RE.finditer(masked):
        line, col = _offset_to_line_col(line_starts, match.start())
        errors.append(
            Finding(path, line, col, "error", "exclamation", "exclamation mark (!) in prose")
        )

    # Rule c: curated high-precision cliches.
    for label, pattern in CLICHE_PATTERNS:
        for match in pattern.finditer(masked):
            line, col = _offset_to_line_col(line_starts, match.start())
            matched_text = " ".join(match.group(0).split())
            errors.append(
                Finding(
                    path,
                    line,
                    col,
                    "error",
                    "cliche",
                    f"AI cliche or filler ({label}): {matched_text!r}",
                )
            )

    for match in LEVERAGE_INFLECTED_RE.finditer(masked):
        line, col = _offset_to_line_col(line_starts, match.start())
        errors.append(
            Finding(
                path,
                line,
                col,
                "error",
                "cliche",
                f"AI cliche verb (leverage): {match.group(0)!r}",
            )
        )
    for match in LEVERAGE_BARE_RE.finditer(masked):
        if _is_leverage_verb(masked, match.start(), match.end()):
            line, col = _offset_to_line_col(line_starts, match.start())
            errors.append(
                Finding(
                    path,
                    line,
                    col,
                    "error",
                    "cliche",
                    f"AI cliche verb (leverage): {match.group(0)!r}",
                )
            )

    # Rule d: formulaic contrast parallelism.
    contrast_spans: list[tuple[int, int]] = []
    for label, pattern in CONTRAST_PATTERNS:
        for match in pattern.finditer(masked):
            if match.end() - match.start() > 220:
                continue
            if any(not (match.end() <= s or match.start() >= e) for s, e in contrast_spans):
                continue
            contrast_spans.append((match.start(), match.end()))
            line, col = _offset_to_line_col(line_starts, match.start())
            snippet = " ".join(match.group(0).split())
            errors.append(
                Finding(
                    path,
                    line,
                    col,
                    "error",
                    "contrast_parallelism",
                    f"formulaic contrast ({label}): {snippet!r}",
                )
            )

    # Rules e & f: prose paragraph structure and rhythm.
    paragraphs = extract_prose_paragraphs(normalized)

    # Rule e: 3+ consecutive prose paragraphs starting with the exact same first word.
    idx = 0
    while idx < len(paragraphs):
        run = [paragraphs[idx]]
        nxt = idx + 1
        while (
            nxt < len(paragraphs)
            and paragraphs[nxt].group_id == run[0].group_id
            and paragraphs[nxt].first_word
            and paragraphs[nxt].first_word == run[0].first_word
        ):
            run.append(paragraphs[nxt])
            nxt += 1
        if len(run) >= 3:
            line_list = ", ".join(str(p.start_line) for p in run)
            errors.append(
                Finding(
                    path,
                    run[2].start_line,
                    1,
                    "error",
                    "repeated_opener",
                    f"{len(run)} consecutive paragraphs start with {run[0].first_word!r} (lines {line_list})",
                )
            )
        idx = nxt

    # Rule f: rhythm stats and uniform-length warning.
    warnings.extend(_check_uniform_rhythm(path, paragraphs))

    errors.sort(key=lambda f: (f.line, f.col, f.rule))
    warnings.sort(key=lambda f: (f.line, f.col, f.rule))

    para_wcs = [p.word_count for p in paragraphs]
    sent_wcs = _sentence_word_counts(paragraphs)

    return {
        "path": path,
        "errors": [asdict(f) for f in errors],
        "warnings": [asdict(f) for f in warnings],
        "stats": {
            "prose_paragraphs": len(paragraphs),
            "paragraph_words": _summary_stats(para_wcs),
            "sentences": len(sent_wcs),
            "sentence_words": _summary_stats(sent_wcs),
        },
    }


def _format_text_report(results: list[dict[str, object]]) -> str:
    lines: list[str] = []
    for res in results:
        for item in res["errors"]:  # type: ignore[index]
            lines.append(
                f"{item['path']}:{item['line']}:{item['col']}: [error] {item['rule']}: {item['message']}"
            )
        for item in res["warnings"]:  # type: ignore[index]
            lines.append(
                f"{item['path']}:{item['line']}:{item['col']}: [warning] {item['rule']}: {item['message']}"
            )
        stats = res["stats"]  # type: ignore[index]
        pw = stats["paragraph_words"]  # type: ignore[index]
        sw = stats["sentence_words"]  # type: ignore[index]
        lines.append(
            f"Summary ({res['path']}): {len(res['errors'])} errors, {len(res['warnings'])} warnings | "  # type: ignore[arg-type]
            f"prose paragraphs: {stats['prose_paragraphs']} "
            f"(words min/mean/max: {pw['min']}/{pw['mean']}/{pw['max']}), "
            f"sentences: {stats['sentences']} "
            f"(words min/mean/max: {sw['min']}/{sw['mean']}/{sw['max']})"
        )
    return "\n".join(lines)


def _configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check prose files or stdin for mechanical AI writing tells."
    )
    parser.add_argument("files", nargs="*", help="Paths to text or markdown files.")
    parser.add_argument(
        "--stdin",
        action="store_true",
        help="Read input text from standard input.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    return parser.parse_args(list(argv) if argv is not None else None)


def main(argv: Iterable[str] | None = None) -> int:
    _configure_stdio()
    args = parse_args(argv)

    if not args.stdin and not args.files:
        sys.stderr.write("error: provide one or more file paths or --stdin\n")
        return 2

    results: list[dict[str, object]] = []
    if args.stdin:
        text = sys.stdin.read()
        results.append(check_text(text, path="<stdin>"))

    for raw_path in args.files:
        file_path = Path(raw_path)
        if not file_path.is_file():
            sys.stderr.write(f"error: file not found: {raw_path}\n")
            return 2
        text = file_path.read_text(encoding="utf-8-sig")
        results.append(check_text(text, path=str(raw_path)))

    total_errors = sum(len(r["errors"]) for r in results)  # type: ignore[arg-type]
    total_warnings = sum(len(r["warnings"]) for r in results)  # type: ignore[arg-type]

    if args.json:
        payload = {
            "files": results,
            "total_errors": total_errors,
            "total_warnings": total_warnings,
        }
        sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    else:
        sys.stdout.write(_format_text_report(results) + "\n")

    return 1 if total_errors > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
