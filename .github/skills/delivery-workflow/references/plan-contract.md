---
description: "Required contents, revision handling, and one-approval boundary for an implementation-ready feature, bugfix, or refactor plan."
---

# Plan and approval contract

## Revisions

- Use the same `runs/<task-id>/` folder for the same topic, relative to the MAX repository root; create another folder only for a different topic.
- Name each file `plan-rev-<n>-<specific-change>.md`; use a short filesystem-safe change slug.
- Set `<n>` above every existing revision number, including earlier filenames without a change suffix; preserve all previous files.
- The coordinator writes and presents revisions; keep `runs/` Git-ignored and exclude credentials, tokens, and raw sensitive logs.

## Plan contents

- **Goal and source:** task type, outcome, constraints, and supplied work-item ID/link.
- **File Impact Analysis:** every file to create, modify, or delete; no approximate or deferred file map.
- **Per-file change breakdown:** ordered steps naming exact functions, sections, types, or data to change.
- **DO (In-Scope):** immediately after the breakdown, define included objectives, behavior, and boundaries.
- **DO NOT (Out-of-Scope):** immediately after DO, define excluded files, refactors, contracts, and side effects.
- **Evidence:** source anchors, observed behavior/root cause or labeled hypothesis, invariants, worktree baseline, and gaps.
- **Selected upstream guidance (conditional):** resource type/name, repository path, full commit SHA and immutable URL, task-fit rationale, intended use mode, compatibility/conflicts, missing prerequisites, and rejected guidance. If none is selected, record that when relevant. Read-only research does not authorize implementation files, dependencies, installation, or configuration changes.
- **Acceptance criteria:** measurable behavior and compatibility expectations; separate requirements from assumptions.
- **Implementation:** simplest design, ordered dependencies, owners, affected consumers/contracts/formats/dependencies, tests, and related docs.
- **Delegation:** bounded assignments, disjoint ownership, prerequisites, and integration barriers; prefer direct work when appropriate.
- **Validation:** criterion-to-evidence mapping, exact commands/working directories where known, prerequisites, and unavailable checks.
- **Risks and authorization:** stop conditions and local in-scope implementation, validation, review, and repairs only.
- Keep every plan minimalist, including small tasks; no unrelated cleanup or unnecessary abstractions.
- Resolve material design choices before approval; mark unknowns and investigate safely rather than inventing requirements.

## Approval

- Present the plan ID/revision and summary; require explicit approval of that exact revision before project edits.
- Read-only investigation and safe existing checks are allowed before approval.
- Silence, ambiguity, requested changes, plan access, tool permission, or an earlier approval do not approve the current revision.
- One approval covers in-scope implementation, tests, docs, validation, review, and repairs; do not ask for routine phase approvals.
- Requested changes or material changes to requirements, behavior, files, dependencies, contracts, or refactoring require a new plan revision and approval before execution.
- Stop for unsafe/denied actions, conflicting user changes, missing prerequisites, or insufficient evidence.
- Approval never bypasses host/tool permissions or authorizes remote side effects.
- Reading public catalog content for task-scoped guidance is not native installation or registration. Any later installation requires a new plan naming exact files and host/configuration effects in its approved scope.
- Additional read-only research does not expand the exact approved file map, change dependencies, or bypass the approval gate.
