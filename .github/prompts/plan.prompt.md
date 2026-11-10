---
description: "Create or update an approval-ready staged plan for a MAX change."
name: "Plan a change"
argument-hint: "Describe the goal, constraints, repository, or Azure DevOps work item."
agent: "max-agent"
---

# Plan a change

- Use the [MAX planning workflow](../skills/max-plan/SKILL.md).
- Investigate locally, then write or update `work/<topic>/plan-<specific-change>.md`.
- Plan the whole feature, bug fix, or refactor as vertical stages of at most 10 files.
- Increment the top-level `revision` when updating a plan; never create a `plan-rev-*` file.
- Present the exact revision and wait for explicit approval before project edits.