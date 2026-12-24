#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lint_creator_copy.py — 零依赖 AI 博主文案 5 条铁律自检脚本"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import List, Tuple

AI_WORDS = [
    "值得注意的是", "综上所述", "不仅如此", "总而言之", "换言之",
    "显而易见", "不难发现", "随着人工智能", "随着AI的发展", "赋能", "闭环", "抓手", "颗粒度",
]
HYPE_WORDS = [
    "封神", "炸翻全网", "看呆", "连夜抄", "骂醒", "一文读懂", "深度解析",
    "全面超越", "颠覆认知", "史无前例", "闭眼冲", "100%有效", "稳赚不赔",
]
JARGON_WORDS = [
    "tokenizer", "multi-agent routing", "json schema", "agents.md", "harness", "latency", "sota",
]


def lint_text(text: str) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    lines = text.splitlines()

    for i, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("```"):
            continue
        for w in AI_WORDS:
            if w in line:
                errors.append(f"L{i}: [铁律3·AI腔] 命中禁用词「{w}」")
        for w in HYPE_WORDS:
            if w in line:
                errors.append(f"L{i}: [铁律4·营销腔] 命中廉价标题党词「{w}」")
        low = line.lower()
        for w in JARGON_WORDS:
            if w in low:
                warnings.append(f"L{i}: [铁律1·黑话] 含「{w}」，建议先用普通人听懂的体感表达")
        if len(line) > 160 and not line.startswith("|"):
            warnings.append(f"L{i}: [铁律4·文字墙] 单段 {len(line)} 字偏长，建议拆成 2–4 行短段")
        if line.count("！") + line.count("!") >= 3:
            warnings.append(f"L{i}: [铁律4·克制] 单行含 ≥3 个感叹号，建议降温")

    if not re.search(r"局限|代价|麻烦|不足|缺点|注意|提醒|边界|踩坑|不过", text):
        warnings.append("全文: [铁律5·坦诚] 未检测到局限/代价/踩坑表达，建议补 1 句真实边界提升信任感")

    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description="检查文稿是否符合 AI 博主 5 条写作铁律")
    ap.add_argument("input", help="Markdown / TXT 文稿路径")
    args = ap.parse_args()

    text = Path(args.input).read_text(encoding="utf-8-sig")
    errors, warnings = lint_text(text)
    status = "PASS" if not errors else "FAIL"
    print(f"[{status}] {args.input} | ERROR={len(errors)} | WARN={len(warnings)}")
    for e in errors:
        print(f"  ERROR: {e}")
    for w in warnings:
        print(f"  WARN:  {w}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
