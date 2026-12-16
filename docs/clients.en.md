# Other clients

[Home](../README.en.md) · [简体中文](clients.md) · [Install or upgrade](../INSTALL.md)

From the BeyondPrompt repository, replace the client and target project path in this command.

```bash
python3 tools/install.py --client claude --project "/path/to/project"
```

The default name is `spec-helper`. Add `--skill bug-hunter` for the standalone diagnostic skill or `--all` for a fresh installation of all five.

| Client | `--client` | Directory inside the project |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills/<name>/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` | `.claude/skills/<name>/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini` | `.gemini/skills/<name>/` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `copilot` | `.github/skills/<name>/` |

Select `spec-helper` in your client and ask “I want an order export. Interview me one question at a time.” Expect one question and no project changes.

**Test coverage** includes installation and overwrite protection for all four paths. We also verified discovery in Codex. Invocation in the other clients remains unverified.

[Report a compatibility issue](https://github.com/IT-NuanxinPro/BeyondPrompt/issues) with the client version, install location, sanitized prompt and actual result.
