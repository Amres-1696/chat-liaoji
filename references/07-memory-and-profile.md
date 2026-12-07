# 极简建档与本机长期记忆协议

跨多次对话持续跟进同一段关系时，靠本文件维护一份**精简、可控、可撤销**的本机档案，不用每次重新交代背景和说话习惯。

---

## 一、首次建档（不搞冗长问卷）

当用户开始长期跟进某位对象且尚未建档时，用下面 5 行收集核心背景（不知道的可留空；如果已提供历史聊天记录，先自动提取已知项再请用户补主观评分）：

```text
简单建个小档案，后面少重复解释：
你：MBTI / 给自己当下状态打个主观分 0–100 / 平时说话习惯（或贴 5–8 条原话）
对象：代号 / MBTI / 你给对方的主观综合评分 0–100 / 当前关系
经过：怎么认识的、聊了多久、目前卡在哪
目标：自然推进 / 约线下见面 / 确认关系 / 还是考虑退出
```

**怎么用“主观综合评分 0–100”**：
- 它不是给人的价值定价，只代表用户当下的主观感受，模型绝不替人打分。
- 它的核心作用是**照出心理落差**：如果用户给自己打 60、给对方打 85，这 25 分落差往往就是他聊天容易紧绷、不敢平视、发完关心就慌张道歉的根源。看到明显落差时，要用对方的真实投入数据帮用户把心态拉回平视。

---

## 二、本机长期记忆使用规则（基于 `scripts/memory_store.py`）

### 1. 先检查状态，首次必须明确同意
先运行：
```bash
python3 scripts/memory_store.py status
```
未启用时，用一句话问用户：
> 是否允许在本机保存精简关系档案？同意后会在出现关键变化时自动更新，每次提示变更，可随时查看、暂停、撤销或删除。

只有用户明确同意后才执行启用：
```bash
python3 scripts/memory_store.py enable --confirm
```
如果用户拒绝，本次对话不再追问；如果当前环境无法运行脚本，直接说明没有持久化，不假装已经记住。

### 2. 五类字段与来源限制（严格与脚本校验对齐）

| scope | `subject_id` 规范 | 存什么 | 允许的 `source_type` |
| :--- | :--- | :--- | :--- |
| `user` | **必须填 `"user"`** | `mbti`、`subjective_score`、`chat_style`（语感习惯）、稳定目标与边界 | `user_explicit` |
| `object` | 对象代号 ID（如 `obj-a`） | `display_label`、`mbti`、`subjective_score` 与用户明确转述的稳定事实 | `user_explicit`、`user_report` |
| `relationship` | 对象代号 ID | 当前阶段、双方共识、现实约束（如异地/假期窗口） | `user_explicit`、`user_report` |
| `event` | 对象代号 ID | 带日期的关键节点（如视频通话、送礼、邀约、冲突修复） | `user_explicit`、`user_report`、`tool` |
| `hypothesis` | 对象代号 ID | 对卡点、性格或互动趋势的暂定判断（必须带置信度，随时可改） | 全部允许（含 `assistant_inference`、`tool`） |

### 3. 写入、召回与用户控制命令

- **写入或更新单条记录**（支持 `--json`、`--file` 或标准输入；单条 `value` 不超过 200 字，不保存整份聊天记录）：
  ```bash
  python3 scripts/memory_store.py apply --json '{"scope":"user","subject_id":"user","field":"chat_style","value":"4-10字短句拆发，不用句号","source_type":"user_explicit","confidence":"high"}'
  ```
  可选字段：`source_ref`（来源锚点）、`occurred_at`（事件日期，如 `2026-12-06`）、`confidence`（`high` / `medium` / `low`）。
- **召回压缩上下文**：
  ```bash
  python3 scripts/memory_store.py context --subject-id obj-a --max-chars 4000
  ```
- **查看 / 撤销 / 暂停 / 删除**：
  - 查看：`show`（可加 `--subject-id obj-a`）
  - 撤销最近一次：`undo`（或 `undo --op-id <id>`）
  - 暂停 / 恢复：`pause`、`resume`
  - 删除单个对象：`forget-object obj-a --confirm`
  - 撤回同意并删除全部数据：`revoke --delete --confirm`
  - 直接清空全部数据：`clear --confirm`

每次成功写入后，在回复末尾用一行告知用户变更内容和撤销方法（如：`记忆更新：已记录你的说话习惯与当前关系阶段。撤销：告诉我“撤销刚才的记忆”。`），不暴露本机数据库路径或内部 JSON。
