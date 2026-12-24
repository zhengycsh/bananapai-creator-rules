# Changelog

## 2.0.0 (2026-12-24)

- 重写 `README.md` 与 `README.en.md`，新增暖纸编辑风 `docs/readme-cover.svg` 与整段改写前后对照图 `docs/before_after_preview.png`。
- 新增统一禁词词库 `references/shared_banwords.json`（供公众号长文与小红书图卡仓库复用，杜绝词库各自打架）。
- 新增 `dist/creator-rules-lite.md` 蒸馏直贴版，方便无法安装 Skill 的网页聊天窗口直接使用。
- 新增 3 份完整整段改前/改后案例：`examples/before_after_{gzh,xhs,video}.md` 与 `snippets/.windsurfrules`。
- 升级 `scripts/lint_creator_copy.py` 读取共享词库，并新增对称句式、破折号、虚浮形容词与假大空收尾检测。
- 新增 `agents/openai.yaml`、`VERSION` 与覆盖全部场景档位的单元测试。

## 1.5.0 (2026-12-24)

- 初始公开版本：5 条规则、10 组正反配对与基础中英自检脚本。
