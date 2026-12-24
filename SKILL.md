---
name: ai-creator-5-rules
description: 面向中文 AI 与科技创作者的 5 条写作规则与自检工具。当用户要求润色稿件去 AI 味、把冷参数翻译成大白话、检查标题是否大众听得懂、审改公众号/小红书/口播稿，或把写作约束接入 CLAUDE.md/AGENTS.md/Cursor 时使用。不用于公文、合同、纯代码或直译任务。
---

# ai-creator-5-rules

让大模型替你写稿时，不再端着机构腔和模板味，而是先核材料、说人话、讲清短板。

## 核心规则与按需读取

- 完整 5 条原则与 10 组原创正反例：读取 `RULES.md`。
- 机器可读共享禁词库：读取 `references/shared_banwords.json`。
- 整段改写校准样例（按文体只读命中的一份）：
  - 公众号评测：`examples/before_after_gzh.md`
  - 小红书图文：`examples/before_after_xhs.md`
  - 竖屏口播：`examples/before_after_video.md`
- 网页聊天窗口直贴版：`dist/creator-rules-lite.md`。

## 改稿后自检

```bash
python scripts/lint_creator_copy.py draft.md --mode gzh    # 可选 gzh | xhs | video | doc
```

脚本只负责检查写明了的硬规则（禁用词、虚浮词、对称句式、破折号、句长方差、数字与边界提醒）。文风好不好、事实对不对，仍要靠人确认。
