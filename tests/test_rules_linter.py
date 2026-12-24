#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprehensive zero-dependency unit tests for bananapai-creator-rules v1.5."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import lint_creator_copy  # noqa: E402


class TestRulesLinterV15(unittest.TestCase):
    def test_clean_copy_passes(self):
        txt = "昨晚核对账单我愣住了。\n重复会员居然悄悄扣了 1400 多块，好几个工具上个月打开次数没超过三次。\n不过头一次整理确实花了我二十分钟，发前仍会再扫一眼。"
        errs, warns, stats = lint_creator_copy.lint_text(txt, mode="gzh")
        self.assertEqual(errs, [])
        self.assertEqual(warns, [])
        self.assertGreater(stats["sentence_len_variance"], 0)

    def test_zh_and_en_slop_caught(self):
        txt = "值得注意的是，this game-changer tool delivers seamless results. 封神了！！！闭眼冲实现业务闭环。"
        errs, warns, _ = lint_creator_copy.lint_text(txt, mode="xhs")
        self.assertTrue(any("中文AI腔" in e for e in errs))
        self.assertTrue(any("英文AI腔" in e for e in errs))
        self.assertTrue(any("营销腔" in e for e in errs))
        self.assertTrue(any("感叹号" in w for w in warns))

    def test_duplicate_opener_and_missing_numbers_warn(self):
        txt = "我们发现方法很简单。我们发现工具也很顺。不过还是要注意边界。"
        _, warns, _ = lint_creator_copy.lint_text(txt, mode="gzh")
        self.assertTrue(any("重复句首" in w for w in warns))
        self.assertTrue(any("具体数字" in w for w in warns))


if __name__ == "__main__":
    unittest.main()
