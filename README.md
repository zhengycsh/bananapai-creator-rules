<p align="center">
  <img src="./docs/readme-cover.png" alt="AI 创作者 5 条写作规则" width="100%">
</p>

<p align="center">
  <a href="./CHANGELOG.md"><img alt="Release" src="https://img.shields.io/badge/release-v3.0.0-DC2626?style=flat-square"></a>
  <a href="./LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-111827?style=flat-square"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-standard-4B5563?style=flat-square"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-374151?style=flat-square">
</p>

<p align="center">
  <strong>中文</strong> · <a href="./README.en.md">English</a> ·
  <a href="#快速安装">快速安装</a> ·
  <a href="#五条规则一览">五条规则</a> ·
  <a href="#仓库结构">仓库结构</a> ·
  <a href="#常见问题与边界">边界说明</a>
</p>

> 很多人让模型写科技稿，读着挺工整，读完却想立刻关掉：满屏连接词、一堆普通人听不懂的缩写，偶尔还替你编几个根本没发生过的数据。这套规则管的就是这几个毛病。

它没有花哨的框架，就是 5 条写明了的短规则、10 组正反配对、3 份整段改写前后对照，外加一份共享禁词表和一个零依赖检查脚本。

![整段改写前后实拍对比：左为典型模板腔废稿，右为保留事实与边界后的活人口语稿](./docs/before_after_preview.png)

![红笔实时划删塑料连接词演示](./docs/workflow_rules.gif)

## 五条规则一览

| 规则 | 平时怎么翻车 | 改完长什么样 |
| :--- | :--- | :--- |
| 1. 普通人一眼听懂 | 标题和开头直接甩工程缩写、参数名 | 先写动作和身体体感，英文按钮和报错紧跟大白话中文翻译 |
| 2. 没证据就不写 | 瞎编播放量、耗时和「网友一致好评」 | 只写能核对的数字；没核实就留白或标明待补来源，不改写确定程度 |
| 3. 清掉塑料连接词 | 满屏「值得注意的是 / 综上所述 / 赋能 / 闭环」 | 删掉零信息过渡词、对称句式、滥用破折号和汇报腔标签 |
| 4. 手机屏呼吸排版 | 两百字挤成一堵墙，标题猛加感叹号 | 短段 2–4 行就换段，长短句交替，禁用廉价营销号词 |
| 5. 大方交代短板 | 吹成零门槛神器，结尾喊「未来可期」 | 老实写清它还慢、烦、容易抽风的地方；说完就停，不喊硬广口号 |

完整 10 组配对见 [`RULES.md`](./RULES.md)，整段对照见 [`examples/before_after_gzh.md`](./examples/before_after_gzh.md)、[`examples/before_after_xhs.md`](./examples/before_after_xhs.md) 和 [`examples/before_after_video.md`](./examples/before_after_video.md)。

## 快速安装

最省事的方式，是把仓库链接发给你的 Agent：

```text
帮我安装这个 skill：https://github.com/zhengycsh/bananapai-creator-rules
```

或者用 `skills` CLI 一行安装：

```bash
npx skills add zhengycsh/bananapai-creator-rules
```

<details>
<summary><strong>直接贴进项目规则 / 网页聊天窗口</strong></summary>

- 追加进 `CLAUDE.md` 或 `AGENTS.md`：复制 [`snippets/AGENTS.md`](./snippets/AGENTS.md) 或完整 [`RULES.md`](./RULES.md)。
- Cursor：把 [`.cursor/rules/creator-rules.mdc`](./.cursor/rules/creator-rules.mdc) 放进项目的 `.cursor/rules/`。
- Windsurf / Cline：把 [`snippets/.windsurfrules`](./snippets/.windsurfrules) 放进项目根目录。
- 装不了 Skill 的网页聊天窗口：把不到两千字的蒸馏版 [`dist/creator-rules-lite.md`](./dist/creator-rules-lite.md) 整段贴在需求前面。

</details>

## 直接这样用

| 你说 | 会发生什么 |
| :--- | :--- |
| `按 5 条写作规则审改这段草稿，没依据的地方直接标出来。` | 删掉塑料词、对称句式和夸张形容词，把冷参数翻成体感，同时保留原有事实确定程度 |
| `检查这 3 个公众号标题是不是大众能秒懂。` | 拦截营销号词和工程缩写，给出更直白、数字对得上的改法 |

手动运行零依赖检查脚本：

```bash
# 按场景档位自检（加 --fix-hints 开启逐行改写建议）
python scripts/lint_creator_copy.py examples/before_after_gzh.md --mode gzh --fix-hints
python scripts/lint_creator_copy.py draft.md --mode video --json
```

## 已合法整合的上游源码（MIT）

- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)（`MIT` · `f4518a8eab`）：完整保留在 `upstream/humanizer-zh/`（含 `UPSTREAM_SKILL.ref.md`、`fixtures/cases.json`、`LICENSE`），可直接跑 `python scripts/run_upstream_fixtures.py` 用 18 条真实语料核验检查器。
- [blader/humanizer](https://github.com/blader/humanizer)（`MIT` · `772ddef05e`）：完整保留在 `upstream/humanizer/`（含 `UPSTREAM_SKILL.ref.md`、`scripts/`、`LICENSE`）。

## 常见问题与边界

**它不管什么？**
- 这是一套编辑规则和确定性正则检查脚本，不是所谓的检测器绕过工具，也不保证通过任何平台的自动检测。
- 它不适合公文、合同、纯 API 技术文档或逐字翻译。
- 脚本只查写明了的硬规则（禁用词、破折号、句长方差等），文章有没有意思、事实有没有错，仍要靠你本人判断。

**本地怎么跑测试？**
```bash
python -m unittest discover -s tests -v
```

## 仓库结构

<details>
<summary><strong>展开查看完整目录</strong></summary>

```text
bananapai-creator-rules/
├── SKILL.md
├── RULES.md                          # 5 条规则与 10 组原创正反例
├── VERSION / CHANGELOG.md / LICENSE
├── manifest.json / agents/openai.yaml
├── dist/creator-rules-lite.md        # 网页聊天窗口直贴蒸馏版
├── references/shared_banwords.json   # 跨仓库唯一共享禁词表
├── examples/                         # 公众号 / 小红书 / 口播整段改前改后对照
├── snippets/                         # AGENTS.md 与 .windsurfrules
├── .cursor/rules/creator-rules.mdc
├── docs/                             # 封面 SVG 与实拍对比图
├── scripts/lint_creator_copy.py      # 零依赖检查脚本
└── tests/test_rules_linter.py
```

</details>

## 同系列工具与协议

搭配使用：[bananapai-radar](https://github.com/zhengycsh/bananapai-radar)（找选题）· [bananapai-gzh-writer](https://github.com/zhengycsh/bananapai-gzh-writer)（写公众号）· [bananapai-xhs-cards](https://github.com/zhengycsh/bananapai-xhs-cards)（小红书图卡与封面）· [bananapai-video-factory](https://github.com/zhengycsh/bananapai-video-factory)（2K 竖屏短视频）· [bananapai-creator-ops](https://github.com/zhengycsh/bananapai-creator-ops)（人设、契约与复盘）。

MIT License · Copyright (c) 2026 zhengycsh。结构思路借鉴自 `multica-ai/andrej-karpathy-skills` 与 `op7418/Humanizer-zh`，全部正文与脚本均为原创，详见 [ATTRIBUTION.md](./ATTRIBUTION.md)。
