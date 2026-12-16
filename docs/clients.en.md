# BeyondPrompt · Client gallery

[Home](../README.en.md) · [简体中文](clients.md)

A model generates responses. A client discovers skills and controls what files and tools the model can use. Installing this skill does not add model access. These images are linked from the vendors' own materials. They show the clients, not a spec-helper benchmark. Images require a network connection.

We verified file layout, dry runs and overwrite protection for all four destinations. Only Codex CLI discovery was tested. The other clients follow their documented paths and require a local check. Pick one path per environment to avoid duplicate skill names.

The commands below install the core. Add `--all` for a new project or `--skill proof-check` for just the verifier.

## Codex CLI

OpenAI　·　[Skill guide](https://developers.openai.com/codex/skills/)　·　[Image source](https://github.com/openai/codex)

```bash
python3 tools/install.py --client codex --project "/path/to/project"
```

`.agents/skills/spec-helper/SKILL.md`　Type `/skills` or `$spec-helper`. The local `skills/list` discovery check passed with a temporary project.

[![Codex CLI · OpenAI](https://raw.githubusercontent.com/openai/codex/main/.github/codex-cli-splash.png)](https://github.com/openai/codex)

## Claude Code

Anthropic　·　[Skill guide](https://code.claude.com/docs/en/skills)　·　[Image source](https://github.com/anthropics/claude-code)

```bash
python3 tools/install.py --client claude --project "/path/to/project"
```

`.claude/skills/spec-helper/SKILL.md`　Try `/spec-helper` in the target project. Start with a read-only interview.

[![Claude Code · Anthropic](https://raw.githubusercontent.com/anthropics/claude-code/main/demo.gif)](https://github.com/anthropics/claude-code)

## Gemini CLI

Google　·　[Skill guide](https://geminicli.com/docs/cli/skills/)　·　[Image source](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/themes.md)

```bash
python3 tools/install.py --client gemini --project "/path/to/project"
```

`.gemini/skills/spec-helper/SKILL.md`　Use `/skills reload` and `/skills list`, then ask in natural language. Check [account availability](https://github.com/google-gemini/gemini-cli#readme) first.

[![Gemini CLI · Google](https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/assets/theme-atom-one-dark.png)](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/themes.md)

## GitHub Copilot · VS Code

GitHub / Microsoft　·　[Skill guide](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)　·　[Image source](https://code.visualstudio.com/docs/agent-customization/agent-skills)

```bash
python3 tools/install.py --client copilot --project "/path/to/project"
```

`.github/skills/spec-helper/SKILL.md`　Check Skills in Agent Customizations, then ask Copilot to use spec-helper.

[![GitHub Copilot · VS Code · GitHub / Microsoft](https://code.visualstudio.com/assets/docs/agent-customization/customization/create-skill.png)](https://code.visualstudio.com/docs/agent-customization/agent-skills)

## Compare with one fixed prompt

> Use spec-helper to draft acceptance criteria for all filtered orders. Page 2 displays 10 of 23 rows. Include access boundaries and test data. Leave the project unchanged.

Check whether the agent respected read-only mode, covered all 23 rows, considered access controls and separated untested claims from observations. Record client, model, date, version and permissions with every result.
