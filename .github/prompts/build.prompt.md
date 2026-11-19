---
agent: max-agent
name: max-build
description: "Execute dependency-ready stages of an explicitly approved MAX plan."
argument-hint: "Exact plan_id/revision and selector: next, plan path, stage, through <stage>, or all"
---

# MAX build

Follow the [MAX staged build workflow](../skills/max-build/SKILL.md).

This is a build-only entry point. Do not create or revise a plan, change to
planning mode, or treat a plan proposal as authorization to implement.

Before any project edit, require the exact explicitly approved `plan_id` and
top-level `revision`. Read the plan and work board; verify approval, the
approved baseline and file map, selected-stage prerequisites, task ownership,
and absence of conflicting user changes. Do not infer approval from a plan's
presence or status alone.

Accept exactly one supported selector:

- `next`: the first unfinished dependency-ready stage.
- A plan path: execute that approved plan one stage at a time.
- A numeric stage: execute that stage only.
- `through <stage>`: execute each remaining stage through the named stage,
  sequentially.
- `all`: execute every remaining dependency-ready stage sequentially.

Keep stage barriers: join all tasks in a batch before evaluating readiness;
run shared checks only after writers join on a stable worktree; stop at each
stage gate for checks and coordinator reconciliation. Continue beyond one
stage only when the selector is `through <stage>` or `all`.

Stop and report `blocked` for missing or changed approval, unmet prerequisites,
baseline or ownership conflicts, failed checks, unsafe actions, or any material
scope/file-map change requiring a new approved revision. Do not bypass a gate,
edit coordinator-owned plan or board status, commit, push, create a PR, or
perform remote writes.
