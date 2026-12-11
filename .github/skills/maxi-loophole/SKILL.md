---
name: maxi-loophole
description: "Apply an explicit user-authorized, unvalidated acceptance waiver to exactly one stage or task/step in an approved plan."
---

# Explicit unvalidated acceptance

Use only when the user explicitly asks to skip or accept a specific stage or task/step without validation. This is a status-reconciliation procedure, not an implementation, build, test, review, scheduler, or permission bypass.

## Invocation and preflight

Accept exactly one primary plan path and one selector:

- `/maxi-loophole <plan-path> stage <exact-stage-id>`
- `/maxi-loophole <plan-path> step <exact-task-or-step-id>`

Require the exact existing primary plan path, one unique stable ID, its `plan_id` and top-level `revision`, and explicit user authorization for this waiver. Read the plan, current supporting documents, and board entry. Confirm the exact revision is approved, the baseline and selected scope are stable, and there are no concurrent writers or conflicting changes. Reject absent paths, missing or ambiguous IDs, broad selectors, unapproved revisions, or unclear authorization without changing statuses. Do not infer a selector or apply the waiver to another plan.

## Reconcile only the selected scope

Find every current status, checklist, evidence, dependency, and summary reference to the selected IDs across the plan, its current supporting documents, and the board. Reconcile only those current references; do not use blind replacements, change unrelated criteria, or rewrite historical records.

- A stage selector includes that stage's tasks. A step selector includes only that task/step; do not complete its siblings or parent stage. Leave a parent stage unfinished if any sibling remains unfinished.
- Label each affected completion **accepted without validation**. Record the exact primary plan path, approved `plan_id` and revision authorized, selected IDs, explicit user authorization (quote or precise summary), date, scope, and reason (user-supplied, or “user-requested skip” when none was supplied).
- Preserve all prior passed, failed, and not-run evidence. State which validation was omitted; never imply implementation, checks, artifacts, reviewer approval, or verified success that did not occur.
- Do not erase a failure or replace an already verified completion with a waiver. A repeated invocation for the same recorded waiver is a no-op: add no duplicate history and create no revision churn.
- Apply the existing revision contract to the primary plan and affected supporting documents, reconciling their references. Treat only this explicitly requested status/waiver reconciliation as accepted; do not approve unrelated pending content or grant implementation authorization. Keep the board entry accurate without changing unrelated board status.

Require a serialized stable snapshot. Reread all affected references after editing. If any write fails or references cannot be aligned, report the exact partial update; never claim reconciliation succeeded.

## Gates remain in force

A waiver does not itself run or authorize implementation, tests, builds, review, or dependent work. It does not turn omitted checks into passing checks. An ordinary `/maxi-build` never implies a waiver; only this separate, explicit user request can invoke this procedure.

Required-artifact checks remain effective: a waiver creates no outputs, and missing required artifacts continue to block dependent work. Otherwise eligible work may proceed only through the normal explicit build invocation and gates; the waiver never starts it automatically. Final review outside the waived scope remains required. Report the scope as accepted without validation, never as fully validated.
