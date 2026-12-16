# <img src="docs/media/beyondprompt.svg" width="34" height="34" alt=""> BeyondPrompt

[English](README.en.md) · [安装与升级](INSTALL.md) · [实战示例](docs/codex.md) · [其他客户端](docs/clients.md) · [MIT](LICENSE)

**给 Codex 的五个独立 Skill。** 从说清需求到分析架构、审查代码、排查故障和优化性能，按任务选一个就能用。

[版本说明 v6.2.0](release/v6.2.0.md) · [装全套或补装四项](INSTALL.md#按需安装) · [实战示例](docs/codex.md) · [五件套 ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/BeyondPrompt-v6.2.0.zip)

## 常用场景与提示词

按场景选一行，把中间一列连同 `$` 开头的指令一起复制给 Codex。排查故障时附上报错和操作步骤，优化性能时说明哪个操作慢。

| 使用场景 | 直接复制给 Codex | 下载 |
| --- | --- | --- |
| **需求说不清**<br>[需求助手](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/spec-helper) | `$spec-helper 我有个想法，但还没想清楚。先采访我，一次只问一个关键问题。问清后整理成需求和验收标准，先别写代码。` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/spec-helper-v6.2.0.zip) |
| **接手陌生项目**<br>[项目架构分析](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/project-architect) | `$project-architect 帮我梳理这个项目的技术架构、核心业务、模块依赖和关键调用链。指出架构隐患，给出源码依据，先不要修改。` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/project-architect-v6.2.0.zip) |
| **提交代码前审查**<br>[代码审查](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/code-reviewer) | `$code-reviewer 审查我本次所有改动，重点检查业务逻辑、数据一致性和回归风险。标出具体文件、行号和触发条件，先不要修改。` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/code-reviewer-v6.2.0.zip) |
| **遇到疑难杂症**<br>[故障诊断](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/bug-hunter) | `$bug-hunter 这个问题偶尔出现。先复现、缩小范围，定位根因后再修复。补充回归测试，给出修复前后的结果。` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/bug-hunter-v6.2.0.zip) |
| **挑战性能极限**<br>[性能优化](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/performance-optimizer) | `$performance-optimizer 挑战提速 10 倍，保持原有业务行为。先测基线，再优化，用相同输入核对结果，给出前后实测数据和离目标的差距。` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/performance-optimizer-v6.2.0.zip) |

<details>
<summary>展开后可逐条复制完整提示词</summary>

**需求说不清**

```text
$spec-helper 我有个想法，但还没想清楚。
先采访我，一次只问一个关键问题。
问清后整理成需求和验收标准，先别写代码。
```

**接手陌生项目**

```text
$project-architect 帮我梳理这个项目的技术架构、核心业务、模块依赖和关键调用链。
指出架构隐患，给出源码依据，先不要修改。
```

**提交代码前审查**

```text
$code-reviewer 审查我本次所有改动，重点检查业务逻辑、数据一致性和回归风险。
标出具体文件、行号和触发条件，先不要修改。
```

**遇到疑难杂症**

```text
$bug-hunter 这个问题偶尔出现。
先复现、缩小范围，定位根因后再修复。
补充回归测试，给出修复前后的结果。
```

**挑战性能极限**

```text
$performance-optimizer 挑战提速 10 倍，保持原有业务行为。
先测基线，再优化，用相同输入核对结果，给出前后实测数据和离目标的差距。
```

</details>

## 安装到 Codex

只装一个时，把下面两行发给 Codex。点击上表场景下方的技能名称，复制对应的目录链接即可替换第二行。以代码审查为例。

```text
$skill-installer 请安装以下技能
https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/code-reviewer
```

想一次装齐，可以直接复制这段。v6.1.0 的需求助手内容保持不变。

```text
请按 https://github.com/IT-NuanxinPro/BeyondPrompt 的 v6.2.0 版 INSTALL.md，
检查个人 Codex 技能目录，补齐五个 Skill。只装缺少的，保留同名目录和项目记录。
结束后列出安装位置，逐个验证 Codex 能否识别。
```

### 试一次只读验收

安装了需求助手后，可以用三条模拟订单试一遍。

```text
$spec-helper 只验收，不改文件。每个订单应当恰好导出一次。
原始订单号为 A07、A09、A11，导出结果为 A07、A11、A11。
```

**预期结果是未通过。** 虽然行数相同，但 A09 漏了，A11 重复了。

## 需求改了，哪些测试要重跑？

![订单导出从当前页 10 条改为全部 23 条后，原验收变为未验证，关联任务变为待复查](docs/media/change-zh.svg)

第 2 页的 10 条订单测过了，跨页导出仍要重新核对 23 个订单号。记录变更后，原验收结论失效，关联任务和依赖它的任务会被标记为待复查。

在仓库根目录运行 `python3 tools/demo.py` 即可复现图中的变化。[示例](tools/demo.py)使用模拟订单，无需安装 Codex。

## 需求助手的五种用法

| 你想做什么 | 发给 Codex |
| --- | --- |
| 想法模糊 | `$spec-helper 我想给订单页加导出，先采访我，一次只问一个问题。` |
| 接手旧项目 | `$spec-helper 只读分析订单查询链路，指出入口、权限校验、分页和测试位置，给路径依据。` |
| 准备开发 | `$spec-helper 把导出需求写成任务书，列出验收条件和边界，先不改代码。` |
| 实施交付 | `$spec-helper 按已确认范围直接做，覆盖跨页、空结果、权限和字段脱敏，给出实际文件核对结果。` |
| 恢复和复查 | `$spec-helper 接上次项目，只验收。哪些要求改过，哪些证据过期了？` |

**行为边界**　只有想法时先整理，明确要求实施才改代码。只验收时不修改项目和日志。

## 需求助手的能力和文件

| 能力 | 实际产物 |
| --- | --- |
| 反向采访、术语解释、方案评审 | [需求与方案](skills/spec-helper/references/playbook.md)，区分目标、假设、约束和待确认项 |
| 项目分析 | [只读扫描](skills/spec-helper/scripts/inspect_project.py)定位候选入口，再读源码核对，给出文件路径和调用关系 |
| 实施与验收 | 按[验收方法](skills/spec-helper/references/verification.md)列出实际结果、证据和未验证项，获准修复后补回归用例并复测 |
| 跨会话续接 | 按[项目记录](skills/spec-helper/references/tracking.md)生成 Markdown，涵盖需求、进度、验收、历史和复盘 |

小实验默认不建记录。使用自带工具时，记录保存在目标项目的 `.spec-helper/*.jsonl`。跨会话续接需要原文件，请勿公开含业务信息的日志。

[版本记录](CHANGELOG.md) · [反馈问题](https://github.com/IT-NuanxinPro/BeyondPrompt/issues) · [参与维护](docs/releasing.md)
