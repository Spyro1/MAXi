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

## Summary

*(Mutable: updated on each revision)* <concise developer summary of what this plan will do>

## Goal And Source

- Goal: `<measurable outcome>`
- Repository: `<repository root>`
- Branch and baseline: `<branch, HEAD, and existing changes>`
- Requirements source: `<request, work item, or local evidence>`
- Constraints: `<security, compatibility, and scope boundaries>`
- Workspace evidence: `<host-confirmed roots; explicitly supplied target root separately; unavailable enumeration/unknown roots>`

## File Impact Analysis

| Action | File | Owner | Purpose |
|---|---|---|---|
| Create/modify/delete | `<workspace-relative path>` | `<role>` | `<concrete change>` |

## Exact Implementation Plan

- Keep each task concise, exact, and evidence-backed; forbid filler or multi-thousand-line boilerplate. A file list or vague "update/refactor X" is insufficient; research or block on implementation-critical unknowns instead of inventing specifics.

### `<task ID>: <concrete behavior change>`

- Requirement/criterion: `<observable outcome>`
- Source and current behavior: `<file:symbol/section anchors and existing flow>`
- Intended behavior: `<new flow, inputs/outputs, and preserved behavior>`
- Ordered changes by file and symbol/section:
  1. `<path :: symbol/section>`: `<exact logic, data flow, or content change>`
  2. `<dependent path :: caller/consumer>`: `<required integration change or none>`
- Contracts, edge cases, and focused tests: `<schema/config compatibility or unchanged; error handling; test inputs and expected results>`
- Verification: `<exact command/inspection, working directory, expected result, task-local vs shared-stage>`

## Stages And Tasks

- Each stage is a bounded vertical slice with at most 10 touched files, including tests, docs, and configuration. The plan is the authoritative status record: `[ ]` means unfinished and `[x]` means complete. Give each task a stable ID, list generated outputs alongside touched files, separate task-local isolated checks from shared stage checks, and let the coordinator alone update status after passing checks.

| Status | Stage | Task | Owner | Wave/group | Dependencies | Touched files (<=10) | Locks/hotspots | Produced evidence | Review dependencies | Checks | Stop condition |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ ] | 1 | `<vertical slice>` | `<role>` | `<group-or-serial>` | `<task IDs or none>` | `<paths>` | `<resources or none>` | `<evidence IDs/artifacts>` | `<task snapshots or final review>` | `<command>` | `<condition>` |

- Stage gate: `<shared checks after batch join via read-only test-engineer on stable worktree; disclosed reviewer fallback or blocked>`
- Feedback owner: `<owning implementer for serialized in-scope repair + rerun; planner for out-of-scope revision/reapproval>`

## DO (In-Scope)

- `<included behavior and files>`

## DO NOT (Out-of-Scope)

- `<excluded behavior, files, and side effects>`

## Validation And Approval

- Approval boundary: `<exact plan_id and revision require explicit approval; acceptance updates status only and requires separate /maxi-build>`
- Validation: `<commands, working directories, prerequisites, and unavailable checks>`
- Open questions and risks: `<unresolved questions or none; risks and mitigations>`
- Evidence and build notes: `<source anchors, stage execution evidence, and reviewer findings>`
- Stop condition: `<unsafe action, scope change, missing prerequisite, or failed gate>`

## Planning Documents (Optional — omit unless applicable)

- Keep small plans in this primary file; add supporting documents in this topic folder only when needed, and omit this section otherwise. Supporting document revisions are approved with the primary plan revision and elaborate without overriding it.

| Supporting document | Document revision | Purpose and task/criterion IDs |
|---|---|---|
| `implementation.md` | `<matching revision>` | `<detail beyond primary plan; stable IDs>` |

## Task-Scoped Workspace Capabilities (Optional — omit unless applicable)

- Omit unless local workspace skills/agents apply. Inspect metadata and target-repository instructions before selected bodies/assets; MAX role/tool rules, target instructions, and exact-revision approval outrank discovered guidance. Note any missing host folder inventory or invocation evidence to verify.

| Folder-qualified source (root/path) | Root evidence | Task/file relevance | Selection or rejection and conflict rationale | Reviewed knowledge/linked assets | Host invocation or guidance-only | Required or optional; unavailable fallback | Intended consumer and check |
|---|---|---|---|---|---|---|---|
| `<root>/.github/skills/<name>/SKILL.md` | `<host confirmation or explicitly supplied target root>` | `<scope>` | `<selection/rejection and conflict rationale>` | `<body/assets or metadata only>` | `<host-exposed permitted invocation or guidance-only>` | `<required: block; optional: disclose and skip>` | `<MAX role and check>` |

## Rule-To-Check Map (Optional — omit unless applicable)

- Omit unless the change has explicit compliance/contract rules requiring a matrix.

| Rule or criterion | Check | Evidence |
|---|---|---|
| `<requirement>` | `<exact command or inspection>` | `<expected result>` |