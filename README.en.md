# <img src="docs/media/beyondprompt.svg" width="38" height="38" alt=""> BeyondPrompt · From Intent to Verified Delivery

[简体中文](README.md) · **English**　｜　[Install](INSTALL.md) · [Codex guide](docs/codex.en.md) · [Client gallery](docs/clients.en.md) · [Changes](CHANGELOG.md)

**BeyondPrompt gives Codex a way to check whether it built what you meant.** Its first skill, [Spec Helper](skills/spec-helper/SKILL.md), clarifies the request, breaks it into tasks and records what passed. Change the scope and the affected checks reopen.

> “Export orders” might mean the 10 rows on this page or all 23 matching orders. Spec Helper asks which one you need and keeps that answer with the test results.

**v5.0.0** · One skill · Two project tools · Python 3.9+ standard library · Uses your existing agent

## Paste this into Codex

Open the target project in a Codex environment with GitHub access.

```text
Install Spec Helper from https://github.com/IT-NuanxinPro/BeyondPrompt
Read INSTALL.md on main. Inspect skills/spec-helper and its scripts at tag v5.0.0.
Install only that folder into this project's .agents/skills/spec-helper.
If it exists, stop and show differences. Verify the files and check whether Codex discovers
spec-helper. Leave application code untouched.
```

Already installed? Type `$spec-helper`. For offline use, get the [release archive](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/latest) and follow [INSTALL.md](INSTALL.md). When sharing a link, include the instruction “install into this project using INSTALL.md” so the agent knows the intended action.

## What happens when scope changes?

An export initially covers the current page, 10 of 23 filtered orders. The user later asks for all matching orders. A test of page two can no longer establish completeness.

![A scope change invalidates the earlier acceptance and reopens the task](docs/media/change-en.svg)

The diagram reflects [a runnable fixture](tools/demo.py). Run `python3 tools/demo.py` from this checkout to replay the events in a temporary folder. No database is needed.

## Five ways to start

| Intent | Prompt |
| --- | --- |
| Clarify | `$spec-helper I need an order export. Interview me one question at a time.` |
| Explore | `$spec-helper Trace filtering, pagination and access checks. Cite file paths. Read only.` |
| Specify | `$spec-helper Draft a standalone implementation brief and acceptance cases. No code changes.` |
| Deliver | `$spec-helper Implement the agreed scope. Check actual files for missing rows, empty data, permissions and masking.` |
| Resume | `$spec-helper Read the project log. Verify only. What changed and what must be tested again?` |

An idea alone defaults to drafting. Ask explicitly for implementation. Verification-only requests leave code and project logs untouched. Your client controls model selection, tool access and network permissions.

## What ships

- [Workflow](skills/spec-helper/SKILL.md) for interviews, alternatives and execution boundaries.
- [Read-only discovery](skills/spec-helper/scripts/inspect_project.py) for candidate entry points. The agent verifies findings in source.
- [Verification guide](skills/spec-helper/references/playbook.md) for reproductions, evidence and remaining uncertainty.
- [Project log](skills/spec-helper/references/tracking.md) for requirements, tasks, checks, decisions and lessons.

Project history requires access to the original `.spec-helper/*.jsonl` file. Exclude it from public commits and review before sharing. The tracker checks structure and transitions. The person or agent doing the work must verify the evidence. The skill follows your conversation language. The bundled tracker currently renders Chinese headings. Ask for an English summary if needed.

## Clients and roadmap

See the [illustrated client guide](docs/clients.en.md) for Codex, Claude Code, Gemini CLI and GitHub Copilot. Planned work includes additional client runs, regression examples and English report output. [Report a reproducible issue](https://github.com/IT-NuanxinPro/BeyondPrompt/issues) without secrets or proprietary code. See [release instructions](docs/releasing.md).

Maintained independently by IT-NuanxinPro. No affiliation with the client vendors.

[MIT License](LICENSE) · Linked third-party media and trademarks belong to their respective owners.
