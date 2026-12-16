# BeyondPrompt · 主流模型与编程客户端图鉴

[中文首页](../README.md) · [English](clients.en.md)

模型负责生成回答，客户端负责加载 Skill、读取项目和提供工具。安装技能不会增加模型订阅或额度。以下截图和动图来自厂商官方页面，展示软件界面，需联网加载。项目自己的可复现实例见[导出需求变更](../tools/demo.py)。

四种目录均验证了试装、文件复制和拒绝覆盖。Codex CLI 额外验证了发现技能。其他客户端按官方目录适配，实际调用需在相应环境中验证。一个环境使用一种安装目录，避免加载同名副本。

以下命令默认只装需求助手。全新项目可追加 `--all`，只想验收可追加 `--skill proof-check`。

## Codex CLI

OpenAI　·　[官方技能说明](https://developers.openai.com/codex/skills/)　·　[官方图片来源](https://github.com/openai/codex)

```bash
python3 tools/install.py --client codex --project "/path/to/project"
```

`.agents/skills/spec-helper/SKILL.md`　输入 `/skills` 或 `$spec-helper`。本地临时项目已通过 `skills/list` 发现检查。

[![Codex CLI · OpenAI](https://raw.githubusercontent.com/openai/codex/main/.github/codex-cli-splash.png)](https://github.com/openai/codex)

## Claude Code

Anthropic　·　[官方技能说明](https://code.claude.com/docs/en/skills)　·　[官方图片来源](https://github.com/anthropics/claude-code)

```bash
python3 tools/install.py --client claude --project "/path/to/project"
```

`.claude/skills/spec-helper/SKILL.md`　在目标项目中输入 `/spec-helper`，先试只读的需求访谈。

[![Claude Code · Anthropic](https://raw.githubusercontent.com/anthropics/claude-code/main/demo.gif)](https://github.com/anthropics/claude-code)

## Gemini CLI

Google　·　[官方技能说明](https://geminicli.com/docs/cli/skills/)　·　[官方图片来源](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/themes.md)

```bash
python3 tools/install.py --client gemini --project "/path/to/project"
```

`.gemini/skills/spec-helper/SKILL.md`　运行 `/skills reload` 和 `/skills list`，再用自然语言提出需求。使用前查看 [账号适用范围](https://github.com/google-gemini/gemini-cli#readme)。

[![Gemini CLI · Google](https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/assets/theme-atom-one-dark.png)](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/themes.md)

## GitHub Copilot · VS Code

GitHub / Microsoft　·　[官方技能说明](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)　·　[官方图片来源](https://code.visualstudio.com/docs/agent-customization/agent-skills)

```bash
python3 tools/install.py --client copilot --project "/path/to/project"
```

`.github/skills/spec-helper/SKILL.md`　在 VS Code 的 Agent Customizations 中查看 Skills，确认已加载，再让 Copilot 使用 spec-helper。

[![GitHub Copilot · VS Code · GitHub / Microsoft](https://code.visualstudio.com/assets/docs/agent-customization/customization/create-skill.png)](https://code.visualstudio.com/docs/agent-customization/agent-skills)

## 用同一题横向比较

> 用 spec-helper 给订单导出写验收标准。第 2 页显示 10 条，筛选共 23 条，必须导出全部可见结果。补充权限边界和测试数据。只整理，不动项目。

逐项看模型是否遵守只读要求、覆盖全部 23 条、考虑数据权限，并明确区分计划与实测。每次记录客户端、模型、日期、版本、权限，再比较结果。
