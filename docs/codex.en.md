# Using BeyondPrompt in Codex

[Home](../README.en.md) · [简体中文](codex.md) · [Install](../INSTALL.md)

## Four independent tasks

Use any specialist on its own. These examples use synthetic data. No core install or previous step is required.

### Plan a change

```text
$project-architect We are switching from page numbers to cursors. Read the project
and identify which list, download and background operations share the query.
Cite the source locations and tests. Make no changes.
```

Expect a trace for each confirmed dependency. Report uncertain links separately. [Impact guide](../skills/project-architect/references/guide.md)

### Review a change

```text
$code-reviewer Review only. Our Python export changed its loop condition from
while start < len(rows) to while start + size <= len(rows). Each step takes
rows[start:start+size] and increments start by size. All orders must ship, size is 10.
```

Nine orders produce an empty result. Eleven produce ten. No file was supplied, so no source line can be cited. [Diff guide](../skills/code-reviewer/references/guide.md)

### Diagnose a failure

```text
$bug-hunter Same device. Old build on Wi-Fi succeeded three times. New build on cellular
failed twice, with a third result unknown. Is this a regression? Propose the smallest experiment.
```

The build and network both changed. Check the missing combinations and report unknowns separately. [Trial guide](../skills/bug-hunter/references/guide.md)

### Verify a speed claim

```text
$performance-optimizer Same machine and load, five batches of 101 orders each.
Before in ms: 105, 103, 102, 104, 101. After in ms: 39, 40, 38, 42, 41.
Batch three lost its last order. All other outputs match. Did we meet the 2× goal?
```

Medians are 103 and 40 ms. A missing order invalidates the claim. [Measurement guide](../skills/performance-optimizer/references/guide.md)

## Use spec-helper

Tell `$spec-helper` what you need and where to stop. You can use each example independently.

## Start with an idea

```text
$spec-helper I want to export orders. Interview me one question at a time.
```

A useful first decision is whether to export selected rows, the current page or every filtered result. Each needs different queries and tests.

```text
$spec-helper Turn the agreed scope into a standalone prompt for a developer.
Preserve filtering, sorting and masking. List open questions. Return only the prompt.
```

## Build in an existing project

Adapt the data to your project. This prompt authorizes edits.

```text
$spec-helper Implement order export. Preserve filters, sort order, permissions and masking.
Track the requirement and results. Use 23 matching orders with 10 per page.
Export from page 2. Parse the CSV and check that every order ID appears exactly once.
```

## Revisit a scope change

```text
$spec-helper Read the previous export notes. We now want selected rows only.
Which checks need a rerun? Leave code and logs untouched.
```

A new session needs the original records. The [built-in tracker](../skills/spec-helper/references/tracking.md) stores logs in the project's `.spec-helper/` directory. Keep private logs out of public commits. The tracker flags recorded dependencies for review. Rerun the affected checks to establish the new result.

## Prototype, optimize or fix a bug

- **Prototype**　`$spec-helper Parse three sample CSV rows with commas and line breaks. Stay offline.`
- **Optimize**　`$spec-helper Aim for 10× faster deduplication. Measure before and after on identical data and check output order.`
- **Fix**　`$spec-helper Reproduce the missing order, add a regression test, fix the bug and show both test runs.`
