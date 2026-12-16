# BeyondPrompt · From the first prompt to verified delivery

[Home](../README.en.md) · [简体中文](codex.md) · [Install Spec Helper](../INSTALL.md)

## 1. Start Codex

Follow the [CLI setup guide](https://developers.openai.com/codex/cli/) for your platform. In an IDE, open the project root and use the Codex panel. For terminal use, run the following after installation and sign in when prompted.

```bash
codex --version
cd "/path/to/project"
codex
```

In Codex, try `/model` for available model and reasoning settings, then `/skills` or `$` to locate a skill. Type the following prompts in Codex, outside your system shell. See the [CLI guide](https://developers.openai.com/codex/cli/features/).

## 2. Build in three turns

**Explore.** Anchor decisions in real project files.

```text
$spec-helper I want an order export. Read only. Locate the list entry point, filters,
pagination, field masking and tests. Cite the paths, then ask the two questions
most likely to change the implementation. If the module is absent, tell me.
```

**Implement.** Use this only in a suitable project.

```text
$spec-helper Implement the export for all filtered, authorized orders. Preserve sorting,
visible data columns and masking. Skip UI controls. Break down the work first.
Use 23 records with page size 10, export from page 2 and parse the CSV to check all 23
IDs occur exactly once. Cover empty results, denied access, commas and newlines.
Save a brief, decisions and evidence. Do not deploy.
```

**Verify.** Use `/review` for a code review and inspect the actual artifact separately.

```text
$spec-helper Verify only. Compare the final file with the original requirements.
Show observed results, evidence and untested cases. Leave the project unchanged.
```

## 3. Select effort based on the task

For navigation, ask for entry points and symbols. For a cross-module refactor, provide compatibility constraints, dependencies and regression cases. For intermittent failures, share a minimal reproduction and redacted timeline. For performance work, fix data, load and environment, then compare measurements and error rates. Use a faster option for routine lookups and raise reasoning effort for complex tradeoffs if your client supports it.

When comparing models, use separate sessions starting from the same version, with identical fixtures, instructions and tool permissions. Record elapsed time and passed cases. Avoid claiming a speedup without comparable baselines.

## 4. Resume and revise

```text
$spec-helper Read the prior export log and verify the working tree. Change scope to
selected rows. Update requirements and tasks only. List stale checks and edge cases.
```

```text
$spec-helper Review what caused the rework. Add a regression check for the missed
invariant within the approved scope. Log the cause, preventive action and result.
```

From the target root, replace orders with the actual topic name.

```bash
python3 .agents/skills/spec-helper/scripts/track.py .spec-helper/orders.jsonl status
python3 .agents/skills/spec-helper/scripts/track.py .spec-helper/orders.jsonl report --part qa
```

After changes to the branch, implementation or fixture, verify old evidence again.
