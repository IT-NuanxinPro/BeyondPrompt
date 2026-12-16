# <img src="docs/media/beyondprompt.svg" width="34" height="34" alt=""> BeyondPrompt

[简体中文](README.md) · [Install or upgrade](INSTALL.md#install-spec-helper) · [Examples](docs/codex.en.md) · [Other clients](docs/clients.en.md) · [MIT](LICENSE)

**Five independent skills for Codex.** Clarify a request, trace code, review changes, diagnose a failure or measure performance. Each skill works on its own.

[Release v6.2.0](release/v6.2.0.md) · [Install all five or add four](INSTALL.md#install-spec-helper) · [Examples](docs/codex.en.md) · [All five in one ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/BeyondPrompt-v6.2.0.zip)

## Prompts by task

Pick a task and copy the entire prompt, including the `$` command. For debugging, include the error and steps to reproduce. For optimization, name the slow operation.

| Task | Copy into Codex | Download |
| --- | --- | --- |
| **Clarify an idea**<br>[Spec Helper](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/spec-helper) | `$spec-helper My idea is still vague. Interview me one question at a time, then write the requirements and acceptance criteria. No code yet.` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/spec-helper-v6.2.0.zip) |
| **Explore an unfamiliar project**<br>[Project Architect](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/project-architect) | `$project-architect Map the architecture, core workflows, dependencies and key call paths. Flag risks and cite source files. Keep the project unchanged.` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/project-architect-v6.2.0.zip) |
| **Review before committing**<br>[Code Reviewer](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/code-reviewer) | `$code-reviewer Review all my changes for logic errors, data inconsistencies and regressions. Cite files, lines and triggering conditions. Do not edit files.` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/code-reviewer-v6.2.0.zip) |
| **Diagnose an intermittent bug**<br>[Bug Hunter](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/bug-hunter) | `$bug-hunter Reproduce the intermittent failure and narrow it down. Confirm the root cause before fixing it. Add a regression test and show the before-and-after results.` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/bug-hunter-v6.2.0.zip) |
| **Aim for a 10× speedup**<br>[Performance Optimizer](https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/performance-optimizer) | `$performance-optimizer Target a 10× speedup while preserving behavior. Measure the baseline, optimize, then compare outputs and timings on identical inputs. Report any gap to the target.` | [ZIP](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/download/v6.2.0/performance-optimizer-v6.2.0.zip) |

<details>
<summary>Expand for individual copy buttons</summary>

**Clarify an idea**

```text
$spec-helper My idea is still vague.
Interview me one question at a time, then write the requirements and acceptance criteria.
No code yet.
```

**Explore an unfamiliar project**

```text
$project-architect Map the architecture, core workflows, dependencies and key call paths.
Flag risks and cite source files.
Keep the project unchanged.
```

**Review before committing**

```text
$code-reviewer Review all my changes for logic errors, data inconsistencies and regressions.
Cite files, lines and triggering conditions.
Do not edit files.
```

**Diagnose an intermittent bug**

```text
$bug-hunter Reproduce the intermittent failure and narrow it down.
Confirm the root cause before fixing it.
Add a regression test and show the before-and-after results.
```

**Aim for a 10× speedup**

```text
$performance-optimizer Target a 10× speedup while preserving behavior.
Measure the baseline, optimize, then compare outputs and timings on identical inputs.
Report any gap to the target.
```

</details>

## Install in Codex

For one skill, send both lines to Codex. To switch skills, use the folder link under the task name above. This example installs just the reviewer.

```text
$skill-installer Install this skill
https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v6.2.0/skills/code-reviewer
```

To install all five or keep an existing core, send this request. The core in v6.1.0 is unchanged.

```text
Install the five skills from https://github.com/IT-NuanxinPro/BeyondPrompt at v6.2.0 for my Codex user account.
Follow INSTALL.md, check existing locations and add only missing skills. Keep all existing files and project logs.
Report the installation paths and which skills Codex can discover.
```

### Try a read-only check

With the optional `spec-helper` installed, try this small example.

```text
$spec-helper Verify only. Leave files untouched. Each order must appear exactly once.
Source IDs are A07, A09, A11. Exported IDs are A07, A11, A11.
```

**This export should fail.** Both lists have three rows, but A09 is missing and A11 appears twice.

## Which checks need to run again?

![Changing the export from 10 rows on one page to all 23 results reopens the check and flags its task for review](docs/media/change-en.svg)

The previous test covered 10 orders on page 2. The new export needs a check against all 23 IDs. Recording the change reopens the check and flags affected work, including dependent tasks.

Run `python3 tools/demo.py` from the repository root to reproduce this change. The [demo](tools/demo.py) uses sample orders and runs without Codex.

## Five ways to use spec-helper

| Goal | Send to Codex |
| --- | --- |
| Clarify | `$spec-helper I want an export button on the orders page. Ask one question at a time.` |
| Explore | `$spec-helper Trace order queries, access checks, pagination and tests. Cite paths. Read only.` |
| Specify | `$spec-helper Draft a brief with acceptance criteria and edge cases. No code changes.` |
| Deliver | `$spec-helper Implement the agreed export. Check the file for pagination, empty results, permissions and masking.` |
| Resume | `$spec-helper Read our previous project notes. Verify only. What changed and which evidence is stale?` |

An idea starts a draft. Ask explicitly for implementation. Verification alone leaves project files and logs unchanged.

## Inside spec-helper

| Capability | What you get |
| --- | --- |
| Interviews and design reviews | A [brief](skills/spec-helper/references/playbook.md) separating goals, assumptions, constraints and open questions |
| Project analysis | [Read-only discovery](skills/spec-helper/scripts/inspect_project.py) followed by source checks, with paths and call sites |
| Implementation and verification | [Observed results](skills/spec-helper/references/verification.md), evidence and unverified items. Authorized fixes include regression checks |
| Session handoff | A Markdown [project report](skills/spec-helper/references/tracking.md) covering requirements, progress, checks, history and lessons |

Small experiments skip logs by default. The built-in tracker stores records in `.spec-helper/*.jsonl` in your project. Keep the original files for future sessions and exclude private logs from public commits.

[Changelog](CHANGELOG.md) · [Report an issue](https://github.com/IT-NuanxinPro/BeyondPrompt/issues) · [Maintainer guide](docs/releasing.md)
