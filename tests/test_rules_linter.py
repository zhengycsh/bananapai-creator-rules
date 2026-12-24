#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Zero-dependency unit tests for bananapai-creator-rules v1.1."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import lint_creator_copy  # noqa: E402


class TestRulesLinter(unittest.TestCase):
    def test_clean_copy_passes(self):
        txt = "昨晚核对账单我愣住了：重复会员多花了 1400 块。\n不过头一次整理确实花了我二十分钟。"
        errs, warns = lint_creator_copy.lint_text(txt)
        self.assertEqual(errs, [])
        self.assertEqual(warns, [])

    def test_slop_and_hype_fail(self):
        txt = "值得注意的是，这个 tokenizer 封神了！！！闭眼冲实现业务闭环。"
        errs, warns = lint_creator_copy.lint_text(txt)
        self.assertGreaterEqual(len(errs), 3)
        self.assertGreaterEqual(len(warns), 2)


if __name__ == "__main__":
    unittest.main()
