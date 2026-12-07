# Chat Wingman

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![SKILL.md](https://img.shields.io/badge/SKILL.md-75%20lines-brightgreen)](./SKILL.md)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-blue)](#安装与使用)

> **一个坐你旁边的微信聊天副驾：不灌鸡汤、不套“吐槽+反问”公式，只帮你把话说得像本人、挑出细小毛病、带顺接下来两三轮。**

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

## 我们专门解决的四个微观痛点

1. **先抄你的说话习惯，再起草回复**
   看你最近发过的几条原话，对齐单条字数、拆句节奏、标点（微信很多人根本不用句号）和口癖，内置明确的黑名单，堵死“公众号鸡汤腔”和“机械反问公式”。
2. **逐句挑刺复盘（比直接代聊更有用）**
   问一句“我刚回的有问题吗”，直接给你看实操效果：
   ```text
   结论：有点小别扭，但完全没翻车，千万别去解释或道歉。
   - 做得好的点：顺着她的逛街话题聊得很有画面感，语气很松弛。
   - 最该改的点：你把两套思路拼成了 4 条陈述句，最后一句又把她拉回了明天的加班焦虑里。
   - 下一步：回一个顺毛表情包直接停手，把上午的时间留给她，等晚上再聊。
   ```
3. **不止给这一句，更给接下来 2–3 轮怎么拐**
   聊熟了却总停在工作、天气、吐槽？针对美食、加班、发照片、聊感情观等 6 类高频日常，直接给出**对方回 A / B / C 后的多轮走势**，把“聊事”自然拐向“聊你和我”，再落到低压力线下见面。
4. **攻守兼备：可演练、可记档案、也懂止损**
   支持重要邀约前的一轮一轮模拟过招；内置同意门控的本机 SQLite 精简档案（可记住你的语感习惯与主观评分落差）；遇到长期单边付出时，明确给出降级投入与体面退出方案。

---

## 和传统百科型情感 Skill 的定位分工

两者并不冲突，只是切入点不同：

- **百科型情感 Skill**（如 `goutoujunshi`）：像一本完整的**关系顾问百科**，覆盖亲密关系心理学、婚姻家庭、冲突修复与全生命周期决策。
- **Chat Wingman**：像一位**日常实战副驾**，主指令仅 75 行、上下文极轻，专攻高频聊天里的微观细节修正、去公式化接话、留白节奏与线上转线下破局。

---

## 使用前置条件（很关键）

Chat Wingman 的核心价值是**模仿你的真实说话风格 + 做逐句微观纠偏**，因此它**必须能看到你和对方的真实聊天记录**才能发挥效果。支持三种给上下文的方式：

1. **接入本机聊天 MCP 服务器（强烈推荐，实时陪跑最顺手）**
   - 如果你在 Antigravity / Claude Code / Codex / Cursor 等客户端配置了只读的聊天读取类 MCP（例如本机微信 MCP 服务器），Agent 可以直接按需拉取最新消息、聊天统计、表情包和图片。
   - 体验上只需说一句 `看一下新消息` 或 `帮我看看刚才回的有问题吗`，不用来回复制粘贴。
   - *说明：本仓库只提供纯文本 Skill 规则与本地记忆脚本，**不包含**聊天软件解密或导出工具，MCP 需由用户自行配置并注意本机数据隐私。*
2. **直接粘贴文字或上传聊天截图（零配置，开箱即用）**
   - 没配 MCP 也完全能用：首次贴 **5–8 条你平时的原话** 让我对齐语感，日常直接把最近 1–2 屏聊天文字复制进来或丢截图即可。
3. **提供你自己导出的聊天记录文件（适合阶段复盘）**
   - 做跨月进度梳理、提炼对方偏好/雷区、规划线下见面时，可直接让 Agent 读取你本机已导出的文本或 JSON 记录。

---

## 仓库结构

```text
chat-wingman/
├── SKILL.md                                # 75 行轻量路由与六条硬规矩
├── references/
│   ├── 01-human-voice-and-blacklist.md     # 语感对齐规则、AI/公式味黑名单与 10 组改写
│   ├── 02-message-review-checklist.md      # 8 类常见聊坏瞬间的逐句挑刺清单
│   ├── 03-next-turns-guidance.md           # 6 类日常场景的连续 2–3 轮分支走势
│   ├── 04-pacing-and-signals.md            # 回复条数判定、留白判断与 6 种易误读信号
│   ├── 05-from-chat-to-meetup.md           # 同城/跨城低压力邀约与见面自然接触反馈表
│   ├── 06-evidence-and-safety.md           # 聊天记录防脑补、图片核实、反操控与隐私底线
│   ├── 07-memory-and-profile.md            # 极简建档（MBTI/主观评分/语感）与记忆协议
│   └── 08-practice-and-imbalance.md        # 模拟过招演练与单边投入失衡止损
├── scripts/
│   ├── memory_store.py                     # 零依赖 SQLite 精简记忆（同意门控、可撤销）
│   └── validate_skill.py                   # 零依赖结构校验脚本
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

日常直接用自然语言唤起即可：
- `看一下新消息，按我平时口吻怎么回`
- `帮我看看刚才回的这几句有没有问题`
- `老在聊日常，接下来两三轮怎么自然升温`
- `陪我演练一下约她周末吃饭，你演她，一轮回一句`

本地自检：

```bash
python3 scripts/validate_skill.py
python3 scripts/memory_store.py --help
```

---

## 开源致谢与边界

- 采用 [MIT License](LICENSE) 开源。
- 本机记忆脚本 `scripts/memory_store.py` 沿用并致谢 [shengjidaguai-china/goutoujunshi](https://github.com/shengjidaguai-china/goutoujunshi)（MIT License，Copyright © 2026 powerycy）；主观评分落差视角、自然接触反馈表、模拟演练与投入失衡止损思路亦受其启发。
- 仅用于日常沟通辅助与自我复盘，不提供打压、冷暴力测试、诱导嫉妒或违背对方意愿的操控手段；对方明确拒绝时立刻停止推进。
