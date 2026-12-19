#!/usr/bin/env python3
"""
Download official & well-known public Markdown test datasets into 01_public_standards/.
Run from repository root or any directory:
    python3 scripts/fetch_public_datasets.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "01_public_standards"

DATASETS: list[dict[str, str]] = [
    # 1. CommonMark 0.31.2 official spec
    {
        "filename": "commonmark-0.31.2-spec.json",
        "url": "https://spec.commonmark.org/0.31.2/spec.json",
        "source": "commonmark/commonmark-spec (0.31.2)",
        "category": "Standard Conformance",
    },
    # 2. GitHub Flavored Markdown (cmark-gfm) official spec, extensions, regressions, pathological tests
    {
        "filename": "cmark-gfm-spec.txt",
        "url": "https://raw.githubusercontent.com/github/cmark-gfm/master/test/spec.txt",
        "source": "github/cmark-gfm",
        "category": "GFM Standard Conformance",
    },
    {
        "filename": "cmark-gfm-extensions.txt",
        "url": "https://raw.githubusercontent.com/github/cmark-gfm/master/test/extensions.txt",
        "source": "github/cmark-gfm",
        "category": "GFM Extensions",
    },
    {
        "filename": "cmark-gfm-regression.txt",
        "url": "https://raw.githubusercontent.com/github/cmark-gfm/master/test/regression.txt",
        "source": "github/cmark-gfm",
        "category": "GFM Regressions",
    },
    {
        "filename": "cmark-gfm-pathological_tests.py",
        "url": "https://raw.githubusercontent.com/github/cmark-gfm/master/test/pathological_tests.py",
        "source": "github/cmark-gfm",
        "category": "Pathological / DoS Tests",
    },
    # 3. markdown-it official edge-case fixtures
    {
        "filename": "markdown-it-tables.txt",
        "url": "https://raw.githubusercontent.com/markdown-it/markdown-it/master/test/fixtures/markdown-it/tables.txt",
        "source": "markdown-it/markdown-it",
        "category": "Parser Edge Cases (Tables)",
    },
    {
        "filename": "markdown-it-strikethrough.txt",
        "url": "https://raw.githubusercontent.com/markdown-it/markdown-it/master/test/fixtures/markdown-it/strikethrough.txt",
        "source": "markdown-it/markdown-it",
        "category": "Parser Edge Cases (Strikethrough)",
    },
    {
        "filename": "markdown-it-commonmark_extras.txt",
        "url": "https://raw.githubusercontent.com/markdown-it/markdown-it/master/test/fixtures/markdown-it/commonmark_extras.txt",
        "source": "markdown-it/markdown-it",
        "category": "Parser Edge Cases (CommonMark Extras)",
    },
    {
        "filename": "markdown-it-smartquotes.txt",
        "url": "https://raw.githubusercontent.com/markdown-it/markdown-it/master/test/fixtures/markdown-it/smartquotes.txt",
        "source": "markdown-it/markdown-it",
        "category": "Typography / Smartquotes",
    },
    {
        "filename": "markdown-it-linkify.txt",
        "url": "https://raw.githubusercontent.com/markdown-it/markdown-it/master/test/fixtures/markdown-it/linkify.txt",
        "source": "markdown-it/markdown-it",
        "category": "Parser Edge Cases (Autolinks)",
    },
    {
        "filename": "markdown-it-normalize.txt",
        "url": "https://raw.githubusercontent.com/markdown-it/markdown-it/master/test/fixtures/markdown-it/normalize.txt",
        "source": "markdown-it/markdown-it",
        "category": "Parser Edge Cases (Normalization)",
    },
    # 4. CJK-friendly CommonMark extension testcases / spec
    {
        "filename": "cjk-friendly-specification.md",
        "url": "https://raw.githubusercontent.com/tats-u/markdown-cjk-friendly/main/specification.md",
        "source": "tats-u/markdown-cjk-friendly",
        "category": "CJK Emphasis Standard",
    },
    {
        "filename": "cjk-friendly-implementers-tips.md",
        "url": "https://raw.githubusercontent.com/tats-u/markdown-cjk-friendly/main/implementers-tips.md",
        "source": "tats-u/markdown-cjk-friendly",
        "category": "CJK Emphasis Matrix",
    },
    # 5. Classic community kitchen sinks & syntax guides
    {
        "filename": "mxstbr-TEST.md",
        "url": "https://raw.githubusercontent.com/mxstbr/markdown-test-file/master/TEST.md",
        "source": "mxstbr/markdown-test-file",
        "category": "Community Kitchen Sink",
    },
    {
        "filename": "adamschwartz-github-markdown-kitchen-sink.md",
        "url": "https://raw.githubusercontent.com/adamschwartz/github-markdown-kitchen-sink/master/README.md",
        "source": "adamschwartz/github-markdown-kitchen-sink",
        "category": "GitHub Kitchen Sink",
    },
    # 6. Security / XSS vectors
    {
        "filename": "cujanovic-Markdown-XSS-Payloads.txt",
        "url": "https://raw.githubusercontent.com/cujanovic/Markdown-XSS-Payloads/master/Markdown-XSS-Payloads.txt",
        "source": "cujanovic/Markdown-XSS-Payloads",
        "category": "XSS Security Vectors",
    },
]


def download(url: str, dest: Path) -> tuple[bool, str]:
    result = subprocess.run(
        [
            "curl",
            "-fsSL",
            "--max-time",
            "20",
            "-o",
            str(dest),
            url,
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        if dest.exists():
            dest.unlink()
        return False, result.stderr.strip() or f"curl exited {result.returncode}"
    size = dest.stat().st_size
    if size == 0:
        dest.unlink()
        return False, "empty file"
    return True, f"{size:,} bytes"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, str | int]] = []
    ok_count = 0
    fail_count = 0

    for item in DATASETS:
        dest = OUT_DIR / item["filename"]
        ok, info = download(item["url"], dest)
        if ok:
            ok_count += 1
            size = dest.stat().st_size
            print(f"[OK]   {item['filename']:48s} ({info})")
            manifest.append(
                {
                    "filename": item["filename"],
                    "source": item["source"],
                    "category": item["category"],
                    "url": item["url"],
                    "bytes": size,
                }
            )
        else:
            fail_count += 1
            print(f"[FAIL] {item['filename']:48s} -> {info}")

    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"\nDone: {ok_count} downloaded, {fail_count} failed.")
    return 0 if ok_count > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
