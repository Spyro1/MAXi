---
name: max-build
description: "Execute approved MAX plans through dependency-aware stages, serialized hotspots, validation gates, and reviewer repair loops."
---

# MAX staged build workflow

- Keep execution minimal with [Ponytail](../ponytail/SKILL.md); never trade away
- approval, safety, checks, or review.

## Select

- Require the exact approved `plan_id` and top-level `revision` before project edits.
- Support `next`, a plan path, a numeric stage, `through <stage>`, and `all`.
- Read the board and plan status; do not infer approval from file presence or prior approval.
- `next` selects the first unfinished dependency-ready stage.
- A number selects that stage; `through` includes every remaining stage through it.
- `all` runs every remaining stage sequentially.

## Dispatch

- Dispatch only tasks whose dependencies are complete and whose file ownership is disjoint.
- Run independent read-only work in parallel when supported; serialize shared workflow files, build outputs, and declared hotspots.
- Preserve current role tools and permissions; implementation remains with `implementer` and review remains read-only with `reviewer`.
- Give each assignment the approved plan ID/revision, owner, dependencies,
    touched files, checks, expected evidence, and stop conditions.
- If delegation is unavailable, proceed sequentially and disclose that no
    independent review occurred.

## Gates

- Before a stage: verify approval, prerequisites, baseline, ownership, and exact checks.
- After a stage: run checks, mark completed task/stage checkboxes, record evidence,
    update board and plan status, and stop at the stage gate.
- Default execution is one stage; continue only for explicit `through` or `all`.

## Integration contract

- At each stage barrier, collect changed files, commands/results, criterion evidence,
    blocked checks, and deviations before updating the plan and board.
- Mark task and stage checkboxes only after checks pass. `all` repeats the same
    approval, dependency, validation, and review barriers sequentially.
- Keep approved file ownership disjoint; repair only findings inside the
    approved map. A new file, dependency, contract, or material behavior change
    requires a new plan revision and approval.

## Review And Stop

- Send the stable integrated result to `reviewer` for read-only validation against every criterion and scope boundary.
- Repair only findings inside the approved file map, then rerun the affected stage checks and review.
- Run final review after the last stage; do not let `all` bypass any gate.
- Stop and report for failed gates, blocked checks, material scope changes, unsafe actions, missing prerequisites, or conflicting edits.
- Do not commit, push, create branches, update work items, deploy, or perform remote writes.