#!/usr/bin/env python3
"""Validate the *structure* of a deep Markdown analysis, not its truth."""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Preserve the established field vocabulary; these checks now apply locally.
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

# output-spec.md, 必要章節. Deliberately recognize named sections, not words
# mentioned in arbitrary headings, links, paragraphs or a table of contents.
SECTIONS = {
    "problem_definition": ("分析任務與真正問題", "真正問題", "問題定義", "分析任務"),
    "scale_inventory": ("本次使用的尺度", "使用的尺度", "尺度清單", "尺度"),
    "topic_map": ("材料清理與主題地圖", "逐字稿主題地圖", "主題地圖"),
    "summary": ("一頁結論", "一頁總結"),
    "chapter_review": ("逐章整理", "逐段整理", "逐章／逐段整理", "逐章/逐段整理"),
    "comprehensive_analysis": ("全面分析",),
    "four_bang": ("4! 分析",),
    "recursive_analysis": ("4!×五何法遞迴", "4!×五何法遞迴分析", "4! × 五何法遞迴", "4!×五何法", "4! × 五何法", "4! ×五何法"),
    "gu_li": ("固理分析", "固理判斷"),
    "thinking_habits": ("思考習慣映射", "思考習慣"),
    "migration": ("遷移方案",),
    "evidence": ("待驗證事項與參考資料", "待驗證事項", "參考資料與待驗證事項"),
}
HEADER = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
NUMBERING = re.compile(r"^(?:第\s*)?(?:[一二三四五六七八九十百]+|\d+)(?:\s*部)?[、.．)）:：\s]+")
PLACEHOLDER = re.compile(r"\{\{[^{}\n]*\}\}")
INLINE_CODE = re.compile(r"`+[^`\n]*`+")
SOLE_LINK = re.compile(r"^!?\[[^\]\n]+\]\([^)\n]+\)$")
TABLE_RULE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
WAIVER = re.compile(r"^(?:本(?:章|節)\s*)?(?:不適用|資料不足)(?:[：:，,；;。\s（(]+)(.+)$")
EVIDENCE_TYPES = ("明示", "推論", "待驗證")


def visible_lines(text: str) -> list[str]:
    """Conservative ATX subset: ignore fenced code, comments and frontmatter.

    Quoted fences and indentation are handled conservatively; this is not a
    complete Markdown renderer. Quoted headings never introduce a section.
    """
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() in ("---", "...")), None)
        if end is not None:
            lines = lines[end + 1:]
    out = []
    fence: tuple[str, int] | None = None
    comment = False
    was_comment = False
    # Only parse comment delimiters outside code fences; delimiters inside a
    # comment cannot open a fence, and code cannot begin an HTML comment.
    for line in lines:
        if fence is None:
            parts = []
            remaining = line
            while remaining:
                if comment:
                    _, sep, remaining = remaining.partition("-->")
                    if not sep:
                        remaining = ""
                        break
                    comment = False
                else:
                    prefix, sep, remaining = remaining.partition("<!--")
                    parts.append(prefix)
                    if not sep:
                        break
                    comment = True
            # Check the *original* fence before stripping in-line comment
            # tokens; an opening fence may have literal info-string markup.
            original = re.sub(r"^(?: {0,3}>[ \t]?)+", "", line)
            raw_fence = FENCE.match(original)
            if raw_fence and not was_comment:
                fence = (raw_fence[1][0], len(raw_fence[1]))
                comment = False
                out.append("")
            else:
                line = "".join(parts)
                out.append("" if line.startswith(("    ", "\t")) else line)
        else:
            candidate = re.sub(r"^(?: {0,3}>[ \t]?)+", "", line)
            match = FENCE.match(candidate)
            if match and match[1][0] == fence[0] and len(match[1]) >= fence[1] and not match[2].strip():
                fence = None
            out.append("")
        was_comment = comment
    return out


def heading_key(title: str) -> str | None:
    title = NUMBERING.sub("", title.strip().strip("*_")).strip()
    # Normalizing whitespace supports the documented spelling variants.
    normalized = re.sub(r"\s+", "", title).replace("！", "!")
    for key, aliases in SECTIONS.items():
        for alias in aliases:
            token = re.sub(r"\s+", "", alias)
            if normalized == token or any(normalized.startswith(token + mark) for mark in ("：", ":", "（", "(", "—", "－", "-")):
                return key
    return None


def sections(lines: list[str]) -> tuple[dict[str, list[list[str]]], list[str]]:
    headings = [(i, len(m[1]), m[2], heading_key(m[2]))
                for i, line in enumerate(lines) if (m := HEADER.match(line))]
    recognized = [h for h in headings if h[3]]
    if not recognized:
        return {}, []
    level = min(h[1] for h in recognized)
    found: dict[str, list[list[str]]] = {}
    order = []
    current = None
    body: list[str] | None = None
    for line in lines:
        m = HEADER.match(line)
        if m and len(m[1]) <= level:
            key = heading_key(m[2]) if len(m[1]) == level else None
            if key:
                current = key
                body = [m[2]]
                found.setdefault(key, []).append(body)
                order.append(key)
            elif current == "recursive_analysis" and len(m[1]) == level and re.search(r"循環\s*Loop\b", m[2], re.I):
                assert body is not None
                body.append(line)
            else:
                current = None
                body = None
        elif body is not None:
            body.append(line)
    return found, order


# Generic field labels cannot themselves count as substantive data. This
# catches conventional empty scaffolds, not arbitrary invented prose.
LABELS = sorted(set(
    [alias for aliases in SECTIONS.values() for alias in aliases]
    + [word for groups in REQUIRED_GROUPS.values() for options in groups for word in options]
    + ["一段結論", "核心命題", "必要章節", "依據", "證據標記", "一般策略", "分析假設",
       "分析模式", "序列式", "平行式", "不適用", "資料不足", "原因", "理由", "待補", "待填", "N/A",
       "TODO", "TBD", "未填", "無", "略", "請填寫", "請補充", "標題", "內容", "說明", "填寫", "結論",
       "主題", "時間", "位置", "方法", "來源", "索引", "限制", "標記", "待驗證事項", "參考資料"],
), key=len, reverse=True)


def plain_content(line: str) -> str:
    text = PLACEHOLDER.sub("", INLINE_CODE.sub("", line))
    text = re.sub(r"^\s*(?:(?:[-+*]|\d+[.)])\s+|>\s*)+", "", text).strip()
    text = text.replace("**", "").replace("__", "").strip()
    return text


def substantive_lines(lines: list[str]) -> list[str]:
    result = []
    for i, line in enumerate(lines):
        if HEADER.match(line) or TABLE_RULE.match(line) or PLACEHOLDER.search(line):
            continue
        if i + 1 < len(lines) and TABLE_RULE.match(lines[i + 1]):
            continue  # table header without data is not an analysis
        text = plain_content(line)
        if not text or SOLE_LINK.fullmatch(text) or re.fullmatch(r"\[[^\]]+\]:\s*\S+", text):
            continue
        residual = re.sub(r"!?\[[^\]\n]+\]\([^)\n]+\)", "", text)
        for label in LABELS:
            residual = re.sub(re.escape(label), "", residual, flags=re.I)
        if len(re.findall(r"[\w]", residual, re.UNICODE)) >= 4:
            result.append(text)
    return result


def waived(body: list[str]) -> bool:
    # One explicit explanation is sufficient for a material-inapplicable
    # section, but a bare 不適用/資料不足 or template filler never is.
    content = substantive_lines(body)
    if not content:
        return False
    match = WAIVER.match(content[0])
    return bool(match and substantive_lines([match[1]]))


def evidence_markers(lines: list[str]) -> set[str]:
    markers = set()
    for line in substantive_lines(lines):
        for kind in EVIDENCE_TYPES:
            marker = re.search(rf"(?:【{kind}】|\[{kind}\]|［{kind}］)", line)
            if marker and substantive_lines([line[:marker.start()] + line[marker.end():]]):
                markers.add(kind)
            # The published template uses a type column containing the plain
            # term. Accept that when there are substantive neighboring cells.
            if "|" in line and kind in [cell.strip() for cell in line.split("|")]:
                others = [cell.strip() for cell in line.split("|") if cell.strip() != kind]
                if substantive_lines([" ".join(others)]):
                    markers.add(kind)
    return markers


def validate(path: Path) -> tuple[bool, list[str], list[str]]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []
    visible = visible_lines(text)
    found, order = sections(visible)
    for key, aliases in SECTIONS.items():
        instances = found.get(key, [])
        if len(instances) != 1:
            issue = "missing" if not instances else "duplicate"
            errors.append(f"{key}: {issue} section ({aliases[0]})")
            continue
        title, *body = instances[0]
        if not substantive_lines(body):
            errors.append(f"{key}: no substantive non-placeholder section content ({aliases[0]})")
            continue
        if waived(body):
            warnings.append(f"{key}: explicitly marked not applicable / insufficient data")
            continue
        # Terms in the heading or subordinate headings must not replace actual
        # body content, but subordinate field labels can identify the field.
        local = "\n".join([title, *[PLACEHOLDER.sub("", line) for line in body]])
        # Aliases are equivalent to their primary heading requirement.
        groups = REQUIRED_GROUPS.get(key, [])
        if key != "evidence" and groups:
            groups = groups[1:]
        if key == "evidence":
            groups = []  # tested more precisely below as markers, across body
        missing = [" / ".join(options) for options in groups if not any(option.casefold() in local.casefold() for option in options)]
        if missing:
            errors.append(f"{key}: missing {'; '.join(missing)}")
    rank = {key: i for i, key in enumerate(SECTIONS)}
    if any(rank[a] >= rank[b] for a, b in zip(order, order[1:])):
        errors.append("section_order: expected unique sections in output-spec.md order")
    four = found.get("four_bang", [])
    if four and not waived(four[0][1:]):
        joined = "\n".join(visible)
        if "序列式" not in joined and "平行式" not in joined:
            errors.append("mode: missing 序列式／平行式 mode")
    evidence = found.get("evidence", [])
    if evidence and not waived(evidence[0][1:]):
        all_body = [line for parts in found.values() for part in parts for line in part[1:]]
        missing = [kind for kind in EVIDENCE_TYPES if kind not in evidence_markers(all_body)]
        if missing:
            errors.append(f"evidence: missing substantive evidence markers {' / '.join(missing)}")
    readable = "\n".join(visible)
    if "替代解釋" not in readable:
        warnings.append("No explicit alternative-explanation heading found")
    if "可移植" not in readable:
        warnings.append("No explicit portability assessment found")
    if len(readable) < 1500:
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
    for error in errors:
        print(f"ERROR: {error}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    if ok:
        print(f"PASS: {path}")
        return 0
    print(f"FAIL: {path}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
