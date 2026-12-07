# Chat Wingman

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![SKILL.md](https://img.shields.io/badge/SKILL.md-63%20lines-brightgreen)](./SKILL.md)
[![Architecture](https://img.shields.io/badge/Architecture-Fast%2FDeep%20Dual--Path-blue)](#核心架构状态快照--快慢双通道)

> **一个坐你旁边的微信聊天副驾：不灌鸡汤、不套“吐槽+反问”公式，用「状态快照 + 快慢双通道」把日常 token 消耗压到最低，只帮你把话说得像本人、挑出细小毛病、带顺接下来两三轮。**

---

## 一眼看懂区别：普通 AI vs Chat Wingman

市面上大多数 AI 写聊天回复，哪怕改成了短句，骨子里还是套着**“1 句情绪共鸣 + 1 句机械反问”**的公式。一发出去对方就能感觉到你在“完成回复任务”。

| 对方发来的消息 | 常见 AI 套公式写法 | Chat Wingman 风格（像真人、不硬问） |
| :--- | :--- | :--- |
| 剪了个新发型，感觉有点剪短了[捂脸] | `理发师是不是又没听懂修一点点`<br>`让我看看翻车到啥程度` *(踩痛点+硬要照片)* | `理发师是不是又没听懂修一点点`<br>*(1 句戳中笑点就停，不画蛇添足)* |
| 刚看完那部新电影，一般般，没网上吹得那么神 | `现在的电影营销确实太重了，你觉得哪里不好看呀？` *(讲大道理+查户口)* | `好家伙帮我避雷了`<br>`本来还打算周末去看呢` *(零问号，带出自己计划自然留话口)* |
| 朋友拉我去露营，但我其实不太爱晒太阳 | `哈哈哈哈听着就热`<br>`那你最后答应了没` *(机械盘问结果)* | `哈哈哈哈大太阳露营纯受罪`<br>`坐帐篷里蒸桑拿` *(补画面共鸣，对方自然接茬)* |
| 哈哈哈哈 *(只回了一句笑声)* | `看来戳中你笑点了，今天心情不错吧？` *(强行抢最后一条)* | *直接停手留白，或只回一个偷笑表情包* |

---

## 核心架构：状态快照 + 快慢双通道

为了兼顾**架构完整**与**日常省 token**，`Chat Wingman` 把所有能力收敛进 5 份高内聚参考文件，并按调用频次物理拆成快、深两条通道：

```text
                ┌──────────────────────────────────────────┐
                │   统一状态快照（开场/关键转折更新 1 次）   │
                │   当前阶段 + 用户语感习惯 + 对象偏好/雷区   │
                └────────────────────┬─────────────────────┘
                                     │
              ┌──────────────────────┴──────────────────────┐
              ▼                                             ▼
    【快通道 fast/ · 80% 日常】                   【深通道 deep/ · 20% 关键节点】
    实时接话 / 逐句挑刺 / 多轮走势 / 留白          阶段诊断 / 约线下见面 / 演练 / 止损
    复用快照，最多读 1 份快查手册，不写库           按需读 1 份深度文档，更新阶段与记忆
```

- **快通道（`references/fast/`）**：首次对齐 5 个关键问题建好快照后（急着回消息时先救火再补问），日常喊“看一下新消息”或“刚回的有问题吗”，完全不加载 `deep/` 文档，也不重复发问卷，极速且省 token。
- **深通道（`references/deep/`）**：只在长记录复盘、准备约见面、模拟过招或评估失衡止损时触发，避免平时白白浪费上下文。
- **逐句挑刺实操预览**：
  ```text
  结论：有点小别扭，但完全没翻车，千万别去解释或道歉。
  - 做得好的点：顺着她的逛街话题聊得很有画面感，语气很松弛。
  - 最该改的点：你把两套思路拼成了 4 条陈述句，最后一句又把她拉回了明天的加班焦虑里。
  - 下一步：回一个顺毛表情包直接停手，把上午的时间留给她，等晚上再聊。
  ```

---

## 使用前置条件（很关键）

Chat Wingman 的核心是**模仿你的真实说话风格 + 做逐句微观纠偏**，必须看到真实聊天记录才能发挥效果。支持三种方式：

1. **接入本机聊天 MCP 服务器（强烈推荐，实时陪跑最顺手）**
   - 在 Antigravity / Claude Code / Codex / Cursor 等客户端配置只读的聊天读取类 MCP（如本机微信 MCP）后，Agent 可直接按需拉取最新消息、统计、表情包和图片，说一句 `看一下新消息` 即可，不用反复复制粘贴。
   - *说明：本仓库只提供纯文本 Skill 规则与本地记忆脚本，**不包含**聊天软件解密或导出工具，MCP 需由用户自行配置并注意本机隐私。*
2. **直接粘贴文字或上传截图（零配置，开箱即用）**
   - 首次贴 **5–8 条你平时的原话** 对齐语感，日常直接复制最近 1–2 屏聊天或丢截图即可。
3. **提供你自己导出的聊天记录文件（适合深通道阶段复盘）**
   - 做跨月进度梳理、提炼对方偏好/雷区、规划线下见面时，可直接让 Agent 读取本机已导出的文本或 JSON 记录。

---

## 仓库结构

```text
chat-wingman/
├── SKILL.md                             # 63 行总控：状态快照 + 快慢双通道分流 + 6 条硬规矩
├── references/
│   ├── fast/                            # 快通道（日常高频，极省 token）
│   │   ├── voice-and-review.md          # 语感对齐、AI/公式味黑名单、10 组改写 + 逐句挑刺清单
│   │   └── turns-and-pacing.md          # 6 类场景多轮走势 + 回复条数判定 + 留白与易误读信号
│   └── deep/                            # 深通道（低频关键节点按需加载，平时 0 开销）
│       ├── stage-and-evidence.md        # 5 阶段关系状态机 + 聊天记录防脑补 + 安全底线
│       ├── meetup-and-practice.md       # 同城/跨城邀约 + 见面自然接触反馈表 + 模拟过招演练
│       └── memory-and-stoploss.md       # 极简建档（MBTI/主观评分）+ 记忆脚本协议 + 失衡止损
├── scripts/
│   ├── memory_store.py                  # 零依赖独立 SQLite 记忆（同意门控、可撤销、不撞库）
│   └── validate_skill.py                # 零依赖结构、跨引用与行数漂移校验脚本
├── LICENSE
└── README.md
```

---

## 安装与使用

兼容 Antigravity、Claude Code、Codex、Cursor、OpenClaw 等支持标准 `SKILL.md` 的 Agent 客户端：

```bash
# Antigravity
git clone https://github.com/Amres-1696/chat-wingman.git ~/.gemini/config/skills/chat-wingman

# Claude Code
git clone https://github.com/Amres-1696/chat-wingman.git ~/.claude/skills/chat-wingman

# Codex
git clone https://github.com/Amres-1696/chat-wingman.git ~/.codex/skills/chat-wingman
```

日常直接用自然语言唤起：
- `看一下新消息，按我平时口吻怎么回`（走快通道）
- `帮我看看刚才回的这几句有没有问题`（走快通道）
- `整理一下最近两个月的进度，看看卡在哪个阶段`（走深通道）
- `陪我演练一下约她周末吃饭，你演她，一轮回一句`（走深通道）

本地自检：

```bash
python3 scripts/validate_skill.py
python3 scripts/memory_store.py --help
```

---

## 开源致谢与边界

- 采用 [MIT License](LICENSE) 开源。
- 本机记忆脚本 `scripts/memory_store.py` 沿用并致谢 [shengjidaguai-china/goutoujunshi](https://github.com/shengjidaguai-china/goutoujunshi)（MIT License，Copyright © 2026 powerycy，本仓库已将其存储路径与环境变量独立隔离为 `chat-wingman`）；主观评分落差视角、自然接触反馈表、模拟演练与投入失衡止损思路亦受其启发。
- 仅用于日常沟通辅助与自我复盘，不提供打压、冷暴力测试、诱导嫉妒或违背对方意愿的操控手段；对方明确拒绝时立刻停止推进。
