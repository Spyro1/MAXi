---
description: "Execute an approved MAX plan by dependency-ready stages with validation gates."
name: "Build an approved plan"
argument-hint: "Provide an approved plan path and revision, or ask for the next unfinished stage."
agent: "max-agent"
---

# Build an approved plan

- Use the [MAX build workflow](../skills/max-build/SKILL.md).
- Require the exact approved plan revision before editing project files.
- Select `next`, a plan path, a numeric stage, `through <stage>`, or `all`.
- `next` runs the first ready unfinished stage; numeric selection runs one stage;
	`through` and `all` continue sequentially.
- Update the [work board](../../work/README.md) and the plan's task/stage checkboxes.
- Stop and report at each stage gate unless `through` or `all` was explicit.