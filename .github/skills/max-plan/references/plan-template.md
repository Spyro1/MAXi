---
description: "Canonical MAX plan template with revision-bound supporting documents, concrete implementation steps, and executable stage contracts."
---

# MAX Plan Template

## Metadata

---
plan_id: <topic-id>
revision: 1
status: planned
revision_reason: "<why this revision exists>"
parallel_groups: <group IDs or serial>
locks_and_hotspots: <declared shared resources or none>
---

## Planning Documents

- This is the primary approval and execution entry point. Keep small changes
  here; add focused documents in this topic folder only when needed for a
  complete, readable implementation plan. Omit the table when none are needed.

| Supporting document | Document revision | Purpose and task/criterion IDs |
|---|---|---|
| `[Implementation details](implementation.md)` | `<revision matching that document's metadata>` | `<detail needed beyond this primary plan; stable IDs>` |

- Each supporting document has top-level `revision` metadata, source evidence,
  and task/criterion-linked details. Its listed revision is part of this plan's
  approval. Changes to supporting planning content require a new primary
  revision and renewed approval; do not create revision-copy files.
- The complete file map, contracts, scope, task dependencies/status, and approval
  remain authoritative here. Supporting documents elaborate rather than
  override them; resolve conflicts before approval. MAX writes all documents
  from the read-only planner's proposed paths/content.

## Goal And Source

- Goal: `<measurable outcome>`
- Repository: `<repository root>`
- Branch and baseline: `<branch, HEAD, and existing changes>`
- Requirements source: `<request, work item, or local evidence>`
- Constraints: `<security, compatibility, and scope boundaries>`
- Workspace evidence: `<host-confirmed folder roots and source of confirmation;
  explicitly supplied target root separately; unavailable enumeration/unknown
  roots, without equating accessible directories with workspace membership>`

## Task-Scoped Workspace Capabilities

- Discovery order: `<relevant metadata and target-repository instructions first;
  bodies and linked assets only for selected task/file-scoped candidates>`
- Target repository: `<root and task/file scope, separate from MAX and workspace membership>`

| Folder-qualified source (root/path) | Root evidence | Task/file relevance | Selection or rejection and conflict rationale | Reviewed knowledge/linked assets | Host invocation or guidance-only | Required or optional; unavailable fallback | Intended consumer and check |
|---|---|---|---|---|---|---|---|
| `<root>/.github/skills/<name>/SKILL.md or <root>/.github/agents/<name>.agent.md` | `<host confirmation or explicitly supplied target root>` | `<scope>` | `<why selected/rejected; same-named sources remain distinct>` | `<selected body/assets or metadata only>` | `<actual host-exposed, permitted invocation or guidance-only; a file does not register an agent>` | `<required: block if unavailable; optional: disclose and skip>` | `<MAX role and verification>` |

- Precedence and gaps: `<MAX role/tool and exact-revision approval boundaries,
  target-repository rules before untrusted discovered guidance; missing host
  folder inventory and invocation evidence to verify interactively>`

## File Impact Analysis

| Action | File | Owner | Purpose |
|---|---|---|---|
| Create/modify/delete | `<workspace-relative path>` | `<role>` | `<reason>` |

## Contracts And Acceptance

- Public, persisted, tool, or file-format contracts: `<contract or none>`
- Acceptance criterion: `<observable result>`
- Parallelism contract: `<dependency-ready waves, disjoint ownership and outputs,
  serialized locks/hotspots, sequential fallback>`
- Review contract: `<immutable intermediate inputs and mandatory final review>`
- Feedback contract: `<in-scope finding to owning implementer for serialized
  repair and affected checks/review; out-of-scope to planner for reapproval>`

## Rule-To-Check Map

| Rule or criterion | Check | Evidence |
|---|---|---|
| `<requirement>` | `<exact command or inspection>` | `<expected result>` |

## Exact Implementation Plan

- Repeat the following for each implementation task. Keep the details here or
  replace the body with an exact section link in a listed supporting document;
  a file list or "update/refactor X" alone is not an implementation plan.
- Use evidence-backed details; research or block on implementation-critical
  unknowns instead of inventing symbols or leaving core design to the implementer.

### `<task ID>: <concrete behavior change>`

- Requirement/criterion: `<what observable outcome this task implements>`
- Source and current behavior: `<file:symbol/section anchors and existing flow>`
- Intended behavior: `<new flow, inputs/outputs, and preserved behavior>`
- Ordered changes by file and symbol/section:
  1. `<path :: symbol/section>`: `<exact logic, algorithm/data flow, or content
     to add/change/remove and how it implements the intended behavior>`
  2. `<dependent path :: caller/consumer>`: `<required integration change or none>`
- Contracts and compatibility: `<exact shape/schema/config changes, defaults,
  migration/rollback steps where applicable, or explicitly unchanged>`
- Edge cases and failures: `<conditions and required handling/notifications>`
- Focused tests: `<existing/new test location, input/scenario, expected output
  or failure; include a regression case for changed behavior>`
- Verification: `<exact command/inspection, working directory, prerequisites,
  expected result, and task-local versus shared-stage execution>`

## Stages And Tasks

- Each stage is a bounded vertical slice with no more than 10 touched files,
- including tests, docs, and configuration. The plan is the authoritative status
- record: `[ ]` means unfinished and `[x]` means complete.
- Give each task a stable ID; list generated paths alongside touched files.
  Link each implementation task ID to its exact implementation section above
  or in a listed supporting document.
  Separate task-local checks with isolated outputs from shared stage checks.
  The coordinator alone updates status after joined batches and passing checks.

| Status | Stage | Task | Owner | Wave/group | Dependencies | Touched files (<=10) | Locks/hotspots | Produced evidence | Review dependencies | Checks | Stop condition |
|---|---|---|---|---|---|---|
| [x] | Done | Stage | Task | Owner | Wave/group | Dependencies | Touched files (<=10) | Locks/hotspots | Produced evidence | Review dependencies | Checks | Stop condition |
|---|---|---|---|---|---|---|---|
| [ ] | 1 | `<vertical slice>` | `<role>` | `<group-or-serial>` | `<task IDs or none>` | `<paths>` | `<resources or none>` | `<evidence IDs/artifacts>` | `<task snapshots or final review>` | `<command>` | `<condition>` |

- Stage gate: `<shared checks after all batches join, read-only test-engineer
  on stable integrated worktree; disclosed reviewer fallback or blocked>`.
- Feedback owner: `<task ID / implementer for in-scope repair; affected
  tests and review rerun; planner for out-of-scope revision/reapproval>`.

## Stage Status

- Current stage: `<number or complete>`
- Current position: `<task or blocked reason>`
- Stage evidence: `<files, checks, and result>`

## DO (In-Scope)

- `<included behavior and files>`

## DO NOT (Out-of-Scope)

- `<excluded behavior, files, and side effects>`

## Open Questions And Risks

- Open question: `<question or none>`
- Risk and mitigation: `<risk and evidence-based response>`

## Evidence And Build Notes

- Evidence: `<source anchors, observed behavior, or labeled hypothesis>`
- Parallel execution evidence: `<completed dependencies, ownership/output check,
  plan-order maximal batch, join/failure, lock decisions, host concurrency or sequential fallback>`
- Stage evidence: `<files changed, commands, results, and blocked checks>`
- Build notes: `<integration decisions and reviewer findings>`

## Approval And Validation

- Approval boundary: `<exact plan_id and revision require explicit approval>`
- Validation: `<commands, working directories, prerequisites, and unavailable checks>`
- Stop condition: `<unsafe action, scope change, missing prerequisite, or failed gate>`