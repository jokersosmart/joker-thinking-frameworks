#!/usr/bin/env python3
"""Validate a Markdown analysis against the 想清楚分析 output contract."""
from __future__ import annotations

import sys
from pathlib import Path

REQUIRED_GROUPS = {
    "problem_definition": [["真正問題", "問題定義", "真正要分析"], ["初始狀態"], ["目標狀態", "目標"]],
    "scale_inventory": [["使用的尺度", "尺度清單", "尺度"],],
    "topic_map": [["主題地圖"]],
    "comprehensive_analysis": [["全面分析"]],
    "four_bang": [["4! 分析"], ["Input data"], ["Input control"], ["Library"], ["Output"]],
    "recursive_analysis": [["4!×五何法", "4! ×五何法", "4! × 五何法"], ["Loop"], ["停止條件"]],
    "gu_li": [["固理分析"], ["選擇型"], ["混合型"]],
    "thinking_habits": [["思考習慣"]],
    "migration": [["遷移方案"], ["最小可逆實驗", "最小實驗", "小實驗"]],
    "evidence": [["明示"], ["推論"], ["待驗證"]],
}


def validate(path: Path) -> tuple[bool, list[str], list[str]]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []
    for group, term_groups in REQUIRED_GROUPS.items():
        missing = [" / ".join(options) for options in term_groups if not any(option in text for option in options)]
        if missing:
            errors.append(f"{group}: missing {'; '.join(missing)}")
    if "序列式" not in text and "平行式" not in text:
        errors.append("mode: missing 序列式／平行式 mode")
    if "替代解釋" not in text:
        warnings.append("No explicit alternative-explanation heading found")
    if "可移植" not in text:
        warnings.append("No explicit portability assessment found")
    if len(text) < 1500:
        warnings.append("Document is shorter than the recommended deep-analysis size")
    return not errors, errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_analysis.py <markdown-file>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2
    ok, errors, warnings = validate(path)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
    if warnings:
        for warning in warnings:
            print(f"WARNING: {warning}")
    if ok:
        print(f"PASS: {path}")
        return 0
    print(f"FAIL: {path}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
