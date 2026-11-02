---
description: "Required contents, revision handling, and one-approval boundary for an implementation-ready feature, bugfix, or refactor plan."
---

# Plan and approval contract

Keep each plan proportional to the change, but resolve every material design
choice before asking for approval. Mark unknowns and add a safe investigation
task rather than inventing requirements.

## Plan contents

Write each revision to `runs/<task-id>/plan-rev-<n>.md`, relative to the MAX
repository root. Include:

- **Goal and source:** feature/bugfix/refactor outcome, user constraints, and
  supplied work-item ID/link when relevant.
- **Evidence:** observed behavior, root-cause evidence or labeled hypothesis,
  refactor invariants, relevant source anchors, baseline worktree changes, and
  unresolved context gaps.
- **Acceptance criteria:** observable, measurable behaviors and compatibility
  expectations. Distinguish explicit requirements from assumptions.
- **Scope:** likely files/components, exclusions, APIs/data formats/dependencies
  that may change, and affected consumers.
- **Design and implementation:** simplest approach, ordered tasks, actual
  dependencies, ownership, tests, and directly related documentation.
- **Delegation:** bounded owners, disjoint files, prerequisites, and integration
  barriers; state when direct sequential work is more appropriate.
- **Validation:** exact commands and working directories where known, mapped to
  criteria, plus tool/hardware prerequisites and unavailable checks.
- **Risks and stop conditions:** scope/behavior changes, unsafe or denied
  actions, conflicting user edits, and missing evidence/prerequisites.
- **Authorization:** local implementation, tests, directly related docs,
  validation, review, and in-scope repairs only; no remote side effects.

## Approval

Present the plan ID/revision and a summary in chat. Continue only after the user
explicitly approves that exact revision. An ambiguous response, request for
changes, plan-file access, a tool permission, or silence is not approval.
Preserve previous revisions; every requested change creates a new file and
requires approval of that newer revision.

One explicit plan approval covers routine phases and repairs inside the agreed
scope. Do not ask for routine phase-by-phase approval. It is workflow
authorization, not a bypass for host/tool permissions or an authorization to
expand scope. If material requirements, behavior, files, dependencies, or
contracts change, stop and prepare a revised plan.

## Local handling

Keep `runs/` ignored by Git. Never store credentials, tokens, or raw sensitive
logs in the plan. Do not edit project files before approval; read-only
investigation and safe existing checks are permitted.
