#!/usr/bin/env python3
"""把各模組的核心章節彙編成 BOOK.md。

用法：
    python3 scripts/build_book.py

規則：
- 只讀取 PARTS 列出的檔案，順序即書的順序。
- 移除 SKILL.md 的 YAML frontmatter。
- 把相對連結改寫成「從儲存庫根目錄起算」的路徑，避免在 BOOK.md 內失效。
- 不修改任何來源檔案。
"""

from __future__ import annotations

import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PARTS = [
    ("整合導讀與路由", "ROUTER.md"),
    ("四階分析：實用指南", "01_four_step_analysis/guide.md"),
    ("四階分析：技能規則", "01_four_step_analysis/skill/SKILL.md"),
    ("遞迴分析引擎", "02_recursive_engine/SKILL.md"),
    ("想清楚分析：技能規則", "03_xiang_qing_chu/SKILL.md"),
    ("想清楚分析：輸出規格", "03_xiang_qing_chu/references/output-spec.md"),
    ("決策案例庫", "04_decision_cases/README.md"),
    ("費米估算", "05_fermi_practice/README.md"),
]

FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def strip_frontmatter(text: str) -> str:
    return FRONTMATTER.sub("", text, count=1)


def rewrite_links(text: str, source_dir: str) -> str:
    def repl(match: re.Match[str]) -> str:
        target = match.group(1)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return match.group(0)
        path, _, anchor = target.partition("#")
        if not path:
            return match.group(0)
        resolved = posixpath.normpath(posixpath.join(source_dir, path))
        suffix = f"#{anchor}" if anchor else ""
        return f"]({resolved}{suffix})"

    return LINK.sub(repl, text)


def main() -> None:
    chunks: list[str] = [
        "# 思考框架整合版",
        "",
        "> 本文件由 `scripts/build_book.py` 自動彙編，請勿直接編輯。",
        "> 修改內容請回到各模組原始檔案，再重新執行腳本。",
        "",
        "## 目錄",
        "",
    ]

    for index, (title, rel) in enumerate(PARTS, start=1):
        chunks.append(f"{index}. {title}")

    chunks.append("")

    for index, (title, rel) in enumerate(PARTS, start=1):
        source = ROOT / rel
        if not source.exists():
            raise SystemExit(f"找不到來源檔案：{rel}")
        body = strip_frontmatter(source.read_text(encoding="utf-8"))
        body = rewrite_links(body, posixpath.dirname(rel))
        chunks.append("---")
        chunks.append("")
        chunks.append(f"# 第 {index} 部　{title}")
        chunks.append("")
        chunks.append(f"*來源：`{rel}`*")
        chunks.append("")
        chunks.append(body.strip())
        chunks.append("")

    output = ROOT / "BOOK.md"
    output.write_text("\n".join(chunks).rstrip() + "\n", encoding="utf-8")
    print(f"已產生 {output.relative_to(ROOT)}（{len(PARTS)} 部，{output.stat().st_size:,} bytes）")


if __name__ == "__main__":
    main()
