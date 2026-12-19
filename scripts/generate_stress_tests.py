#!/usr/bin/env python3
"""
Generate binary encoding edge cases, pathological parser stress tests
(derived from github/cmark-gfm pathological_tests.py), extreme layout overflow
tests, and large realistic Markdown benchmark documents.

Usage:
    python3 scripts/generate_stress_tests.py
    python3 scripts/generate_stress_tests.py --scale 5 --large-chapters 300
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
I18N_DIR = ROOT / "04_i18n_layout_and_realworld"
STRESS_DIR = ROOT / "05_stress_and_pathological"


def generate_encoding_file() -> Path:
    """Create a real UTF-8 BOM + CRLF + CR + NUL byte encoding edge-case document."""
    I18N_DIR.mkdir(parents=True, exist_ok=True)
    out = I18N_DIR / "15b_encoding_bom_crlf_nul.md"

    # Build raw bytes intentionally mixing UTF-8 BOM, CRLF, bare CR, LF, and NUL bytes.
    parts = [
        "# 15b - Encoding Edge Cases: UTF-8 BOM, CRLF/CR Line Endings & NUL Bytes\r\n",
        "\r\n",
        "> **测试重点**：本文件以真实的 UTF-8 BOM (`0xEF 0xBB 0xBF`) 开头，同时混用 Windows CRLF (`\\r\\n`)、老式 Mac CR (`\\r`)、Unix LF (`\\n`) 以及原始 NUL 字节 (`0x00`)。\r\n",
        "\r\n",
        "---\r\n",
        "\r\n",
        "## 1. UTF-8 BOM 检查\r\n",
        "\r\n",
        "如果顶部的一级标题 `# 15b - Encoding Edge Cases...` 没有渲染成 `<h1>`（而是显示了原始 `#` 号），说明解析器在词法分析前未正确剥离 UTF-8 BOM (`\\uFEFF`)！\r\n",
        "\r\n",
        "## 2. CRLF 与硬换行测试\r\n",
        "\r\n",
        "本行末尾有两个空格加 CRLF  \r\n",
        "这一行应当紧接硬换行 (`<br>`)。\r\n",
        "\r\n",
        "## 3. 裸 CR (`\\r`) 换行测试\r\n",
        "\r\n",
        "第一行使用裸 CR 结尾\r第二行紧跟在裸 CR 之后\r\r双裸 CR 之后应开启新段落。\n",
        "\n",
        "## 4. NUL 字节 (`\\x00`) 替换测试（CommonMark 2.3 安全规则）\n",
        "\n",
        "CommonMark 规范要求将输入中的 `U+0000` 替换为替代字符 `U+FFFD` (`\ufffd`)，且**绝对不能在此处截断文档**（C 语言字符串常见 Bug）。\n",
        "\n",
        "NUL 测试串：before_nul[\x00]middle_nul[\x00]after_nul\n",
        "\n",
        "> ✅ 如果你能看到这一行，说明解析器没有被上面的 `\\x00` 字节截断！\n",
    ]

    raw = b"\xef\xbb\xbf" + "".join(parts).encode("utf-8")
    out.write_bytes(raw)
    return out


def generate_pathological_file(scale: int = 1) -> Path:
    """Create pathological parser DoS / quadratic backtracking test document."""
    STRESS_DIR.mkdir(parents=True, exist_ok=True)
    out = STRESS_DIR / "18_pathological_parser_attacks.md"

    n = lambda base: max(10, int(base * scale))

    sections = [
        "# 18 - Pathological Parser Attacks (ReDoS & O(n²) Backtracking Suite)",
        "",
        f"> **测试重点**：改编自 GitHub 官方 `cmark-gfm/test/pathological_tests.py`（当前规模系数 `scale={scale}`）。",
        "> 线性时间 $O(n)$ 解析器通常能在 **< 50ms** 内打开本文档；存在指数回溯（ReDoS）或 $O(n^2)$ 边界扫描缺陷的正则解析器会出现明显卡顿、主线程假死甚至栈溢出。",
        "> 如需更强压测，可运行 `python3 scripts/generate_stress_tests.py --scale 10`。",
        "",
        "---",
        "",
        "## 1. Hard Link / Emphasis Classic Case",
        "",
        "**x [a*b**c*](d)",
        "",
        "## 2. Nested Strong + Emphasis (`*a **a ... a** a*`)",
        "",
        ("*a **a " * n(250)) + "CENTER" + (" a** a*" * n(250)),
        "",
        "## 3. Many Emphasis Closers with No Openers (`a_ ` repeated)",
        "",
        ("a_ " * n(2000)).strip(),
        "",
        "## 4. Many Emphasis Openers with No Closers (`_a ` repeated)",
        "",
        ("_a " * n(2000)).strip(),
        "",
        "## 5. Mismatched Openers and Closers (`*a_ ` repeated)",
        "",
        ("*a_ " * n(2000)).strip(),
        "",
        "## 6. Multiple-of-3 Rule Stress (`a**b` + `c* ` repeated)",
        "",
        "a**b" + ("c* " * n(2000)).strip(),
        "",
        "## 7. Many Link Openers / Closers without Match",
        "",
        "[a" * n(2000),
        "",
        "a]" * n(2000),
        "",
        "## 8. Repeated `[ (](` and `![[]()` Patterns",
        "",
        "[ (](" * n(1500),
        "",
        "![[]()" * n(800),
        "",
        "## 9. Unclosed Links (`[a](<b` and `[a](b`)",
        "",
        "[a](<b" * n(1500),
        "",
        "[a](b" * n(1500),
        "",
        "## 10. Nested Brackets (`[[[...a...]]]`) — Stack Depth Check",
        "",
        ("[" * n(500)) + "INNER" + ("]" * n(500)),
        "",
        "## 11. Increasing Backtick Staircase (`e` + `` ` `` * k)",
        "",
        "".join("e" + ("`" * i) for i in range(1, min(140, n(100)))),
        "",
        "## 12. Repeated Unclosed HTML Comments (`</<!--<!--...`)",
        "",
        "</" + ("<!--" * n(1500)),
        "",
        "## 13. Deeply Nested Blockquotes (80 levels)",
        "",
        ("> " * 80) + "Deeply nested blockquote leaf text (80 levels).",
        "",
        "## 14. Deeply Nested Lists (40 levels)",
        "",
        "".join(("  " * i) + f"- Level {i + 1}\n" for i in range(40)).rstrip(),
        "",
        "## 15. Autolink & Punctuation Backtracking Stress",
        "",
        "https://example.com/" + ("a_b-c." * n(200)) + "html " + ("www." * n(300)),
        "",
        "## 16. Pipe & Escaped Pipe Storm (Table Parser Stress)",
        "",
        "| " + " | ".join(f"c{i}" for i in range(20)) + " |",
        "| " + " | ".join("---" for _ in range(20)) + " |",
        *(
            "| " + " | ".join(f"v{r}_{c}\\|x" for c in range(20)) + " |"
            for r in range(n(40))
        ),
        "",
        "---",
        "",
        "> ✅ 如果本文档快速渲染完毕且页面滚动流畅，说明解析器具备良好的抗病态输入能力。",
        "",
    ]

    out.write_text("\n".join(sections), encoding="utf-8")
    return out


def generate_extreme_layout_file() -> Path:
    """Create CSS / UI layout overflow & deep visual nesting torture document."""
    STRESS_DIR.mkdir(parents=True, exist_ok=True)
    out = STRESS_DIR / "19_extreme_layout_overflow.md"

    long_token = "SuperLongUnbrokenIdentifier_" + ("ABCDEF0123456789" * 80) + "_END"
    long_url = "https://example.com/overflow/" + ("segment-" * 120) + "index.html?token=" + ("x" * 200)

    wide_cols = 40
    wide_header = "| " + " | ".join(f"Col_{i:02d}" for i in range(1, wide_cols + 1)) + " |"
    wide_sep = "| " + " | ".join("---:" if i % 2 == 0 else ":---" for i in range(1, wide_cols + 1)) + " |"
    wide_rows = [
        "| " + " | ".join(f"R{r}C{c}_data" for c in range(1, wide_cols + 1)) + " |"
        for r in range(1, 16)
    ]

    nested_list = "\n".join(
        ("  " * i) + f"- 第 {i + 1} 层嵌套列表：检查窄屏下内容是否被左缩进挤成单字竖排"
        for i in range(20)
    )

    nested_quote = "\n".join(
        ("> " * (i + 1)) + f"第 {i + 1} 层嵌套引用块文本"
        for i in range(20)
    )

    badge_svg = (
        "data:image/svg+xml;base64,"
        "PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI3NiIgaGVpZ2h0PSIyMCI+"
        "PHJlY3Qgd2lkdGg9Ijc2IiBoZWlnaHQ9IjIwIiByeD0iNCIgZmlsbD0iIzM3NDE1MSIvPjx0ZXh0IHg9IjM4IiB5PSIxNCIgZmlsbD0iI2ZmZiIgZm9udC1zaXplPSIxMCIgdGV4dC1hbmNob3I9Im1pZGRsZSI+QmFkZ2U8L3RleHQ+PC9zdmc+"
    )
    badge_wall = " ".join(f"![b{i}]({badge_svg})" for i in range(1, 61))
    math_wall = "、".join(f"$x_{{{i}}}^{{2}} + y_{{{i}}}$" for i in range(1, 41))

    tall_code_lines = "\n".join(
        f"const line_{i:03d} = 'code block scroll & syntax highlighter benchmark row {i}';"
        for i in range(1, 251)
    )

    content = "\n".join(
        [
            "# 19 - Extreme Layout Overflow & CSS Stress Test",
            "",
            "> **测试重点**：验证阅读器前端 CSS / 原生排版引擎面对极端长词、超宽表格、深层嵌套缩进、高密度徽章与超大代码块时，是否出现**整页横向滚动条溢出、文字截断重叠、列宽挤压为 0px 或严重掉帧**。",
            "",
            "---",
            "",
            "## 1. 超长无空格字符串与超长裸 URL（测试 `overflow-wrap` / `word-break`）",
            "",
            long_token,
            "",
            long_url,
            "",
            f"`{long_token[:400]}`",
            "",
            "## 2. 40 列超宽表格（必须由表格自身容器横向滚动，不得撑破页面）",
            "",
            wide_header,
            wide_sep,
            *wide_rows,
            "",
            "## 3. 20 层深度嵌套列表（检查缩进上限与可读性）",
            "",
            nested_list,
            "",
            "## 4. 20 层深度嵌套引用块（检查左边框堆积与内容区宽度）",
            "",
            nested_quote,
            "",
            "## 5. 高密度内联图片墙（60 个内联 SVG 徽章折行与基线对齐）",
            "",
            badge_wall,
            "",
            "## 6. 高密度行内公式串（40 个连续行内公式折行与行高检查）",
            "",
            math_wall,
            "",
            "## 7. 超高（250 行）+ 超宽（单行 600 字符）代码块",
            "",
            "```typescript",
            "// Single ultra-wide line: " + ("longIdentifierSegment_" * 28),
            tall_code_lines,
            "```",
            "",
        ]
    )

    out.write_text(content, encoding="utf-8")
    return out


def generate_large_document(chapters: int = 105) -> Path:
    """Create a realistic ~200KB+ multi-chapter technical document for rendering/scrolling perf."""
    STRESS_DIR.mkdir(parents=True, exist_ok=True)
    out = STRESS_DIR / "20_large_document_200kb.md"

    parts: list[str] = [
        "# 20 - Large Document Rendering & Scrolling Benchmark (~200KB)",
        "",
        f"> **测试重点**：包含 {chapters} 个真实结构章节，混合中英文段落、目录锚点、代码块、表格、公式、引用、任务列表与链接。",
        "> 用于评估：**首次打开解析耗时、DOM 内存占用、快速滚动帧率（60/120fps）、大纲树生成速度以及页内 Ctrl+F 搜索流畅度**。",
        "> 如需测试 1MB/5MB 超大文档，可运行：`python3 scripts/generate_stress_tests.py --large-chapters 400`。",
        "",
        "## Quick Navigation",
        "",
    ]

    for ch in range(1, chapters + 1):
        parts.append(f"- [Chapter {ch:02d}: 渲染子系统性能分析与模块测试](#chapter-{ch:02d}-渲染子系统性能分析与模块测试)")
    parts.append("")
    parts.append("---")
    parts.append("")

    for ch in range(1, chapters + 1):
        parts.extend(
            [
                f"## Chapter {ch:02d}: 渲染子系统性能分析与模块测试",
                "",
                f"在第 **{ch}** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_{ch}`、~~旧版本废弃特性~~ 以及 [参考文档 {ch}](https://example.com/docs/chapter-{ch})。",
                f"当单页价格从 ${ch}.00 增长到 ${ch + 10}.50 时，数学吞吐量仍需满足 $T_{{{ch}}} = \\frac{{N_{{{ch}}}}}{{\\Delta t}} \\ge 1000$ 节点/秒。",
                "",
                f"> [!NOTE]",
                f"> Chapter {ch} 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。",
                "",
                f"### {ch}.1 模块任务与配置清单",
                "",
                f"- [x] 完成第 {ch} 批 CommonMark 语法树缓存校验",
                f"- [x] 验证代码块词法高亮异步 Worker 调度（批次 #{ch}）",
                f"- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验",
                f"  - 嵌套子项 {ch}.a：测试段落与列表之间的垂直外边距一致性",
                f"  - 嵌套子项 {ch}.b：测试长路径 `/workspace/modules/renderer/chunk_{ch:03d}/pipeline.ts`",
                "",
                f"### {ch}.2 指标对照表",
                "",
                "| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |",
                "| :--- | ---: | ---: | ---: | :--- |",
                f"| Parse Time (ch.{ch}) | {12 + (ch % 9)}.4 ms | {3 + (ch % 4)}.1 ms | +{(ch % 5 + 2) * 15}% | 线性扫描 |",
                f"| Layout Paint (ch.{ch}) | {18 + (ch % 11)}.0 ms | {5 + (ch % 5)}.2 ms | +{(ch % 4 + 3) * 12}% | 虚拟化/分块 |",
                f"| Memory Delta (ch.{ch}) | {4 + (ch % 6)}.5 MB | {1 + (ch % 3)}.2 MB | -62% | 节点复用 `a \\| b` |",
                "",
                f"### {ch}.3 代码样例（TypeScript）",
                "",
                "```typescript",
                f"export function benchmarkChapter{ch:02d}(nodes: number): {{ elapsedMs: number; throughput: number }} {{",
                f"  const start = performance.now();",
                f"  let checksum = {ch};",
                f"  for (let i = 0; i < nodes; i++) {{",
                f"    checksum = (checksum * 31 + i) >>> 0;",
                f"  }}",
                f"  const elapsedMs = Math.max(0.01, performance.now() - start);",
                f"  return {{ elapsedMs, throughput: Math.round(nodes / elapsedMs) }};",
                "}",
                "```",
                "",
                "$$",
                f"E_{{{ch}}}(x) = \\sum_{{k=1}}^{{{(ch % 8) + 2}}} \\frac{{x^k}}{{k!}} + \\mathcal{{O}}(x^{{{(ch % 8) + 3}}})",
                "$$",
                "",
                "---",
                "",
            ]
        )

    out.write_text("\n".join(parts), encoding="utf-8")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Markdown stress & encoding test files.")
    parser.add_argument("--scale", type=int, default=1, help="Multiplier for pathological attack repetitions (default: 1)")
    parser.add_argument("--large-chapters", type=int, default=105, help="Chapter count for large document (default: 105, ~205KB)")
    args = parser.parse_args()

    f_enc = generate_encoding_file()
    f_path = generate_pathological_file(scale=args.scale)
    f_lay = generate_extreme_layout_file()
    f_lrg = generate_large_document(chapters=args.large_chapters)

    for f in (f_enc, f_path, f_lay, f_lrg):
        print(f"[GENERATED] {f.relative_to(ROOT)} ({f.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
