#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lint_creator_copy.py — v2.0 读取共享禁词库 shared_banwords.json 的中英双语自检器（零依赖）"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import List, Tuple

BANWORDS_FILE = Path(__file__).resolve().parent.parent / "references" / "shared_banwords.json"
SENT_RE = re.compile(r"[。！？!?；;\n]+")


def load_banwords(path: Path = BANWORDS_FILE) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _variance(vals: List[int]) -> float:
    if len(vals) < 2:
        return 0.0
    m = sum(vals) / len(vals)
    return sum((x - m) ** 2 for x in vals) / len(vals)


REWRITE_HINTS = {
    "值得注意的是": "直接删掉，或改用「结果呢」「不过呢」「说白了」",
    "综上所述": "删掉总结套话，直接给一句带态度的结论",
    "不仅如此": "拆成两句，用具体发生的新动作往下接",
    "总而言之": "删掉，直接说最值钱的那一句",
    "此外": "直接另起一句，不硬塞过渡词",
    "换言之": "换成「说人话就是」或直接重述大白话",
    "赋能": "改成具体省了几分钟、少点了几次鼠标",
    "闭环": "改成「从查资料到交稿全跑通」",
    "抓手": "改成具体动作或工具名",
    "维度": "删掉，直接列具体对比项",
    "颠覆性": "删词，摆出前后数字或画面反差",
    "划时代": "删词，写明和上一代差在哪一件事上",
    "震撼人心": "换成肉眼可见的细节或第一反应",
    "完美解决": "写清楚它解决了哪八成，还剩哪两成得人工扫一眼",
    "未来可期": "删掉，坦白一个短板后干脆收尾",
    "让我们拭目以待": "换成一句人人都能回答的具体评论区问题",
    "随着人工智能技术的飞速发展": "整句删掉，第 1 句直接进时间和动作现场",
    "今天给大家带来一款": "删掉寒暄，直接甩翻车结果或反差数字",
    "封神": "换成可核验数字，不喊廉价口号",
    "连夜抄": "改成真实耗时和省下来的步骤",
}


def lint_text(text: str, mode: str = "gzh", fix_hints: bool = False) -> Tuple[List[str], List[str], dict]:
    bw = load_banwords()
    errors: List[str] = []
    warnings: List[str] = []
    max_line_len = {"xhs": 90, "video": 110, "gzh": 160, "doc": 220}.get(mode, 160)

    ai_zh = bw.get("hard_ai_connectors", []) + bw.get("sop_report_words", [])
    ai_en = bw.get("ai_words_en", [])
    hollow = bw.get("hollow_adjectives", [])
    hype = bw.get("hype_and_title_bans", []) + bw.get("banned_endings", [])
    jargon = [w.lower() for w in bw.get("title_jargon_bans", [])]
    sym_pats = [(re.compile(x["pattern"]), x["label"]) for x in bw.get("symmetric_regexes", [])]

    lines = text.splitlines()
    for i, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("```"):
            continue
        # In doc mode, strip quoted negative examples 「…」 and markdown link URLs to avoid false positives.
        check_line = re.sub(r"「[^」]*」", "", line) if mode == "doc" else line
        plain_line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line) if mode == "doc" else line
        for w in ai_zh:
            if w in check_line:
                hint = f" -> 改法：{REWRITE_HINTS[w]}" if (fix_hints and w in REWRITE_HINTS) else ""
                errors.append(f"L{i}: [AI腔/汇报腔] 命中禁用词「{w}」{hint}")
        for w in hollow:
            if w in check_line:
                hint = f" -> 改法：{REWRITE_HINTS[w]}" if (fix_hints and w in REWRITE_HINTS) else ""
                errors.append(f"L{i}: [虚浮形容词] 命中空洞词「{w}」{hint}")
        for w in hype:
            if w in check_line:
                hint = f" -> 改法：{REWRITE_HINTS[w]}" if (fix_hints and w in REWRITE_HINTS) else ""
                errors.append(f"L{i}: [营销腔/空收尾] 命中禁用词「{w}」{hint}")
        low = check_line.lower()
        for w in ai_en:
            if w in low:
                errors.append(f"L{i}: [英文AI腔] 命中模板词「{w}」")
        for w in jargon:
            if w in low and mode != "doc":
                warnings.append(f"L{i}: [黑话提醒] 含「{w}」，建议先用普通人听懂的体感表达")
        if len(plain_line) > max_line_len and not line.startswith("|"):
            warnings.append(f"L{i}: [文字墙] 单段 {len(plain_line)} 字超过 {mode} 模式上限 {max_line_len} 字")
        if line.count("！") + line.count("!") >= 3:
            warnings.append(f"L{i}: [克制提醒] 单行含 ≥3 个感叹号，建议降温")

    for rx, lbl in sym_pats:
        if rx.search(text):
            warnings.append(f"全文: [对称句式] 检测到「{lbl}」，建议改为更干脆的陈述")

    emdash_cnt = text.count("——")
    if emdash_cnt > 1 and mode != "doc":
        warnings.append(f"全文: [破折号] 含 {emdash_cnt} 处「——」，建议改为逗号、句号或换行")

    sents = [s.strip() for s in SENT_RE.split(text) if len(s.strip()) >= 6 and not s.strip().startswith("#")]
    lens = [len(s) for s in sents]
    var = round(_variance(lens), 1)
    if len(sents) >= 6 and var < 18.0:
        warnings.append(f"全文: [节奏] 句长方差仅 {var}，行文偏机械均匀，建议长短句交替")

    for a, b in zip(sents, sents[1:]):
        if len(a) >= 4 and len(b) >= 4 and a[:4] == b[:4] and re.search(r"[\u4e00-\u9fff]", a[:4]):
            warnings.append(f"全文: [重复句首] 相邻两句均以「{a[:4]}」开头")
            break

    if mode != "doc" and not re.search(r"\d", text):
        warnings.append("全文: [证据锚点] 未检测到具体数字，建议补 1 个可核对的真实数字")
    if mode != "doc" and not re.search(r"局限|代价|麻烦|不足|缺点|注意|提醒|边界|踩坑|不过", text):
        warnings.append("全文: [坦诚边界] 未检测到局限/代价/踩坑表达，建议补 1 句真实边界")

    stats = {"mode": mode, "sentences": len(sents), "sentence_len_variance": var, "emdash_count": emdash_cnt, "errors": len(errors), "warnings": len(warnings)}
    return errors, warnings, stats


def main() -> int:
    ap = argparse.ArgumentParser(description="按 5 条写作规则与共享禁词表体检中文/英文稿件（v2.0）")
    ap.add_argument("input", help="Markdown / TXT 文稿路径")
    ap.add_argument("--mode", choices=["gzh", "xhs", "video", "doc"], default="gzh", help="场景松紧档位")
    ap.add_argument("--json", action="store_true", help="输出 JSON 报告")
    ap.add_argument("--fix-hints", action="store_true", help="在每条命中项后附带具体改写建议（coach 模式）")
    args = ap.parse_args()

    text = Path(args.input).read_text(encoding="utf-8-sig")
    errors, warnings, stats = lint_text(text, mode=args.mode, fix_hints=args.fix_hints)
    if args.json:
        print(json.dumps({"passed": not errors, "stats": stats, "errors": errors, "warnings": warnings}, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if not errors else "FAIL"
        print(f"[{status}] {args.input} (mode={args.mode}, var={stats['sentence_len_variance']}, emdash={stats['emdash_count']}) | ERROR={len(errors)} | WARN={len(warnings)}")
        for e in errors:
            print(f"  ERROR: {e}")
        for w in warnings:
            print(f"  WARN:  {w}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
