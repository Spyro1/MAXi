---
name: tdd
description: Apply test-driven development inside an approved MAX task, following its test scope and repository conventions.
---

# Test-Driven Development

Use a small red → green → refactor loop to build or fix one behavior at a
time. This skill supports MAX implementation; it does not authorize work,
select files, or change the approved task.

## Before the loop

1. Read the approved plan/task and identify its behavior, allowed files, checks,
   and stop conditions.
2. Read the target repository's `AGENTS.md`, test instructions, and relevant
   conventions. They outrank generalized advice here. Use the repository's
   test command, framework, fixtures, and naming patterns; do not import
   another repository's conventions.
3. Identify the public interface and test seam that exercise the planned
   behavior. Keep to seams and coverage the plan permits. If an essential seam
   or expected behavior is undecided, ask through the MAX workflow rather than
   expanding scope.

## One slice at a time

1. **Red**: write one behavior-focused test using an independent expected
   result. Run the narrowest relevant repository-approved check and confirm it
   fails for the intended reason.
2. **Green**: make the smallest in-scope change that passes that test. Do not
   add speculative behavior or touch files outside the approved map.
3. **Refactor**: only after green, make a necessary in-scope improvement while
   preserving behavior. Run the relevant check again. Keep refactoring within
   the approved task and repository conventions; otherwise leave it for a
   separately approved change.
4. Repeat for the next vertical slice. At completion, run the checks assigned
   to the task and report their exact results. Defer shared or stage-gated
   checks as the plan directs.

Tests should describe observable behavior through a suitable interface, not
private methods or internal call details. Prefer real collaborators where
practical. See [test examples and anti-patterns](references/tests.md) and
[mocking guidance](references/mocking.md).

---

Adapted from Matt Pocock's `skills/engineering/tdd/SKILL.md` at commit
`5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and
provenance](../MATT-POCOCK-LICENSE.md).
