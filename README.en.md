# <img src="docs/media/beyondprompt.svg" width="38" height="38" alt=""> BeyondPrompt · From Intent to Verified Delivery

[简体中文](README.md) · **English**　｜　[Install](INSTALL.md) · [Codex guide](docs/codex.en.md) · [Client gallery](docs/clients.en.md) · [Changes](CHANGELOG.md)

**BeyondPrompt gives Codex four independent skills.** Use the core to take a task from idea to tested delivery, or install just the part you need. No separate model API is required.

**[v5.1.0](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/tag/v5.1.0)** · [All four skills](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v5.1.0/BeyondPrompt-v5.1.0.zip) · [Install a subset](INSTALL.md)

## Pick a skill

| When you need… | Skill | Try this |
| --- | --- | --- |
| End-to-end work | [`$spec-helper`](skills/spec-helper/SKILL.md) | Clarify the order export, implement it and check the exported file. |
| A clearer goal | [`$deep-interview`](skills/deep-interview/SKILL.md) | Interview me about order exports. One question at a time. |
| A prompt for another session | [`$prompt-enhancer`](skills/prompt-enhancer/SKILL.md) | Rewrite “export all filtered orders, preserving masking” as a standalone brief. |
| Independent verification | [`$proof-check`](skills/proof-check/SKILL.md) | Check these 23 rows for missing and duplicate order IDs. Leave the project untouched. |

Each skill works alone. In Codex the three specialists are explicitly invoked so a general request can still use the core. Within a conversation you can pass the interview brief to the rewriter, then request implementation from the core and finish with an independent audit. In a new session provide the relevant brief or artifact.

## Paste this into Codex

```text
Install BeyondPrompt v5.1.0 from https://github.com/IT-NuanxinPro/BeyondPrompt
using INSTALL.md. Add all four skills to the current project, keeping existing
copies untouched. Verify discovery. Do not edit application code.
```

Already have v5.0.0? Keep your existing spec-helper and install only the three additions. The core skill is unchanged. The project version and core skill version are independent. Python 3.9+ is required for the installer and the two core project tools. The three specialists only need their files.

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
