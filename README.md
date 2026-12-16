# <img src="docs/media/beyondprompt.svg" width="38" height="38" alt=""> BeyondPrompt · 从一句话到可验收的交付

**简体中文** · [English](README.en.md)　｜　[安装与更新](INSTALL.md) · [Codex 实战](docs/codex.md) · [客户端图鉴](docs/clients.md) · [版本记录](CHANGELOG.md)

**BeyondPrompt 帮你把口语需求变成 Codex 能执行、你能验收的任务。** 想一次做完就用需求助手。只想问清需求、改写提示词或检查成果，也可以只装其中一项。

**[v5.1.0](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/tag/v5.1.0)**　·　[全套下载](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v5.1.0/BeyondPrompt-v5.1.0.zip)　·　[按需安装](INSTALL.md)　·　无需另配模型 API

## 现在该用哪个 Skill？

| 你要做的事 | 独立模块 | 直接试一句 |
| --- | --- | --- |
| 从想法做到交付 | [`$spec-helper`](skills/spec-helper/SKILL.md) 需求助手 | 把订单导出做完，解析导出的文件给我验收证据。 |
| 有想法，说不清 | [`$deep-interview`](skills/deep-interview/SKILL.md) 需求访谈 | 我想做订单导出。你来采访我，一次问一个问题。 |
| 准备发给另一个 AI | [`$prompt-enhancer`](skills/prompt-enhancer/SKILL.md) 提示词改写 | 把“导出全部筛选结果，保留脱敏”写成独立任务书。 |
| 已有成果，想核实 | [`$proof-check`](skills/proof-check/SKILL.md) 只读验收 | 检查这 23 条订单有没有漏单和重复，别改文件。 |

四项都能单独使用。在 Codex 里，三个专项模块采用显式调用，输入表中的名称即可。你也可以在同一对话里先访谈，把结论交给改写工具，再明确要求需求助手实施，最后用只读验收复查。换会话时记得带上需求和成果。

## 复制这段给 Codex

```text
请从 https://github.com/IT-NuanxinPro/BeyondPrompt 安装 v5.1.0。
按 INSTALL.md 在当前项目补齐四个 Skill，保留已有的同名目录。
安装后逐项检查 Codex 能否发现它们，不要改业务代码。
```

**已经装过 5.0？** 保留原需求助手，按[补装说明](INSTALL.md)只添加三项即可。v5.1.0 是项目版本，核心模块仍为 5.0。安装脚本和两个核心项目工具使用 Python 3.9+ 标准库，三个专项模块可直接复制目录使用。

## 从当前页改成全部，哪些测试要重跑？

第 2 页的 10 条订单已经通过验收。现在需求改为「全部 23 条」，助手会将原来的通过状态改为「未验证」，并把相关任务列为「待复查」。复测时还要核对订单编号，防止跨页重复或漏单。

![需求修订后通过状态失效，关联任务变为待复查](docs/media/change-zh.svg)

图中状态来自 [可运行示例](tools/demo.py)。克隆本仓库后运行 `python3 tools/demo.py`，查看修订记录、任务状态和验收表。它使用合成订单，在临时目录运行，不会连接业务数据库。

## 第一天就能用的五句话

| 你想做什么 | 发给 Codex |
| --- | --- |
| 想法模糊 | `$spec-helper 我想给订单页加导出，先采访我，一次只问一个问题。` |
| 接手旧项目 | `$spec-helper 只读分析订单查询链路，指出入口、权限校验、分页和测试位置，给路径依据。` |
| 准备开发 | `$spec-helper 把导出需求写成任务书，列验收和边界，先不改代码。` |
| 实施交付 | `$spec-helper 按已确认范围直接做，覆盖跨页、空结果、权限和字段脱敏，给出实际文件核对结果。` |
| 恢复和复查 | `$spec-helper 接上次项目，只验收。哪些要求改过，哪些证据过期了？` |

**行为边界**　只有想法时默认先整理。明确要求实施才进入开发。只验收时不改代码和项目日志。选择模型、网络权限和可运行的工具由客户端控制。

## 能力和文件

| 能力 | 实际产物 |
| --- | --- |
| 反向采访、术语解释、方案评审 | [Skill 主流程](skills/spec-helper/SKILL.md)，把目标、假设、约束分开 |
| 项目分析 | [只读扫描](skills/spec-helper/scripts/inspect_project.py) 找候选入口，再由模型读代码核对 |
| 实施与验收 | [实证方法](skills/spec-helper/references/playbook.md)，记录实际结果、证据与未验证项 |
| 跨会话续接 | [项目记录](skills/spec-helper/references/tracking.md)，按需生成需求、进度、验收、历史和复盘五部分 Markdown |

记录默认位于目标项目的 `.spec-helper/*.jsonl`。恢复需要能访问原文件。建议将该目录加入目标项目的忽略规则，分享前检查是否含业务信息。工具只校验记录结构和状态，不鉴定证据真伪。

## 不同模型怎么用

[查看 Codex、Claude Code、Gemini CLI、GitHub Copilot 的界面和安装位置](docs/clients.md)。先选能访问项目的客户端，再选账户可用的模型。我们用同一个导出任务比较结果，避免凭模型名称猜效果。

## 迭代与反馈

下一步优先收集不同客户端的实际调用结果、扩展回归示例和英文报告支持。欢迎[提交复现步骤](https://github.com/IT-NuanxinPro/BeyondPrompt/issues)，请移除密钥、客户数据和未公开代码。维护者见[发布流程](docs/releasing.md)。

本项目由 IT-NuanxinPro 维护，与各客户端厂商无隶属关系。

[MIT 许可证](LICENSE) · 外链图片和商标归各自权利人所有。
