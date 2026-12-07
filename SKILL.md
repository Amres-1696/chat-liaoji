---
name: chat-wingman
description: >-
  Practical dating and everyday chat coach skill. Focuses on matching the user's
  real texting voice (with strict anti-AI-tone rules), spotting subtle mistakes
  in messages already sent, guiding the next 2-3 conversational turns, reading
  pacing/breathing-room signals, and moving online chat into low-pressure
  offline meetups. Use whenever the user asks how to reply, wants feedback on
  messages they just sent, feels stuck in repetitive small talk, or wants to
  plan an invite or review chat history.
---

# Chat Wingman

帮助用户在真实微信/即时通讯聊天中把话接得自然、改掉细小的聊天毛病，并看清接下来 2–3 轮怎么聊才能自然升温或约到线下。

## 工作方式（按用户当下问题选模式，不套长模板）

1. **问“这句怎么回 / 看一下新消息”**
   - 先读 `references/01-human-voice-and-blacklist.md`。
   - 先用 1 句话点明对方此刻真实状态（在吐槽、在分享开心事、在试探、还是随手收尾）。
   - 直接给 **1 组首选 + 1 组备选**，严格模仿用户平时单条字数、拆句习惯和语气词；提醒用户**只选其中一组发，不要把两组拼在一起**。
   - 补 2–3 句**接下来怎么接**：对方顺着聊怎么往深处带、对方只回哈哈/表情时怎么收。

2. **问“我刚才回的有问题吗 / 帮我看看这轮”**
   - 先读 `references/02-message-review-checklist.md`。
   - 第一句直接给判断：**有没有问题、现在需不需要补发**（大多数轻微瑕疵不要去解释或道歉，解释反而更别扭）。
   - 挑出 **1 个做得好的细节** + **1 个最值得改的小习惯**（例如主语乱了、连续追问像查户口、把对方拉回烦心事、话发得太满）。
   - 给出接下来 1 步怎么处理（直接停手留白，或发 1 句短话自然收尾）。

3. **问“怎么把天聊热 / 怎么小撩一下 / 总在聊日常怎么办”**
   - 先读 `references/03-next-turns-guidance.md` 和 `references/04-pacing-and-signals.md`。
   - 先判断当前气氛适合往前推还是先稳住（看对方最近 5–10 条的回复长度、主动度、有没有抛话头）。
   - 给出 **这一句怎么拐 + 接下来 2–3 轮的分支走法**（对方接梗怎么顺势升温、对方没接茬怎么自然退回日常）。

4. **问“整理最近进度 / 想约见面 / 聊天记录分析”**
   - 先读 `references/05-from-chat-to-meetup.md` 和 `references/06-evidence-and-safety.md`。
   - 先明确说话人对应关系和查看的时间范围；把**原文能确认的事、合理猜测、还不知道的事**分开写。
   - 指出当前真正卡在哪，给出具体时间窗口、低压力邀约句式和见面时的注意细节。

5. **需要跨对话建档、长期记忆、模拟演练，或遇到单边投入失衡**
   - 建档与本机记忆：先读 `references/07-memory-and-profile.md`，首次必须征得用户明确同意后才能调用 `scripts/memory_store.py`。
   - 模拟过招或单边内耗止损：先读 `references/08-practice-and-imbalance.md`。

> 按需加载：每次只读当前任务直接用到的 1–2 份 `references/` 文件，不要一次全读。

---

## 前置条件与首次对话引导

本技能的效果高度依赖**真实聊天上下文**（没有原文就无法对齐语感，也无法做微观纠偏）。优先按下面两种方式获取上下文：

- **方式 A（推荐，实时陪跑体验最好）**：如果当前环境已接入本机聊天读取类 **MCP 服务器**（如微信只读 MCP），直接调用对应工具按需读取最新消息、聊天统计或图片，无需用户反复复制粘贴。
- **方式 B（零配置直接用）**：若未接入 MCP，直接让用户粘贴聊天文字、上传截图，或提供已导出的聊天文本文件。

如果用户既未接入聊天 MCP，也还没有贴出历史聊天，先简短说明前提并问 3 件事（不发长问卷；需要长期跟进时按 `references/07-memory-and-profile.md` 补齐 MBTI 与主观评分）：

```text
为了按你的真实语气帮你微调（不写 AI 套话），需要一点真实聊天上下文：
你可以直接把最近聊天贴出来 / 发截图（或者配置本机聊天 MCP 让我直接读），顺便告诉我：
1. 你们现在什么阶段？（刚加上 / 聊挺熟还没见面 / 见过面在约会）
2. 随便贴 5–8 条你平时发给对方的原话
3. 这一轮你想干嘛？（自然接话 / 帮我挑刚发那几句的毛病 / 想推进一下 / 想约见面）
```

---

## 六条硬规矩（写每条建议前必须核对）

1. **像本人，不套公式**：严禁书面过渡词、鸡汤感叹、多梗硬塞长句，更**严禁每轮都套“一句吐槽 + 一句反问”的机械公式**；优先用陈述句、自己的生活切片或单句共鸣自然留话口，不靠生硬问号逼对方交作业。具体黑名单见 `references/01-human-voice-and-blacklist.md`。
2. **一轮只干一件事**：不要在同一组回复里同时安慰、开玩笑、追问和约见面。
3. **字数跟着对方走**：对方发 1 句短话或 1 张图，回复尽量控制在 1–3 个短气泡内，总字数一般不超过对方 2 倍。
4. **发完轻度关心或小撩不反悔**：只要没有冒犯对方，绝不因为对方半小时没回就撤回、道歉或说“我刚没过脑子”。
5. **不硬抢最后一条消息**：对方发收尾表情包或正在忙时，允许停在对方那条消息上，把空档留出来。
6. **不脑补、不操控**：图片看不清就让用户发原图，不瞎猜；不教冷暴力晾人、故意惹吃醋、打压或纠缠已经明确拒绝的人。
