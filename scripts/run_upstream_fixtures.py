#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run_upstream_fixtures.py — 用上游 op7418/Humanizer-zh (MIT) 真实测试语料验证本仓 lint_creator_copy.py"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import lint_creator_copy  # noqa: E402

FIXTURES = ROOT / "upstream" / "humanizer-zh" / "fixtures" / "cases.json"


def main() -> int:
    if not FIXTURES.is_file():
        print("ERROR: 缺少 upstream/humanizer-zh/fixtures/cases.json")
        return 1
    data = json.loads(FIXTURES.read_text(encoding="utf-8-sig"))
    cases = data if isinstance(data, list) else (data.get("cases") or data.get("samples") or [])
    print(f"[run_upstream_fixtures] 载入上游 Humanizer-zh 真实样例 {len(cases)} 条")
    flagged = 0
    for idx, c in enumerate(cases[:30], start=1):
        txt = c.get("input") or c.get("text") or c.get("bad") or (c if isinstance(c, str) else "")
        if not txt:
            continue
        errs, warns, _ = lint_creator_copy.lint_text(str(txt), mode="gzh")
        if errs or warns:
            flagged += 1
        print(f"  #{idx:02d} E={len(errs)} W={len(warns)} | {str(txt)[:40].replace(chr(10), ' ')}")
    print(f"[run_upstream_fixtures] 汇总：命中提示 {flagged}/{min(30, len(cases))} 条")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
