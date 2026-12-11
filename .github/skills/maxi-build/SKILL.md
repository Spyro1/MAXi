---
name: maxi-build
description: "Execute approved MAXi plans through dependency-aware stages, serialized hotspots, validation gates, and reviewer repair loops."
---

# MAXi staged build workflow

- Apply `/ponytail` (`full` default) via [Ponytail](../ponytail/SKILL.md) always-on for minimal execution and prose; never trade away approval, safety, checks, or review.

## Select

- Require the exact approved `plan_id` and top-level `revision` before project edits; read the board and plan status without inferring approval from file presence or prior approval.
- Support `next` (first unfinished dependency-ready stage), a plan path, a numeric stage, `through <stage>` (all remaining stages through it), and `all` (every remaining stage with sequential stage barriers).
- A separately recorded **accepted without validation** scope is not passing check evidence. Respect its reconciled status without claiming validation; keep missing required artifacts as blockers and apply the ordinary dependency and approval gates. A build never creates a waiver; only an explicit user request handled by [MAXi loophole](../maxi-loophole/SKILL.md) can do so.

## Dispatch

- Follow the authoritative [model-selection guidance](../../agents/maxi-agent.agent.md#model-selection); do not duplicate its policy here.
- For the selected stage, confirm approved baseline, file map, task IDs/outputs, prerequisites, and absence of conflicting user edits. Order dependency-ready tasks by plan order and dispatch the maximal conflict-free batch within host concurrency; tasks conflict on writable paths, generated paths, shared output directories, or declared locks/hotspots (unknown ownership means serialize). Only MAX writes plan/board status.
- Join every dispatched batch before reevaluating readiness. On failure, stop new dispatch, await running tasks, retain completed evidence, and leave failed tasks unchecked; dependents wait for passing dependency checks and evidence.
- Run eligible research or approved implementation tasks in parallel when host concurrency is available; serialize shared workflow files, plan/board files, build outputs, and declared locks/hotspots with one active owner at a time. Fall back to sequential execution with disclosure when host concurrency or delegation is unavailable; do not invent a runtime scheduler.
- Preserve role tools and permissions: `implementer` implements, `test-engineer` runs read-only shared validation, and `reviewer` reviews read-only. Give each assignment the approved plan ID/revision, owner, dependencies, wave/group, touched files, generated outputs, locks/hotspots, checks, expected produced evidence, review dependencies, and stop conditions.
- Run task-local checks concurrently only with declared isolated outputs; defer shared test/build commands until after join on the stable integrated worktree, never beside mutable edits.

## Gates

- Before a stage: verify approval, prerequisites, baseline, ownership, and exact checks.
- After a stage: have read-only `test-engineer` run assigned shared checks on the stable integrated worktree and return commands, results, and findings (if unavailable, disclose read-only `reviewer` fallback or report blocked; never claim `test-engineer` ran). Reconcile changed files with the approved map, collect produced evidence, mark completed checkboxes, update board/plan status through the coordinator, and stop at the stage gate.
- Default execution is one stage; continue only for explicit `through` or `all`.

## Integration contract

- At each stage barrier, collect changed files, commands/results, criterion evidence, produced evidence, blocked checks, and deviations before updating the plan and board.
- Mark task and stage checkboxes only after checks pass, except for an explicitly waived scope recorded as **accepted without validation** under [MAXi loophole](../maxi-loophole/SKILL.md); never present that status as a passing check. `all` repeats the same approval, dependency, validation, and review barriers sequentially.
- For an explicitly waived task/stage, preserve the label **accepted without validation** and its unverified evidence; do not report its omitted checks as passed. Continue to require available artifacts and normal gates for dependent work.
- Keep approved file ownership disjoint and repair only findings inside the approved map; any new file, dependency, contract, or material behavior change requires a new plan revision and approval.

## Review And Stop

- Send the stable integrated result to `reviewer` for read-only validation against every criterion and scope boundary; intermediate reviewers consume only immutable completed-task snapshots and never edit outputs or status.
- MAX classifies failed checks and reviewer findings: for actionable in-scope findings, pause competing writers, return exact failure evidence to the owning implementer for serialized repair, and rerun affected checks (`test-engineer` or disclosed fallback) and `reviewer` before ticking status. Stop on repeated identical findings without progress; missing prerequisites or unrelated baseline failures are blocked, not repairs.
- For material changes or out-of-scope findings, stop project edits and send evidence to `planner` under `maxi-plan`; MAX alone revises the stable plan/board and obtains explicit approval of the new revision before continuing.
- Run final review after the last stage (`all` never bypasses a gate). Stop and report on failed gates, blocked checks, material scope changes, unsafe actions, missing prerequisites, or conflicting edits.
- Do not commit, push, create branches, update work items, deploy, or perform remote writes.