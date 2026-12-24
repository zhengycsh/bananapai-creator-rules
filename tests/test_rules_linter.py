#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for bananapai-creator-rules v2.0.0."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import lint_creator_copy  # noqa: E402


class TestCreatorRulesV2(unittest.TestCase):
    def test_shared_banwords_loaded(self):
        bw = lint_creator_copy.load_banwords()
        self.assertGreaterEqual(len(bw["hard_ai_connectors"]), 10)
        self.assertGreaterEqual(len(bw["hollow_adjectives"]), 6)

    def test_clean_copy_passes(self):
        txt = (
            "昨晚十一点我打开账单，整整多付了 800 块。\n"
            "省时间是真的。不过第一次上手还是要花 20 分钟摸索。\n"
            "后来我把三个闲置订阅全关掉了，清爽多了。\n"
        )
        errs, warns, _ = lint_creator_copy.lint_text(txt, mode="gzh")
        self.assertEqual(errs, [], f"Unexpected errors: {errs}")
        self.assertEqual(warns, [], f"Unexpected warnings: {warns}")

    def test_catches_zh_en_slop_hollow_symmetric_and_emdash(self):
        bad = (
            "值得注意的是，这是一款颠覆性的工具——而且——无缝衔接。\n"
            "不仅省钱，而且快。This is a seamless game-changer.\n"
            "未来可期，封神！\n"
        )
        errs, warns, stats = lint_creator_copy.lint_text(bad, mode="gzh")
        self.assertGreaterEqual(len(errs), 4)
        self.assertGreaterEqual(stats["emdash_count"], 2)
        self.assertTrue(any("对称句式" in w for w in warns))

    def test_all_three_modes_run_cleanly(self):
        for mode in ("gzh", "xhs", "video", "doc"):
            _, _, stats = lint_creator_copy.lint_text("测试 10 分钟，不过仍需注意边界。", mode=mode)
            self.assertEqual(stats["mode"], mode)

    def test_lite_edition_and_examples_exist(self):
        self.assertTrue((ROOT / "dist" / "creator-rules-lite.md").exists())
        for fn in ("before_after_gzh.md", "before_after_xhs.md", "before_after_video.md"):
            self.assertTrue((ROOT / "examples" / fn).exists())


if __name__ == "__main__":
    unittest.main()
