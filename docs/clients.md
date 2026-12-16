# 其他客户端

[首页](../README.md) · [English](clients.en.md) · [安装与升级](../INSTALL.md)

在 BeyondPrompt 仓库根目录运行，按表格替换 `--client` 的值和目标项目路径。

```bash
python3 tools/install.py --client claude --project "/path/to/project"
```

默认名称是 `spec-helper`。只装故障诊断时追加 `--skill bug-hunter`。在空白目录安装全部五项时追加 `--all`。

| 客户端 | `--client` | 项目内的安装目录 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills/<name>/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` | `.claude/skills/<name>/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini` | `.gemini/skills/<name>/` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `copilot` | `.github/skills/<name>/` |

在目标客户端的技能列表里选中 `spec-helper`，试着说“我想做订单导出。先采访我，一次只问一个问题”。第一轮应当只提问，不修改项目。

**验证范围**　四种目录均测试了安装和拒绝覆盖。另已验证 Codex 能发现该技能。其余客户端的实际调用仍需验证。

[反馈兼容性问题](https://github.com/IT-NuanxinPro/BeyondPrompt/issues)时请附客户端版本、安装位置、脱敏后的输入和实际结果。
