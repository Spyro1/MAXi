---
name: maxi-build
description: "Execute approved MAXi plans through dependency-aware stages, serialized hotspots, validation gates, and reviewer repair loops."
---

# MAXi staged build workflow

- Keep execution minimal with [Ponytail](../ponytail/SKILL.md); never trade away
- approval, safety, checks, or review.

## Select

- Require the exact approved `plan_id` and top-level `revision` before project edits.
- Support `next`, a plan path, a numeric stage, `through <stage>`, and `all`.
- Read the board and plan status; do not infer approval from file presence or prior approval.
- `next` selects the first unfinished dependency-ready stage.
- A number selects that stage; `through` includes every remaining stage through it.
- `all` runs every remaining stage with sequential stage barriers.

## Dispatch

- Follow the authoritative
  [model-selection guidance](../../agents/maxi-agent.agent.md#model-selection);
  do not duplicate its policy here.
- For the selected stage, confirm approved baseline/file map, task IDs and
    outputs, prerequisites, and absence of conflicting user edits. Order
    dependency-ready tasks by plan order; select the maximal conflict-free
    batch within host concurrency. Tasks conflict on writable paths, generated
    paths, shared output directories, or declared locks/hotspots; unknown
    ownership means serialize. Only MAX writes plan/board status.
- Join every dispatched batch before reevaluating readiness. On a failure stop
    new dispatch, await running tasks, retain completed evidence and leave
    failed tasks unchecked. Dependents wait for passing dependency checks
    and evidence; a failed gate blocks them.
- Run eligible research or approved implementation tasks in parallel when host
    concurrency is available. serialize shared workflow files, plan/board files,
    build outputs, and declared locks/hotspots with one active owner at a time.
- If host concurrency is unavailable, run the same dependency-ready tasks
    sequentially and disclose the fallback; do not invent a runtime scheduler.
- Preserve current role tools and permissions; implementation remains with `implementer` and review remains read-only with `reviewer`.
- Give each assignment the approved plan ID/revision, owner, dependencies,
    wave/group, touched files, generated outputs, locks/hotspots, checks,
    expected produced evidence, review dependencies, and stop conditions.
- If delegation is unavailable, proceed sequentially and disclose that no
    independent review occurred.
- Run task-local checks concurrently only with declared isolated outputs;
    defer shared test/build commands until after join on the stable integrated
    worktree. Never run read-only validation beside mutable edits.

## Gates

- Before a stage: verify approval, prerequisites, baseline, ownership, and exact checks.
- After a stage: have read-only `test-engineer` run assigned shared checks
    on the stable integrated worktree and return commands, results, and findings.
    If unavailable, disclose read-only reviewer fallback or report blocked;
    never claim test-engineer ran. Reconcile changed files with the approved
    map; collect produced evidence, mark completed task/stage
    checkboxes, update board and plan status through the coordinator, and stop at
    the stage gate.
- Default execution is one stage; continue only for explicit `through` or `all`.

## Integration contract

- At each stage barrier, collect changed files, commands/results, criterion evidence,
  produced evidence, blocked checks, and deviations before updating the plan and board.
- Mark task and stage checkboxes only after checks pass. `all` repeats the same
    approval, dependency, validation, and review barriers sequentially.
- Keep approved file ownership disjoint; repair only findings inside the
    approved map. A new file, dependency, contract, or material behavior change
    requires a new plan revision and approval.

## Review And Stop

- Send the stable integrated result to `reviewer` for read-only validation against every criterion and scope boundary.
- An intermediate reviewer may consume only an immutable completed-task snapshot;
    the reviewer never edits task outputs or status.
- MAX classifies failed checks and reviewer findings. For actionable in-scope
    findings, pause competing writers, return exact failure evidence to the
    owning implementer for serialized repair, then rerun affected checks with
    test-engineer (or disclosed fallback) and reviewer when applicable before
    ticking status. Stop on repeated identical findings without progress.
    Missing prerequisites or unrelated baseline failures are blocked, not repairs.
- For material changes or out-of-scope findings, stop project edits and send
    evidence to planner under maxi-plan. MAXi alone revises the stable plan/board
    and obtains explicit approval of the new revision before continuing.
- Run final review after the last stage; do not let `all` bypass any gate.
- Stop and report for failed gates, blocked checks, material scope changes, unsafe actions, missing prerequisites, or conflicting edits.
- Do not commit, push, create branches, update work items, deploy, or perform remote writes.