# Using spec-helper in Codex

[Home](../README.en.md) · [简体中文](codex.md) · [Install](../INSTALL.md)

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
