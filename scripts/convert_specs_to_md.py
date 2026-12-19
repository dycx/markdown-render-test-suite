#!/usr/bin/env python3
"""
Convert machine-readable Markdown test suites (CommonMark spec.json,
cmark-gfm extensions/regressions, markdown-it fixtures) into directly
openable visual .md test documents in 01_public_standards/rendered_docs/.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STD_DIR = ROOT / "01_public_standards"
OUT_DIR = STD_DIR / "rendered_docs"
ISO_DIR = OUT_DIR / "isolated_spec_cases"

# Raw HTML tags or patterns that could swallow or corrupt subsequent examples
# when multiple spec examples are concatenated into a single .md file.
DANGEROUS_INLINE_CONCAT_RE = re.compile(
    r"<\s*/?\s*(script|style|textarea|xmp|plaintext|iframe|noembed|noframes|title|pre|div|table|tbody|thead|tr|td|th|details|summary|svg|math)\b|<!--|<\?|<!\[CDATA\[",
    re.IGNORECASE,
)


def safe_fence(text: str, lang: str = "") -> str:
    """Wrap text in a fenced code block longer than any backtick run inside text."""
    runs = re.findall(r"`+", text)
    max_ticks = max((len(r) for r in runs), default=0)
    fence = "`" * max(3, max_ticks + 1)
    body = text if text.endswith("\n") else text + "\n"
    return f"{fence}{lang}\n{body}{fence}\n"


def has_unclosed_fence(md: str) -> bool:
    """Detect fenced code blocks that are opened without a matching closing fence."""
    in_fence_char: str | None = None
    in_fence_len = 0
    for line in md.splitlines():
        m = re.match(r"^[ ]{0,3}(`{3,}|~{3,})(.*)$", line)
        if m:
            seq, rest = m.group(1), m.group(2)
            ch = seq[0]
            if in_fence_char is None:
                # Backtick info string cannot contain backticks
                if ch == "`" and "`" in rest:
                    continue
                in_fence_char = ch
                in_fence_len = len(seq)
            elif ch == in_fence_char and len(seq) >= in_fence_len and rest.strip() == "":
                in_fence_char = None
                in_fence_len = 0
    return in_fence_char is not None


def needs_isolation(md: str, section: str = "") -> str | None:
    """Return reason string if concatenating this snippet directly would corrupt later sections."""
    if has_unclosed_fence(md):
        return "unclosed fenced code block"
    if DANGEROUS_INLINE_CONCAT_RE.search(md):
        return "raw HTML block/comment/script tag"
    if "\x00" in md:
        return "NUL byte"
    if section.lower() in {"link reference definitions", "html blocks", "raw html"}:
        return f"section '{section}' (global ref/HTML side-effects)"
    # Also isolate standalone link reference definitions so they don't collide across examples
    if re.search(r"^[ ]{0,3}\[[^\]]+\]:", md, re.MULTILINE):
        return "contains link reference definition"
    return None


def convert_commonmark_json() -> dict[str, int]:
    spec_path = STD_DIR / "commonmark-0.31.2-spec.json"
    cases = json.loads(spec_path.read_text(encoding="utf-8"))

    by_section: dict[str, list[dict]] = defaultdict(list)
    section_order: list[str] = []
    for c in cases:
        sec = c["section"]
        if sec not in by_section:
            section_order.append(sec)
        by_section[sec].append(c)

    ISO_DIR.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [
        "# CommonMark 0.31.2 Visual Conformance Test Suite (All 652 Examples)",
        "",
        "> 自动生成自官方 `commonmark-0.31.2-spec.json`。",
        "> 绝大多数用例直接内联实时渲染，可点击下方 `<details>` 查看原始 Markdown 输入与规范预期 HTML。",
        "> 少数包含未闭合围栏、全局引用定义或可能污染外层 DOM 的原始 HTML 用例，已自动隔离导出至 `isolated_spec_cases/` 目录，便于单独打开验证。",
        "",
        "## Table of Contents",
        "",
    ]

    for sec in section_order:
        slug = re.sub(r"[^a-z0-9\- ]", "", sec.lower()).replace(" ", "-")
        lines.append(f"- [{sec} ({len(by_section[sec])} cases)](#{slug})")
    lines.append("")

    live_count = 0
    isolated_count = 0

    for sec in section_order:
        lines.append(f"## {sec}")
        lines.append("")
        for c in by_section[sec]:
            ex_id = c["example"]
            md = c["markdown"]
            html = c["html"]
            reason = needs_isolation(md, sec)

            lines.append(f"### Example {ex_id}")
            lines.append("")
            if reason:
                isolated_count += 1
                iso_file = ISO_DIR / f"cm_{ex_id:03d}.md"
                iso_file.write_text(md, encoding="utf-8")
                lines.append(
                    f"> ⚠️ **Isolated case** ({reason}) — open standalone file: [`isolated_spec_cases/cm_{ex_id:03d}.md`](./isolated_spec_cases/cm_{ex_id:03d}.md)"
                )
                lines.append("")
            else:
                live_count += 1
                # Ensure blank line termination so Setext/lazy continuation cannot bleed out
                lines.append(md.rstrip("\n"))
                lines.append("")

            lines.append("<details>")
            lines.append(f"<summary>Example {ex_id} — Raw Markdown & Expected HTML</summary>")
            lines.append("")
            lines.append("**Input Markdown (tabs shown as `→` in note if present):**")
            lines.append("")
            lines.append(safe_fence(md, "markdown").rstrip("\n"))
            lines.append("")
            lines.append("**Expected HTML:**")
            lines.append("")
            lines.append(safe_fence(html, "html").rstrip("\n"))
            lines.append("")
            lines.append("</details>")
            lines.append("")
            lines.append("---")
            lines.append("")

    out_path = OUT_DIR / "commonmark-0.31.2-visual-suite.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return {"total": len(cases), "live": live_count, "isolated": isolated_count}


def parse_cmark_spec_txt(path: Path) -> list[dict[str, str]]:
    """Parse ```````````````````````````````` example ... . ... ```````````````````````````````` blocks."""
    text = path.read_text(encoding="utf-8")
    examples: list[dict[str, str]] = []
    current_heading = "General"
    lines = text.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.startswith("#"):
            current_heading = line.lstrip("#").strip()
            i += 1
            continue
        m = re.match(r"^`{32} example(.*)$", line)
        if m:
            flags = m.group(1).strip()
            i += 1
            md_lines: list[str] = []
            html_lines: list[str] = []
            in_html = False
            while i < n and not re.match(r"^`{32}$", lines[i]):
                if not in_html and lines[i] == ".":
                    in_html = True
                elif not in_html:
                    md_lines.append(lines[i].replace("→", "\t"))
                else:
                    html_lines.append(lines[i].replace("→", "\t"))
                i += 1
            examples.append(
                {
                    "section": current_heading,
                    "flags": flags,
                    "markdown": "\n".join(md_lines) + "\n",
                    "html": "\n".join(html_lines) + "\n",
                }
            )
        i += 1
    return examples


def convert_cmark_gfm() -> dict[str, int]:
    ext_cases = parse_cmark_spec_txt(STD_DIR / "cmark-gfm-extensions.txt")
    reg_cases = parse_cmark_spec_txt(STD_DIR / "cmark-gfm-regression.txt")
    # Extract GFM-specific sections from full cmark-gfm-spec.txt (those with extension flags)
    spec_cases = [
        c for c in parse_cmark_spec_txt(STD_DIR / "cmark-gfm-spec.txt")
        if c["flags"]
    ]

    all_groups = [
        ("GFM Spec Extension Cases (`cmark-gfm-spec.txt`)", spec_cases),
        ("GFM Extension Suite (`cmark-gfm-extensions.txt`)", ext_cases),
        ("GFM Production Regressions (`cmark-gfm-regression.txt`)", reg_cases),
    ]

    lines: list[str] = [
        "# GitHub Flavored Markdown (cmark-gfm) Extensions & Regressions Suite",
        "",
        "> 自动提取自 `github/cmark-gfm` 官方 `spec.txt`（扩展部分）、`extensions.txt` 与 `regression.txt`。",
        "> 覆盖表格、删除线、任务列表、扩展自动链接、TagFilter HTML 过滤、脚注以及真实线上回归 Bug。",
        "",
    ]

    total = 0
    for group_title, group_cases in all_groups:
        lines.append(f"## {group_title}")
        lines.append("")
        for idx, c in enumerate(group_cases, 1):
            total += 1
            flags_label = f" `{c['flags']}`" if c["flags"] else ""
            lines.append(f"### Case {idx} — {c['section']}{flags_label}")
            lines.append("")
            reason = needs_isolation(c["markdown"], c["section"])
            if reason:
                iso_file = ISO_DIR / f"gfm_{total:03d}.md"
                iso_file.write_text(c["markdown"], encoding="utf-8")
                lines.append(
                    f"> ⚠️ **Isolated case** ({reason}) — open standalone file: [`isolated_spec_cases/gfm_{total:03d}.md`](./isolated_spec_cases/gfm_{total:03d}.md)"
                )
                lines.append("")
            else:
                lines.append(c["markdown"].rstrip("\n"))
                lines.append("")

            lines.append("<details>")
            lines.append("<summary>Raw Markdown & Expected HTML</summary>")
            lines.append("")
            lines.append(safe_fence(c["markdown"], "markdown").rstrip("\n"))
            lines.append("")
            lines.append(safe_fence(c["html"], "html").rstrip("\n"))
            lines.append("")
            lines.append("</details>")
            lines.append("")
            lines.append("---")
            lines.append("")

    out_path = OUT_DIR / "cmark-gfm-extensions-and-regressions.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return {
        "spec_ext": len(spec_cases),
        "extensions": len(ext_cases),
        "regressions": len(reg_cases),
        "total": total,
    }


def parse_markdown_it_fixture(path: Path) -> list[dict[str, str]]:
    """Parse markdown-it-testgen `.` delimited fixture files."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    cases: list[dict[str, str]] = []
    i = 0
    n = len(lines)
    pending_desc: list[str] = []

    while i < n:
        if lines[i].strip() == ".":
            desc = " ".join(x.strip() for x in pending_desc if x.strip()) or f"Line {i + 1}"
            pending_desc = []
            i += 1
            md_lines: list[str] = []
            while i < n and lines[i].strip() != ".":
                md_lines.append(lines[i])
                i += 1
            i += 1  # skip middle '.'
            html_lines: list[str] = []
            while i < n and lines[i].strip() != ".":
                html_lines.append(lines[i])
                i += 1
            i += 1  # skip closing '.'
            cases.append(
                {
                    "title": desc,
                    "markdown": "\n".join(md_lines) + "\n",
                    "html": "\n".join(html_lines) + "\n",
                }
            )
        else:
            if lines[i].strip():
                pending_desc.append(lines[i])
            i += 1
    return cases


def convert_markdown_it() -> int:
    fixture_files = [
        ("Tables", "markdown-it-tables.txt"),
        ("Strikethrough", "markdown-it-strikethrough.txt"),
        ("CommonMark Extras", "markdown-it-commonmark_extras.txt"),
        ("SmartQuotes", "markdown-it-smartquotes.txt"),
        ("Linkify / Autolinks", "markdown-it-linkify.txt"),
        ("Normalization", "markdown-it-normalize.txt"),
    ]
    lines: list[str] = [
        "# markdown-it Official Edge-Case Fixtures",
        "",
        "> 自动转换自 `markdown-it/markdown-it` 的 `test/fixtures/markdown-it/` 用例集。",
        "",
    ]
    total = 0
    for label, fname in fixture_files:
        fpath = STD_DIR / fname
        if not fpath.exists():
            continue
        cases = parse_markdown_it_fixture(fpath)
        lines.append(f"## {label} ({len(cases)} cases)")
        lines.append("")
        for idx, c in enumerate(cases, 1):
            total += 1
            lines.append(f"### {label} #{idx}: {c['title']}")
            lines.append("")
            reason = needs_isolation(c["markdown"], label)
            if reason:
                iso_file = ISO_DIR / f"mdit_{total:03d}.md"
                iso_file.write_text(c["markdown"], encoding="utf-8")
                lines.append(
                    f"> ⚠️ **Isolated case** ({reason}) — open standalone file: [`isolated_spec_cases/mdit_{total:03d}.md`](./isolated_spec_cases/mdit_{total:03d}.md)"
                )
                lines.append("")
            else:
                lines.append(c["markdown"].rstrip("\n"))
                lines.append("")
            lines.append("<details>")
            lines.append("<summary>Raw Markdown & Expected HTML</summary>")
            lines.append("")
            lines.append(safe_fence(c["markdown"], "markdown").rstrip("\n"))
            lines.append("")
            lines.append(safe_fence(c["html"], "html").rstrip("\n"))
            lines.append("")
            lines.append("</details>")
            lines.append("")
            lines.append("---")
            lines.append("")

    out_path = OUT_DIR / "markdown-it-edge-fixtures.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return total


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ISO_DIR.mkdir(parents=True, exist_ok=True)

    cm_stats = convert_commonmark_json()
    gfm_stats = convert_cmark_gfm()
    mdit_total = convert_markdown_it()

    print(
        f"CommonMark 0.31.2: {cm_stats['total']} cases "
        f"({cm_stats['live']} inline live, {cm_stats['isolated']} isolated)"
    )
    print(
        f"cmark-gfm:         {gfm_stats['total']} cases "
        f"(spec_ext={gfm_stats['spec_ext']}, extensions={gfm_stats['extensions']}, regressions={gfm_stats['regressions']})"
    )
    print(f"markdown-it:       {mdit_total} cases")
    print(f"Total isolated standalone files: {len(list(ISO_DIR.glob('*.md')))}")


if __name__ == "__main__":
    main()
