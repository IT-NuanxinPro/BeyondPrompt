# <img src="docs/media/beyondprompt.svg" width="34" height="34" alt=""> BeyondPrompt

[简体中文](README.md) · [Install or upgrade](INSTALL.md#install-spec-helper) · [Examples](docs/codex.en.md) · [Other clients](docs/clients.en.md) · [MIT](LICENSE)

**Help Codex clarify what to build and check what it delivers.** When you track scope changes with `$spec-helper`, it flags affected tasks for review.

**v6.1.0** · [Release notes](release/v6.1.0.md) · [Check an existing install](INSTALL.md#install-spec-helper)

This release ships only the default skill, `spec-helper`. Interviews, prompt writing, implementation and verification share one entry point. Maintainers can [register and distribute separate skills](docs/releasing.md#扩展目录) for independent workflows.

## What do you need today?

Start with `$spec-helper` and tell Codex where to stop.

| Your goal | How to use it | Try this |
| --- | --- | --- |
| Deliver a feature | [End-to-end work](skills/spec-helper/SKILL.md) | Build the order export, parse the file and show what passed. |
| Clarify an idea | [Interview](skills/spec-helper/references/interview.md) | I need an order export. Interview me one question at a time. |
| Hand off to another AI | [Prompt writing](skills/spec-helper/references/rewrite.md) | Turn “export all filtered orders and preserve masking” into a standalone prompt. |
| Verify existing work | [Read-only check](skills/spec-helper/references/verification.md) | Check these 23 orders for missing or duplicate IDs. Leave files untouched. |

## Install in Codex

Send both lines to Codex to install the skill for your user account.

```text
$skill-installer Install this skill
https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.1.0/skills/spec-helper
```

### Try a read-only check

```text
$spec-helper Verify only. Leave files untouched. Each order must appear exactly once.
Source IDs are A07, A09, A11. Exported IDs are A07, A11, A11.
```

**This export should fail.** Both lists have three rows, but A09 is missing and A11 appears twice.

## Which checks need to run again?

![Changing the export from 10 rows on one page to all 23 results reopens the check and flags its task for review](docs/media/change-en.svg)

The previous test covered 10 orders on page 2. The new export needs a check against all 23 IDs. Recording the change reopens the check and flags affected work, including dependent tasks.

Run `python3 tools/demo.py` from the repository root to reproduce this change. The [demo](tools/demo.py) uses sample orders and runs without Codex.

## Five ways to start

| Goal | Send to Codex |
| --- | --- |
| Clarify | `$spec-helper I want an export button on the orders page. Ask one question at a time.` |
| Explore | `$spec-helper Trace order queries, access checks, pagination and tests. Cite paths. Read only.` |
| Specify | `$spec-helper Draft a brief with acceptance criteria and edge cases. No code changes.` |
| Deliver | `$spec-helper Implement the agreed export. Check the file for pagination, empty results, permissions and masking.` |
| Resume | `$spec-helper Read our previous project notes. Verify only. What changed and which evidence is stale?` |

An idea starts a draft. Ask explicitly for implementation. Verification alone leaves project files and logs unchanged.

## Capabilities and files

| Capability | What you get |
| --- | --- |
| Interviews and design reviews | A [brief](skills/spec-helper/references/playbook.md) separating goals, assumptions, constraints and open questions |
| Project analysis | [Read-only discovery](skills/spec-helper/scripts/inspect_project.py) followed by source checks, with paths and call sites |
| Implementation and verification | [Observed results](skills/spec-helper/references/verification.md), evidence and unverified items. Authorized fixes include regression checks |
| Session handoff | A Markdown [project report](skills/spec-helper/references/tracking.md) covering requirements, progress, checks, history and lessons |

Small experiments skip logs by default. The built-in tracker stores records in `.spec-helper/*.jsonl` in your project. Keep the original files for future sessions and exclude private logs from public commits.

[Changelog](CHANGELOG.md) · [Report an issue](https://github.com/IT-NuanxinPro/BeyondPrompt/issues) · [Maintainer guide](docs/releasing.md)
