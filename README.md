# <img src="docs/media/beyondprompt.svg" width="38" height="38" alt=""> BeyondPrompt · 从一句话到可验收的交付

**简体中文** · [English](README.en.md)　｜　[安装与更新](INSTALL.md) · [Codex 实战](docs/codex.md) · [客户端图鉴](docs/clients.md) · [版本记录](CHANGELOG.md)

**BeyondPrompt 帮你把口语需求变成 Codex 能执行、你能验收的任务。** 第一个 Skill 是[需求助手](skills/spec-helper/SKILL.md)。它会问清关键细节、拆解任务、记录测试证据。需求改了，还能指出哪些结果需要重新验证。

> 你说「帮我导出订单」，它先问「只要当前页的 10 条，还是筛选后的全部 23 条？」确认范围后，验收就有了明确的行数和订单清单。

**v5.0.0**　·　1 个 Skill　·　2 个项目工具　·　Python 3.9+ 标准库　·　无需另配模型 API

## 复制这段给 Codex

在目标项目里打开允许访问 GitHub 的 Codex。复制下面整段，最后一句会检查是否安装成功。

```text
请从 https://github.com/IT-NuanxinPro/BeyondPrompt 安装需求助手。
按主分支 INSTALL.md 的说明，检查 v5.0.0 标签下的 skills/spec-helper 目录和脚本。
只在当前项目的 .agents/skills/spec-helper 安装这一项，已存在就停下报告差异。
检查 SKILL.md 和依赖文件，再确认 Codex 能否发现 spec-helper。不要改业务代码。
```

已安装过的用户可直接输入 `$spec-helper`。也可[下载版本包](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/latest)，按[离线安装说明](INSTALL.md)操作。分享仓库首页时，附一句「按 INSTALL.md 安装到当前项目」，避免只贴链接时被当作阅读请求。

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
