# <img src="docs/media/beyondprompt.svg" width="34" height="34" alt=""> BeyondPrompt

[English](README.en.md) · [安装与升级](INSTALL.md) · [实战示例](docs/codex.md) · [其他客户端](docs/clients.md) · [MIT](LICENSE)

**让 Codex 先问清需求，做完逐项验收。** 用 `$spec-helper` 记录变更，自动标出要复查的任务。

**v6.1.0** · [版本说明](release/v6.1.0.md) · [已有安装？先检查再升级](INSTALL.md#升级与回滚)

默认安装需求助手。访谈、改写、实施和验收沿用一个入口。以后有独立使用场景的 Skill 可以[单独注册与发布](docs/releasing.md#扩展目录)。本版只发布需求助手。

## 现在该怎么用？

只需一个 `$spec-helper`。在它后面说清楚这次要做到哪一步。

| 你要做的事 | 用法 | 直接试一句 |
| --- | --- | --- |
| 从想法做到交付 | [需求助手](skills/spec-helper/SKILL.md) | 把订单导出做完，解析实际文件，给我验收证据。 |
| 有想法，说不清 | [需求访谈](skills/spec-helper/references/interview.md) | 我想做订单导出。你来采访我，一次问一个问题。 |
| 准备发给另一个 AI | [提示词改写](skills/spec-helper/references/rewrite.md) | 把“导出全部筛选结果，保留脱敏”写成独立提示词。 |
| 已有成果，想核实 | [只读验收](skills/spec-helper/references/verification.md) | 检查这 23 条订单有没有遗漏或重复，别改文件。 |

## 安装到 Codex

首次安装，把下面两行一起发给 Codex，安装到个人技能目录。

```text
$skill-installer 请安装以下技能
https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.1.0/skills/spec-helper
```

### 试一次只读验收

```text
$spec-helper 只验收，不改文件。每个订单应当恰好导出一次。
原始订单号为 A07、A09、A11，导出结果为 A07、A11、A11。
```

**预期结果是未通过。** 虽然行数相同，但 A09 漏了，A11 重复了。

## 需求改了，哪些测试要重跑？

![订单导出从当前页 10 条改为全部 23 条后，原验收变为未验证，关联任务变为待复查](docs/media/change-zh.svg)

第 2 页的 10 条订单测过了，跨页导出仍要重新核对 23 个订单号。记录变更后，原验收结论失效，关联任务和依赖它的任务会被标记为待复查。

在仓库根目录运行 `python3 tools/demo.py` 即可复现图中的变化。[示例](tools/demo.py)使用模拟订单，无需安装 Codex。

## 第一天就能用的五句话

| 你想做什么 | 发给 Codex |
| --- | --- |
| 想法模糊 | `$spec-helper 我想给订单页加导出，先采访我，一次只问一个问题。` |
| 接手旧项目 | `$spec-helper 只读分析订单查询链路，指出入口、权限校验、分页和测试位置，给路径依据。` |
| 准备开发 | `$spec-helper 把导出需求写成任务书，列出验收条件和边界，先不改代码。` |
| 实施交付 | `$spec-helper 按已确认范围直接做，覆盖跨页、空结果、权限和字段脱敏，给出实际文件核对结果。` |
| 恢复和复查 | `$spec-helper 接上次项目，只验收。哪些要求改过，哪些证据过期了？` |

**行为边界**　只有想法时先整理，明确要求实施才改代码。只验收时不修改项目和日志。

## 能力和文件

| 能力 | 实际产物 |
| --- | --- |
| 反向采访、术语解释、方案评审 | [需求与方案](skills/spec-helper/references/playbook.md)，区分目标、假设、约束和待确认项 |
| 项目分析 | [只读扫描](skills/spec-helper/scripts/inspect_project.py)定位候选入口，再读源码核对，给出文件路径和调用关系 |
| 实施与验收 | 按[验收方法](skills/spec-helper/references/verification.md)列出实际结果、证据和未验证项，获准修复后补回归用例并复测 |
| 跨会话续接 | 按[项目记录](skills/spec-helper/references/tracking.md)生成 Markdown，涵盖需求、进度、验收、历史和复盘 |

小实验默认不建记录。使用自带工具时，记录保存在目标项目的 `.spec-helper/*.jsonl`。跨会话续接需要原文件，请勿公开含业务信息的日志。

[版本记录](CHANGELOG.md) · [反馈问题](https://github.com/IT-NuanxinPro/BeyondPrompt/issues) · [参与维护](docs/releasing.md)
