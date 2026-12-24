# bananapai-creator-rules

> **5 Writing Guardrails for AI & Tech Creators — 10 Original Do / Don't Pairs · Single Drop-in File · Zero-Dependency Linter · MIT**

Drop [`RULES.md`](RULES.md) into `CLAUDE.md`, `AGENTS.md`, Cursor (`.cursor/rules/creator-rules.mdc`), or `~/.agents/skills/` to eliminate AI-slop connectors, unreadable engineering jargon, fabricated metrics, walls of text, and clickbait hype.

## Quickstart

```bash
cat RULES.md >> CLAUDE.md
python scripts/lint_creator_copy.py draft.md
```

## Part of the `bananapai-` Open-Source Creator Suite

- Topic discovery & 3h active patrol → [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)
- Writing guardrails (this repo) → `bananapai-creator-rules`
- WeChat longform review engine → [`bananapai-gzh-writer`](https://github.com/zhengycsh/bananapai-gzh-writer)
- Xiaohongshu 3:4 pure-white cards → [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards)
- 9:16 2K vertical video blueprint & transient SFX → [`bananapai-video-factory`](https://github.com/zhengycsh/bananapai-video-factory)
- Creator ops, persona, funnel review & distribution → [`bananapai-creator-ops`](https://github.com/zhengycsh/bananapai-creator-ops)

Inspired structurally (zero source copied) by [`multica-ai/andrej-karpathy-skills`](https://github.com/multica-ai/andrej-karpathy-skills), [`op7418/Humanizer-zh`](https://github.com/op7418/Humanizer-zh), and [`obra/superpowers`](https://github.com/obra/superpowers). MIT License.
