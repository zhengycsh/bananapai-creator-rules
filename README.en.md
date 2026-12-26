<p align="center">
  <img src="./docs/readme-cover.png" alt="AI Creator 5 Rules" width="100%">
</p>

<p align="center">
  <a href="./CHANGELOG.md"><img alt="Release" src="https://img.shields.io/badge/release-v2.0.0-DC2626?style=flat-square"></a>
  <a href="./LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-111827?style=flat-square"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-standard-4B5563?style=flat-square"></a>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <strong>English</strong>
</p>

> A compact ruleset and zero-dependency linter for Chinese/bilingual AI & tech creators: 5 principles, 10 original before/after pairs, 3 full-paragraph rewrites, a shared banword dictionary (`references/shared_banwords.json`), and a paste-ready lite edition (`dist/creator-rules-lite.md`).

![Before vs After rewrite preview](./docs/before_after_preview.png)

## What it fixes

1. **Plain speech first**: concrete actions and sensory analogies before jargon; translate English UI terms inline.
2. **Evidence before claims**: never invent stats, timelines, or quotes; preserve hedging.
3. **Zero plastic transitions**: strips Chinese/English AI-slop, report jargon, hollow adjectives, symmetric templates, and excessive em-dashes.
4. **Mobile rhythm**: short 2–4 line paragraphs, varied sentence lengths, no hype title bait.
5. **Honest caveats**: state real limitations and stop when the point lands.

## Install

```bash
npx skills add zhengycsh/bananapai-creator-rules
```

Or copy [`dist/creator-rules-lite.md`](./dist/creator-rules-lite.md) into any web chat, [`snippets/AGENTS.md`](./snippets/AGENTS.md) into your repo, or [`snippets/.windsurfrules`](./snippets/.windsurfrules) into Windsurf/Cursor.

## Lint CLI

```bash
python scripts/lint_creator_copy.py draft.md --mode gzh   # gzh | xhs | video | doc
python -m unittest discover -s tests -v
```

## Boundaries & License

This is an editing guide and deterministic regex linter, not an AI-detector bypass tool. Not intended for legal contracts, formal memos, code, or literal translation. MIT License · Copyright (c) 2026 zhengycsh. See [ATTRIBUTION.md](./ATTRIBUTION.md).
