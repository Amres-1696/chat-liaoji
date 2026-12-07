# Chat Liaoji · 聊天僚机

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![SKILL.md](https://img.shields.io/badge/SKILL.md-66%20lines-brightgreen)](./SKILL.md)

一个面向**恋爱与暧昧聊天**的轻量 Agent Skill（聊天参谋，不是自动回消息机器人）。它照着你平时的说话语气给回复参考，不灌鸡汤，也不每句都硬凑反问；平时大部分时候走轻量快通道省 Token，主要帮你出主意、给刚发出去的话挑挑刺，顺便理清后面两三轮怎么聊、什么时候约见面。

![Chat Liaoji vs 普通 AI 聊天风格对比](./assets/social-preview.png)

> 部分思路和本地记忆脚本来自开源项目「狗头军师」（[shengjidaguai-china/goutoujunshi](https://github.com/shengjidaguai-china/goutoujunshi)）。在它的基础上删掉了平时用不上的重模块，专注在日常聊天参谋和关系推进这一块，把体积和 Token 消耗压低了一些。

---

## 普通 AI vs Chat Liaoji

平时让 AI 帮想怎么回对象消息，哪怕要求说短句，十有八九还是“先接一句，再反问一句”，发出去很像在硬聊。

| 对方发来的消息 | 常见 AI 写法 | Chat Liaoji（像真人、不硬问） |
| :--- | :--- | :--- |
| 剪了个新发型，感觉有点剪短了[捂脸] | `理发师是不是又没听懂修一点点`<br>`让我看看翻车到啥程度` *(踩痛点+硬要照片)* | `理发师是不是又没听懂修一点点`<br>*(一句够了，说完就停)* |
| 刚看完那部新电影，一般般，没网上吹得那么神 | `现在的电影营销确实太重了，你觉得哪里不好看呀？` *(讲大道理+查户口)* | `好家伙帮我避雷了`<br>`本来还打算周末去看呢` *(不带问号，顺手带出自己计划)* |
| 朋友拉我去露营，但我其实不太爱晒太阳 | `哈哈哈哈听着就热`<br>`那你最后答应了没` *(机械盘问结果)* | `哈哈哈哈大太阳露营纯受罪`<br>`坐帐篷里蒸桑拿` *(顺着补个画面，等对方自己接)* |
| 哈哈哈哈 *(只回了一句笑声)* | `看来戳中你笑点了，今天心情不错吧？` *(强行抢最后一条)* | *直接停手留白，或者回个表情包* |

---

## 安装

支持 Antigravity、Claude Code、Cursor、Codex、OpenClaw 等兼容 `SKILL.md` 的客户端：

```bash
# skills CLI
npx skills add Amres-1696/chat-liaoji

# Antigravity
git clone https://github.com/Amres-1696/chat-liaoji.git ~/.gemini/config/skills/chat-liaoji

# Claude Code
git clone https://github.com/Amres-1696/chat-liaoji.git ~/.claude/skills/chat-liaoji

# Codex
git clone https://github.com/Amres-1696/chat-liaoji.git ~/.codex/skills/chat-liaoji

# Cursor
git clone https://github.com/Amres-1696/chat-liaoji.git ~/.cursor/skills/chat-liaoji
```

**不用命令行 / 只用网页版 AI（ChatGPT、Claude、DeepSeek、豆包等）**：  
点右上角 `Code -> Download ZIP` 下载，把 `SKILL.md` 和 `references/fast/` 里的两个文件直接拖进对话框，让它照着这几个文件回就行。

---

## 怎么用

得先让它看到你平时怎么说话，它给的回复参考才像你：

- **直接贴文字或截图（不用折腾）**：第一次随便贴 5–8 句你平时的原话，后面每次复制最近一两屏记录，或者直接丢张截图进去就行。
- **配了本机微信 MCP（最省事）**：如果客户端已经接了只读的微信 MCP，平时说一句 `看一下新消息` 就行，省得来回复制粘贴。*（本仓库不包含聊天记录导出或解密工具，MCP 需自行配置。）*
- **做长周期复盘**：可以把你自己导出的文本或 JSON 聊天记录直接丢给它读。

![Chat Liaoji 实时接话与逐句挑刺效果预览](./assets/demo-workflow.png)

装好后直接对话就行：
- `看一下新消息，按我平时口吻怎么回`（快通道：实时接话）
- `帮我看看刚才回的这几句有没有问题`（快通道：逐句挑刺）
- `她只回了个哈哈哈哈，要不要接？`（快通道：留白判断）
- `整理一下最近两个月的进度，看看卡在哪个阶段`（深通道：长记录复盘）
- `陪我演练一下约她周末吃饭，你演她，一轮回一句`（深通道：模拟过招）

<details>
<summary>首次接手一段关系会先问 5 个问题（急着回消息可直接跳过）</summary>

<br />

光看聊天记录看不出你的真实目标、同城异地和心理落差，所以第一次接手时会先问几句记下来，后面就不反复问了：

```text
1. 你们信息：你和对象的 MBTI / 你给彼此的主观综合评分 0–100
2. 真实目标：自然推进 / 约线下见面 / 确认关系 / 还是犹豫要不要降级止损
3. 现实条件：同城还是异地？近期能不能腾出时间线下见面？
4. 沟通偏好：你更想偏稳健自然，还是稍微主动/敢轻撩一点？
5. 聊天样本：（若未接 MCP 且未贴记录）随便贴 5–8 条你平时的原话 + 最近一屏对话
```

如果对方刚发消息你急着回，直接说一句“**急着回这句**”，它会先给一组马上能发的话，发完再补问。

</details>

---

## 为什么省 Token

主指令 `SKILL.md` 只有 **66 行**，其余内容放在 5 份参考文档里，按平时用得频不频繁拆成了两条路：

```text
                ┌────────────────────────────────────────────┐
                │   会话状态快照 ↔ 本地 SQLite 记忆           │
                │   新对话开头读 1 次；聊出重要新信息顺手记    │
                └─────────────────────┬──────────────────────┘
                                      │
              ┌───────────────────────┴───────────────────────┐
              ▼                                               ▼
    【快通道 fast/ · 80% 日常】                    【深通道 deep/ · 20% 关键节点】
    实时接话 / 逐句挑刺 / 多轮走势 / 留白           阶段诊断 / 约线下见面 / 演练 / 止损
    复用快照 + 最多读 1 份快查；有重要信息顺手记     按需读 1 份深度文档，建档或更新阶段
```

- **快通道（`references/fast/`）**：新对话第一轮从本地 SQLite 读一次放进快照，同一场对话后面不再重复读；平时闲聊不写库，只有聊出新偏好、雷区、具体放假时间或见面进展时，才顺手记一条，并告诉你怎么撤销。
- **深通道（`references/deep/`）**：平时不加载，只有做阶段复盘、约线下见面、模拟演练或评估止损时才按需读对应的一份文档。

<details>
<summary>仓库结构与本地自检</summary>

```text
chat-liaoji/
├── SKILL.md                             # 66 行主指令：状态快照、快慢分流和 6 条规矩
├── assets/                              # README 配图与社交预览图
│   ├── social-preview.png
│   └── demo-workflow.png
├── references/
│   ├── fast/                            # 快通道（日常高频，省 Token）
│   │   ├── voice-and-review.md          # 语感对齐、AI 味黑名单、10 组改写和逐句挑刺
│   │   └── turns-and-pacing.md          # 6 类场景多轮走势、回复条数、留白和易误读信号
│   └── deep/                            # 深通道（关键节点按需加载，平时不读）
│       ├── stage-and-evidence.md        # 5 阶段状态判断、聊天记录防脑补和底线
│       ├── meetup-and-practice.md       # 同城/跨城邀约、见面接触反馈表和模拟演练
│       └── memory-and-stoploss.md       # 极简建档、本地记忆用法和失衡止损
├── scripts/
│   ├── memory_store.py                  # 本地 SQLite 记忆脚本（需同意才启用，可撤销，独立存库）
│   └── validate_skill.py                # 本地校验脚本（查目录、引用和行数）
├── LICENSE
└── README.md
```

本地自检：

```bash
python3 scripts/validate_skill.py
python3 scripts/memory_store.py --help
```

</details>

---

## 致谢与边界

- [MIT License](LICENSE) 开源。
- **致谢上游**：本项目有部分思路和脚本来自 **「狗头军师」**（[shengjidaguai-china/goutoujunshi](https://github.com/shengjidaguai-china/goutoujunshi)，MIT License，Copyright © 2026 powerycy）：
  - 本地记忆脚本 `scripts/memory_store.py` 沿用自「狗头军师」，这里把存储路径和环境变量独立改成了 `chat-liaoji`，不会撞库；
  - 首次建档里的 MBTI 和 0–100 主观评分、急着回消息先救火、见面时的肢体接触反馈表、模拟过招演练，还有单边投入太多时的止损思路，也都是受它启发。
- 仅用于日常沟通辅助和复盘，不教打压、冷暴力测试、诱导嫉妒，也不纠缠已明确拒绝的人。
