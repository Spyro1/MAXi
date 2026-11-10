---
description: "Canonical generic MAX plan template with metadata revisions and executable stage contracts."
---

# MAX Plan Template

## Metadata

- `plan_id: <topic-id>`
- `revision: 1`
- `status: planned`
- `revision_reason: "<why this revision exists>"`

## Goal And Source

- Goal: `<measurable outcome>`
- Repository: `<repository root>`
- Branch and baseline: `<branch, HEAD, and existing changes>`
- Requirements source: `<request, work item, or local evidence>`
- Constraints: `<security, compatibility, and scope boundaries>`

## File Impact Analysis

| Action | File | Owner | Purpose |
|---|---|---|---|
| Create/modify/delete | `<workspace-relative path>` | `<role>` | `<reason>` |

## Contracts And Acceptance

- Public, persisted, tool, or file-format contracts: `<contract or none>`
- Acceptance criterion: `<observable result>`

## Rule-To-Check Map

| Rule or criterion | Check | Evidence |
|---|---|---|
| `<requirement>` | `<exact command or inspection>` | `<expected result>` |

## Stages And Tasks

- Each stage is a bounded vertical slice with no more than 10 touched files,
- including tests, docs, and configuration. The plan is the authoritative status
- record: `[ ]` means unfinished and `[x]` means complete.

| Stage | Task | Owner | Dependencies | Touched files | Checks | Stop condition |
|---|---|---|---|---|---|---|
| Done | Stage | Task | Owner | Dependencies | Touched files (<=10) | Checks | Stop condition |
|---|---|---|---|---|---|---|---|
| [ ] | 1 | `<vertical slice>` | `<role>` | `-` | `<paths>` | `<command>` | `<condition>` |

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
- Stage evidence: `<files changed, commands, results, and blocked checks>`
- Build notes: `<integration decisions and reviewer findings>`

## Approval And Validation

- Approval boundary: `<exact plan_id and revision require explicit approval>`
- Validation: `<commands, working directories, prerequisites, and unavailable checks>`
- Stop condition: `<unsafe action, scope change, missing prerequisite, or failed gate>`