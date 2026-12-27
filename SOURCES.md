# 定向来源核查（2026-10-11）

只核查用户给出的三个项目，未做全市场审计。以只读 Git 浅克隆的提交为准，未运行上游代码、未安装依赖或修改源码。本项目通用指令根据需求独立撰写，不复制下列正文或代码；下列设计不宣称原创或市场唯一。

| 项目／固定版本 | 具体实现 | 许可证证据 | 本版边界 |
|---|---|---|---|
| [mattpocock/skills @ 49dd158](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336) | `skills/productivity/grill-me/SKILL.md` 只转调 `grilling`；[grilling](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/productivity/grilling/SKILL.md) 使用决策树与轮次访谈 | [根 LICENSE：MIT，Matt Pocock](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE) | 借鉴带建议的访谈；不采用问完整树与结束再确认的默认要求。加入当前下一步充分即停的判据 |
| [pskoett/pskoett-ai-skills @ 5a836dc](https://github.com/pskoett/pskoett-ai-skills/tree/5a836dc7163da6799fe34ed4283da6d7f0358f14) | [self-improvement](https://github.com/pskoett/pskoett-ai-skills/blob/5a836dc7163da6799fe34ed4283da6d7f0358f14/skills/self-improvement/SKILL.md) 记录纠正、查重复模式，带重复次数／任务数／时间窗晋升条件 | 根目录无 LICENSE；[agent-plugin/LICENSE](https://github.com/pskoett/pskoett-ai-skills/blob/5a836dc7163da6799fe34ed4283da6d7f0358f14/agent-plugin/LICENSE) 与 `plugin/LICENSE` 为 MIT，Peter Skøtt Pedersen。两个 self-improvement 副本 SHA256 同为 `8CA220CE596F28442B588E4A435ADB493C42078A786E1B9A53BD69D7EAE072D0` | 借鉴来源与重复记录；频次仅提出候选，逐条明确确认才晋升。若将来复制文件，应选有许可覆盖的插件目录并保留声明，不能据此宣布整个仓库所有素材均 MIT |
| [liza-studio/skillmem @ 70161ec](https://github.com/liza-studio/skillmem/tree/70161ecc35d41d800490e91ca1cf520780c6c14e) | [Skill 入口](https://github.com/liza-studio/skillmem/blob/70161ecc35d41d800490e91ca1cf520780c6c14e/skills/skillmem/SKILL.md)、`skillmem/cli.py` 的 trust／untrust 与 archive／restore、`storage.py` 的来源与历史 | [根 LICENSE：Apache-2.0，Liza Studio](https://github.com/liza-studio/skillmem/blob/70161ecc35d41d800490e91ca1cf520780c6c14e/LICENSE) | 借鉴候选数据与用户信任分离、历史修订；不引入 SQLite／MCP／Hook，也不声称复刻其所有信任保证 |

当前真实缺口：可编辑文件主脑中的用户逐条确认、撤销优先于旧素材、直接编辑后的范围检查、重复协作错误按环节定位、正反行为验收。它们是本项目的组合取舍，仍需真实自用反馈，不能仅凭描述证明差异化效果。

本仓库原创内容使用 [MIT](LICENSE)。上游作品保留各自授权。
