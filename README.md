# Chat Wingman

一个面向真实微信/即时通讯聊天的轻量级实战 Agent Skill——把**微观聊天纠偏**与**可控关系档案/演练/止损**结合在一起，不做大百科，只保留日常真能用上的东西。

## 解决什么问题

1. **接话像本人、不套公式**：先照抄用户平时的字数、拆句、口癖和表情习惯，严禁书面鸡汤腔和“一句吐槽 + 一句机械反问”的 AI 公式。
2. **逐句挑刺与微调**：直接指出刚发出去的几句话里哪儿别扭（主语跳变、把对方拉回烦心事、查户口、过度道歉、抢最后一条），并说明要不要补救。
3. **接下来 2–3 轮怎么聊**：给出 6 类常见场景下对方回 A/B/C 后的连续走势，以及留白节奏与易误读信号对照。
4. **线上转线下 + 实战演练 + 止损**：提供低压力邀约、首次见面自然接触三态反馈表、一轮一轮模拟过招，以及单边投入失衡时的降级与体面退出方案。
5. **本机可控精简记忆**：内置零依赖 SQLite 记忆脚本（需用户首次同意才启用，支持随时查看、撤销、暂停和删除），跨对话记住用户语感习惯与关系关键节点。

---

## 目录结构

```text
chat-wingman/
├── SKILL.md                                # 主指令（五类高频场景路由 + 六条硬规矩）
├── references/
│   ├── 01-human-voice-and-blacklist.md     # 真人语感对齐、AI/公式味黑名单与 10 组改写
│   ├── 02-message-review-checklist.md      # 8 类常见聊坏瞬间的逐句挑刺与修正样本
│   ├── 03-next-turns-guidance.md           # 6 类高频日常场景的连续 2–3 轮分支剧本
│   ├── 04-pacing-and-signals.md            # 回复条数判定表、留白节奏与 6 种易误读信号
│   ├── 05-from-chat-to-meetup.md           # 同城/跨城邀约、软拒处理与见面自然接触反馈表
│   ├── 06-evidence-and-safety.md           # 聊天记录防脑补、图片核实、反操控与隐私底线
│   ├── 07-memory-and-profile.md            # 极简建档（MBTI/主观评分/语感）与本机记忆协议
│   └── 08-practice-and-imbalance.md        # 实战模拟演练模式与投入失衡体面降级止损
├── scripts/
│   ├── memory_store.py                     # 零依赖 SQLite 精简记忆脚本（同意门控、可撤销）
│   └── validate_skill.py                   # 零依赖结构校验脚本
├── LICENSE
└── README.md
```

---

## 安装与校验

适用于 Antigravity、Claude Code、Codex、Cursor、OpenClaw 等支持标准 `SKILL.md` 的客户端：

```bash
# Antigravity 示例
git clone https://github.com/Amres-1696/chat-wingman.git ~/.gemini/config/skills/chat-wingman

# Claude Code 示例
git clone https://github.com/Amres-1696/chat-wingman.git ~/.claude/skills/chat-wingman
```

运行本地校验与记忆脚本帮助：

```bash
python3 scripts/validate_skill.py
python3 scripts/memory_store.py --help
```

---

## 致谢与协议

- 本项目采用 [MIT License](LICENSE) 开源。
- `scripts/memory_store.py` 沿用并致谢 [goutoujunshi](https://github.com/powerycy)（MIT License，Copyright © 2026 powerycy）；建档主观评分、自然接触反馈表、模拟演练与投入失衡止损思路亦借鉴其优秀设计。
- 仅用于日常沟通辅助与复盘参考，不提供打压、冷暴力测试、操控或违背对方意愿的推进策略。
