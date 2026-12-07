<h1 align="center">Chat Wingman · 聊天微观教练</h1>

<p align="center">
  <strong>少讲大道理，把每一句日常聊天接自然、挑出细小毛病、看清接下来两三轮怎么聊。</strong>
</p>

<p align="center">
  面向真实微信与即时通讯聊天的轻量级实战 Agent Skill，<br>
  专注语感对齐、去 AI 味、逐句微观复盘、留白节奏、线下破局与本机可控长期记忆。
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/SKILL.md-69%20lines-brightgreen" alt="Lightweight SKILL.md">
  <img src="https://img.shields.io/badge/Dependencies-Zero-blue" alt="Zero Dependencies">
</p>

---

很多恋爱建议和大型情感 Skill 偏重宏观分析——动辄上万字理论，聊的都是“该追还是该分”。但日常聊天里真正卡住人的，往往是更细微的东西：**这句话怎么接才不像 AI？刚才发出去的那两句是不是太满、主语跳了？对方只回一个表情包时要不要续话？聊了很久全是工作和日常，接下来两三轮怎么自然拐到线下见面？**

`Chat Wingman` 砍掉了大而全的百科文档，只保留 **69 行主指令 + 8 份高密度实战参考 + 零依赖本机记忆脚本**。既能当你日常逐句微调的贴身参谋，也能跨对话记住你的说话习惯和关系进度。

---

## 它能帮你解决什么

| 你遇到的问题 | Chat Wingman 会怎么帮 |
| :--- | :--- |
| 不知道这句话怎么回，怕发出去一股 AI 味 | 先照抄你平时发消息的字数、拆句、口癖和标点，避开“一句吐槽 + 一句反问”公式，直接给 1 组首选 + 1 组备选 |
| 刚发完几条消息心里打鼓，不知道有没有聊坏 | 直接给结论（**需不需要补救**），指出 1 个做得好的细节 + 1 个最该改的小毛病，防止过度解释和慌张道歉 |
| 聊得很熟但总停在工作/天气/吐槽，没进展 | 给出**这一句怎么拐 + 接下来 2–3 轮按对方反应的分支走法**，把“聊事”自然带向“聊你和我” |
| 拿不准对方慢回、发傲娇表情或突然安静的意思 | 按回复条数表和易误读信号表帮你稳住心态，分清“健康留白”和“冷暴力”，不抢最后一条消息 |
| 线上聊很久了想约线下见面，又怕给对方压力 | 提供同城/跨城低压力邀约句式、软拒接法、首次见面细节以及自然接触三态反馈表 |
| 发重要邀约或见面前心里没底 | 进入**一轮一轮模拟演练模式**，先保守过招再微观复盘 |
| 长期单边付出、对方只来吐槽或反复推脱 | 用连续 2–3 周的互惠趋势判断是否失衡，给出降级投入与体面退出的具体做法 |
| 不想每次新开对话都重新交代背景和说话风格 | **本机长期记忆**：首次明确同意后，用本地 SQLite 存精简档案与语感习惯，随时查看、撤销、暂停或删除 |

---

## 一个典型回答如何产生

```text
用户发来新消息 / 截图 / 刚发的回复
  → 按意图切入对应模式（实时接话 / 逐句挑刺 / 多轮走势 / 复盘约见 / 演练止损）
  → 仅按需读取 1–2 份参考文档（保持低上下文开销）
  → 对齐用户真实语感 & 过滤 AI 味/公式味黑名单
  → 分离“原文事实 / 合理猜测 / 还不知道的事”
  → 输出可直接复制的短句（或微观纠偏结论）+ 接下来 2–3 轮分支走法
```

---

## 你可以直接这样问

- **实时接话**：`看一下她刚发的新消息，按我平时口吻怎么回比较自然？`
- **逐句挑刺**：`你看看我刚才回的这几句有没有问题，需要补一句吗？`
- **多轮升温**：`感觉最近老在聊工作，接下来两三轮怎么自然拐到轻松一点的话题？`
- **约线下见面**：`帮我整理一下最近两个月的进度和卡点，打算这月底约她线下见一面`
- **实战演练**：`陪我模拟演练一下约她周末吃饭，你演她，一轮回一句`

---

## 项目结构

```text
chat-wingman/
├── SKILL.md                                # 核心路由与六条硬规矩（69 行，按需渐进加载）
├── references/
│   ├── 01-human-voice-and-blacklist.md     # 真人语感对齐、AI/公式味黑名单与 10 组多风格改写
│   ├── 02-message-review-checklist.md      # 8 类常见聊坏瞬间的逐句挑刺与修正样本
│   ├── 03-next-turns-guidance.md           # 6 类高频日常场景的连续 2–3 轮分支剧本
│   ├── 04-pacing-and-signals.md            # 回复条数判定表、留白节奏与 6 种易误读信号
│   ├── 05-from-chat-to-meetup.md           # 同城/跨城邀约、软拒处理与见面自然接触反馈表
│   ├── 06-evidence-and-safety.md           # 聊天记录防脑补、图片核实、反操控与隐私底线
│   ├── 07-memory-and-profile.md            # 极简建档（MBTI/主观评分/语感）与本机记忆协议
│   └── 08-practice-and-imbalance.md        # 实战模拟演练模式与投入失衡体面降级止损
├── scripts/
│   ├── memory_store.py                     # 零依赖 SQLite 精简记忆脚本（同意门控、可撤销）
│   └── validate_skill.py                   # 零依赖结构与规范校验脚本
├── LICENSE
└── README.md
```

---

## 安装与校验

适用于 Antigravity、Claude Code、Codex、Cursor、OpenClaw 等支持标准 `SKILL.md` 的客户端：

```bash
# Antigravity
git clone https://github.com/Amres-1696/chat-wingman.git ~/.gemini/config/skills/chat-wingman

# Claude Code
git clone https://github.com/Amres-1696/chat-wingman.git ~/.claude/skills/chat-wingman

# Codex
git clone https://github.com/Amres-1696/chat-wingman.git ~/.codex/skills/chat-wingman
```

运行本地完整性校验与查看记忆脚本命令：

```bash
python3 scripts/validate_skill.py
python3 scripts/memory_store.py --help
```

---

## 设计原则

1. **像本人，不套公式**：优先用陈述句、生活切片或单句共鸣自然留话口，不靠每轮硬凑反问句逼对方回复。
2. **微调比说教管用**：少讲宏大理论，直指具体一句话哪儿别扭、要不要补救、下一轮往哪走。
3. **事实和脑补分开**：不凭一个表情包或一次慢回定生死，看不清原图就先核实，不编故事。
4. **互惠比追到更重要**：发完轻关心稳稳立住、敢在高点留白；遇到长期单边失衡懂得降级和体面退出。
5. **不操控、守边界**：不教打压、冷暴力测试或逼迫；对方明确拒绝或表达不适时立刻停止推进。

---

## 致谢与协议

- 本项目采用 [MIT License](LICENSE) 开源。
- `scripts/memory_store.py` 沿用并致谢 [shengjidaguai-china/goutoujunshi](https://github.com/shengjidaguai-china/goutoujunshi)（MIT License，Copyright © 2026 powerycy）；极简建档的主观评分位差视角、首次见面自然接触三态反馈表、模拟演练与投入失衡止损思路亦借鉴其优秀设计。
- 本技能仅作沟通辅助与复盘参考，不保证特定关系结果；严禁用于骚扰、诈骗、操控或违背对方意愿的推进。
