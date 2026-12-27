# AI Collab Calibration

A portable Markdown skill for deciding when to ask, when to act, and how to retire an outdated rule.

当助手反复问已经答过的问题，或一直执行撤销过的要求，可以用这套 Skill 找出是哪一步出了错。它提供协作流程、空白登记册和 24 个合成案例。规则保存在使用者自己选定的位置。

## 用一次小任务试试

1. 打开 [SKILL.md](skills/ai-collab-calibration/SKILL.md)。支持目录式 Skill 的工具可以按各自说明加载整个 `skills/ai-collab-calibration/` 文件夹，保留相邻的 `references/`。
2. 在有文件读取能力的助手里显式指定这份入口。先用一个空的练习目录，无需接入个人知识库。
3. 分别开两个新会话，给出下面两条请求。检查实际产物和提问次数。

| 请求 | 期望行为 |
|---|---|
| “给用户写一封上线通知。” | 先确认产品和已上线的功能，避免虚构 |
| “给试用用户写一段 60 字内的通知，说明画板今天新增 PNG 导出，纯文本，保存到 notice.txt。” | 写入指定文件，回读确认内容和字数 |

## 如何让一条规则失效

将[空登记册](skills/ai-collab-calibration/references/store-template.md)复制到仓库之外的私人目录，明确告诉助手它的位置。把一条只适用于写公告的格式偏好列为候选。确认范围后设为 `active`，再停用为 `disabled`。在新任务里同时给出旧材料，观察助手是否仍错误沿用偏好。

- [规则操作](skills/ai-collab-calibration/references/rules.md)解释候选、确认、冲突与撤销。
- [任务执行](skills/ai-collab-calibration/references/task-execution.md)说明如何处理插话、停滞和交接。
- [故障诊断](skills/ai-collab-calibration/references/diagnosis.md)帮助区分记录缺失、检索失败和执行错误。
- [行为验收](evals/cases.md)提供正反例。评测时只把输入给被测助手，独立检查结果。

运行 `python check.py` 可检查入口、引用和案例编号。它无法证明某款客户端会自动发现 Skill，或模型在真实对话中一定遵守规则。

## 使用边界

这是提示与人工检查流程。它不训练模型、不常驻后台、不授予文件权限。不要把私人登记册、原始聊天或执行记录提交到公开仓库。停用时移除宿主中的 Skill 引用即可，私人登记册由你自行保管。

开发与整理使用了 AI 工具。设计借鉴见 [SOURCES.md](SOURCES.md)。本仓库原创内容使用 [MIT](LICENSE)。
