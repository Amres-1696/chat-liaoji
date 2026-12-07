# Chat Wingman

**A lightweight, real-time dating & relationship micro-coach Agent Skill.**  
**轻量级实战向「聊天微观教练」Agent Skill —— 拒绝宏观鸡汤与 AI 腔，专注语感克隆、微观纠偏、留白节奏与线下破窗。**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 为什么做 `chat-wingman`？

市面上大多数情感/恋爱类 Agent Skill 偏向**大百科式架构**（几十份理论文档，涵盖婚姻史、心理学术语甚至职场社交），在真实的日常高频聊天里往往不好用：

1. **偏宏观、缺微观**：用户每天发上百条微信，最需要的不是宏观大道理，而是**逐句的微观修正**（哪句主语跳了、哪句把对方拉回焦虑了、哪句该直接留白不抢最后一条）。
2. **模板 AI 腔严重**：通用话术库脱离个人语境，一复制发出去对方一眼就能看出“这不像你平时说话”。
3. **偏防守、难升温**：一味强调安全承接，容易让用户聊得很默契却长期困在“工作/吐槽搭子”的舒适区。

`chat-wingman` 从零重写，彻底砍掉冗余百科，只保留 **1 份不到 70 行的核心路由 `SKILL.md` + 5 份高密度微观实战模块**，兼容 Antigravity、Claude Code、Codex、Cursor、OpenClaw 等主流 Agent Skill 生态。

---

## 核心特性

- **四态极速路由（不念长作文）**
  - **Mode A · 实时接话**：先采样你的**四维语感指纹**（单条字数、拆句习惯、口癖、表情风格），第一屏直接给 1 组首选 + 1 组备选（短句拆发、零 AI 味），附发送时机与反馈分支。
  - **Mode B · 微观纠偏**：复盘你刚发出去的话——结论先行（需不需要补救）、1 个亮点 + 1 个最值微调的小毛病，严防过度解释与慌张道歉。
  - **Mode C · 话题升维**：给出 `聊事 → 聊感受 → 聊你我 → 轻调情 → 落线下` 五级阶梯，帮你把日常吐槽自然拐出男女张力，并按绿/黄/红灯即时校准。
  - **Mode D · 阶段复盘与线下破窗**：严格区分“可观察事实 / 合理推测 / 关键未知”，绕开高摩擦前置动作，制定低压力、可退出的首次线下见面方案与避雷清单。
- **反操控与隐私底线**：零 PUA 打压、零冷暴力测试、尊重明确拒绝；区分“健康留白”与“故意晾人”。

---

## 项目结构

```text
chat-wingman/
├── SKILL.md                             # 核心路由引擎与五大实战铁律（轻量渐进加载）
├── references/
│   ├── 01-voice-cloning.md              # 语感克隆与去 AI 腔自检清单
│   ├── 02-micro-calibration.md          # 五类高频微观毛病纠偏与留白节奏
│   ├── 03-topic-escalation.md           # 话题升维：从“聊事”到“聊人”的 3 种拐法
│   ├── 04-offline-breakthrough.md       # 线上破窗与低压力线下见面执行手册
│   └── 05-evidence-and-boundaries.md    # 证据边界、反脑补、反操控与隐私脱敏红线
├── scripts/
│   └── validate_skill.py                # 零依赖结构与规范校验脚本
├── LICENSE
└── README.md
```

---

## 快速安装

### Antigravity / Claude Code / Codex / Cursor（全局 Skill）

将本仓库克隆或复制到对应客户端的全局 `skills/` 目录即可自动发现：

```bash
# Antigravity 示例
git clone https://github.com/Amres-1696/chat-wingman.git ~/.gemini/config/skills/chat-wingman

# Claude Code 示例
git clone https://github.com/Amres-1696/chat-wingman.git ~/.claude/skills/chat-wingman
```

### 本地结构校验

```bash
python3 scripts/validate_skill.py
```

---

## 典型用法示例

- **实时接话**：直接贴对方最新消息或截图 → *“看一下新消息，怎么自然回？”*
- **微观纠偏**：贴你刚发出去的几条 → *“我刚回的这几句有没有问题？”*
- **轻度升温**：*“感觉这句可以小撩一下，按我平时口吻写个短句”*
- **阶段复盘**：*“帮我整理一下最近两个月的进度和卡点，目标约线下见面”*

---

## 开源协议与免责声明

- 本项目采用 [MIT License](LICENSE) 开源。
- 本技能仅提供沟通校准与视角参考，不保证特定关系结果；严禁用于骚扰、欺诈、操控或违背对方意愿的推进。
