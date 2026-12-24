# bananapai-creator-rules

> **AI & 科技创作者 5 条写作铁律（10 组原创 ❌ / ✅ 配对 · 单文件即插即用 · MIT）**
>
> 直接丢进你的 `CLAUDE.md`、`AGENTS.md`、Cursor 或 Agent Skills 目录，一键治好 AI 稿件的**塑料连接词、黑话堆砌、编造数字、文字墙与营销号腔**。

## 5 条铁律速览

1. **80% 普通人 1 秒听懂** — 先讲人话与身体体感，后提术语。
2. **无真证据不动笔** — 严禁编造数据、虚构截图或拿二手水文当一手证据。
3. **活人呼吸感** — 清零 `值得注意的是 / 综上所述 / 不仅如此 / 赋能 / 闭环`。
4. **手机屏排版 + 克制审美** — 短段换气，拒绝 `封神 / 炸翻全网 / 连夜抄`。
5. **敢坦诚局限 + 一稿多吃** — 写清代价与边界，长文 / 3:4 图卡 / 9:16 短视频复用同一份事实。

完整 10 组正反例对照见 **[RULES.md](RULES.md)**。

## 10 秒接入

```bash
# 方式 1：作为单文件规则直接贴进你的项目
cat RULES.md >> CLAUDE.md   # 或 AGENTS.md

# 方式 2：作为 Cursor 规则使用
cp .cursor/rules/creator-rules.mdc your-project/.cursor/rules/

# 方式 3：作为 Agent Skill 挂载到 ~/.agents/skills/ai-creator-5-rules

# 附赠零依赖文稿自检脚本（Python 3.9+）
python scripts/lint_creator_copy.py draft.md
```

## 与 `bananapai-` 创作者全家桶配合

- 选题发现 → [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)
- 公众号长文 → [`bananapai-gzh-writer`](https://github.com/zhengycsh/bananapai-gzh-writer)
- 小红书 3:4 图卡 → [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards)
- 通用写作守则（本仓）→ `bananapai-creator-rules`

## 致谢与协议

目录与配对写法灵感来自 [`multica-ai/andrej-karpathy-skills`](https://github.com/multica-ai/andrej-karpathy-skills)（零源码拷贝，详见 [ATTRIBUTION.md](ATTRIBUTION.md)）。
**MIT License** · Copyright (c) 2026 zhengycsh。
