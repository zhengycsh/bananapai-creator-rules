#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lint_creator_copy.py — v1.5 中英双语 AI 博主文案 5 条铁律深度体检器（零依赖）

新增：
- 英文 AI 套话识别（delve / tapestry / game-changer / seamless / in today's fast-paced world）
- 句长单调性（Burstiness）检测，避免全篇等长机械句
- 重复句首检测（连续两句同开头）
- 缺少具体数字/事实锚点提醒
- --mode gzh|xhs|video|doc 分场景松紧阈值 + --json 输出
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import List, Tuple

AI_WORDS_ZH = [
    "值得注意的是", "综上所述", "不仅如此", "总而言之", "换言之",
    "显而易见", "不难发现", "随着人工智能", "随着AI的发展", "赋能", "闭环", "抓手", "颗粒度",
]
AI_WORDS_EN = [
    "delve", "tapestry", "game-changer", "game changer", "seamless",
    "in today's fast-paced world", "it is worth noting", "leverage", "unlock your potential",
]
HYPE_WORDS = [
    "封神", "炸翻全网", "看呆", "连夜抄", "骂醒", "一文读懂", "深度解析",
    "全面超越", "颠覆认知", "史无前例", "闭眼冲", "100%有效", "稳赚不赔",
]
JARGON_WORDS = [
    "tokenizer", "multi-agent routing", "json schema", "agents.md", "harness", "latency", "sota",
]
SENT_RE = re.compile(r"[。！？!?；;\n]+")


def _variance(vals: List[int]) -> float:
    if len(vals) < 2:
        return 0.0
    m = sum(vals) / len(vals)
    return sum((x - m) ** 2 for x in vals) / len(vals)


def lint_text(text: str, mode: str = "gzh") -> Tuple[List[str], List[str], dict]:
    errors: List[str] = []
    warnings: List[str] = []
    max_line_len = {"xhs": 90, "video": 110, "gzh": 160, "doc": 220}.get(mode, 160)

    lines = text.splitlines()
    for i, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("```"):
            continue
        for w in AI_WORDS_ZH:
            if w in line:
                errors.append(f"L{i}: [铁律3·中文AI腔] 命中禁用词「{w}」")
        low = line.lower()
        for w in AI_WORDS_EN:
            if w in low:
                errors.append(f"L{i}: [铁律3·英文AI腔] 命中模板词「{w}」")
        for w in HYPE_WORDS:
            if w in line:
                errors.append(f"L{i}: [铁律4·营销腔] 命中廉价标题党词「{w}」")
        for w in JARGON_WORDS:
            if w in low:
                warnings.append(f"L{i}: [铁律1·黑话] 含「{w}」，建议先用普通人听懂的体感表达")
        if len(line) > max_line_len and not line.startswith("|"):
            warnings.append(f"L{i}: [铁律4·文字墙] 单段 {len(line)} 字超过 {mode} 模式上限 {max_line_len} 字")
        if line.count("！") + line.count("!") >= 3:
            warnings.append(f"L{i}: [铁律4·克制] 单行含 ≥3 个感叹号，建议降温")

    # Sentence rhythm & duplicate opener checks
    sents = [s.strip() for s in SENT_RE.split(text) if len(s.strip()) >= 6 and not s.strip().startswith("#")]
    lens = [len(s) for s in sents]
    var = round(_variance(lens), 1)
    if len(sents) >= 6 and var < 18.0:
        warnings.append(f"全文: [铁律3·节奏] 句长方差仅 {var}，行文偏机械均匀，建议长短句交替")

    for a, b in zip(sents, sents[1:]):
        if len(a) >= 4 and len(b) >= 4 and a[:4] == b[:4] and re.search(r"[\u4e00-\u9fff]", a[:4]):
            warnings.append(f"全文: [铁律3·重复句首] 相邻两句均以「{a[:4]}」开头")
            break

    if mode != "doc" and not re.search(r"\d", text):
        warnings.append("全文: [铁律2·证据] 未检测到具体数字锚点，建议补 1 个可核对的真实数字")
    if mode != "doc" and not re.search(r"局限|代价|麻烦|不足|缺点|注意|提醒|边界|踩坑|不过", text):
        warnings.append("全文: [铁律5·坦诚] 未检测到局限/代价/踩坑表达，建议补 1 句真实边界提升信任感")

    stats = {"mode": mode, "sentences": len(sents), "sentence_len_variance": var, "errors": len(errors), "warnings": len(warnings)}
    return errors, warnings, stats


def main() -> int:
    ap = argparse.ArgumentParser(description="检查文稿是否符合 AI 博主 5 条写作铁律（v1.5）")
    ap.add_argument("input", help="Markdown / TXT 文稿路径")
    ap.add_argument("--mode", choices=["gzh", "xhs", "video", "doc"], default="gzh", help="场景松紧档位")
    ap.add_argument("--json", action="store_true", help="输出 JSON 报告")
    args = ap.parse_args()

    text = Path(args.input).read_text(encoding="utf-8-sig")
    errors, warnings, stats = lint_text(text, mode=args.mode)
    if args.json:
        print(json.dumps({"passed": not errors, "stats": stats, "errors": errors, "warnings": warnings}, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if not errors else "FAIL"
        print(f"[{status}] {args.input} (mode={args.mode}, var={stats['sentence_len_variance']}) | ERROR={len(errors)} | WARN={len(warnings)}")
        for e in errors:
            print(f"  ERROR: {e}")
        for w in warnings:
            print(f"  WARN:  {w}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
