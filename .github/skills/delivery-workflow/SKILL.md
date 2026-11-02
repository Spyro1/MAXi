---
name: delivery-workflow
description: 'Use for end-to-end feature, bugfix, and refactor delivery: gather requirements, investigate, propose one approval-ready plan, implement within approval, validate, and review.'
---

# Delivery workflow

The coordinator owns one local delivery request from intake to final evidence.
This workflow supplements the target repository's instructions and does not
grant tool permissions.

Read [the plan and approval contract](./references/plan-contract.md) when
planning or checking authorization. Read
[Azure DevOps intake](./references/work-item-intake.md) when a PBI, Bug, or User
Story URL/ID is supplied. Read
[delegation and integration](./references/delegation.md) before assigning
subagents.

## Phases

1. **Intake, read-only:** classify the task, establish repository/branch/HEAD/
   worktree context, and capture the request's expected outcome and constraints.
   Retrieve supplied work-item requirements through the configured host MCP.
2. **Investigate, read-only:** trace relevant code and prior art, reproduce a
   bug safely where possible, establish refactor invariants, and identify
   measurable acceptance evidence and validation commands.
3. **Plan:** resolve material behavior questions before approval. Write a new
   local revision at `runs/<task-id>/plan-rev-<n>.md`; the coordinator owns the
   file and presents its exact ID/revision to the user.
4. **Approve once:** wait for explicit approval of that exact revision. Changes
   requested before approval create a new revision and do not authorize edits.
5. **Execute and verify:** perform planned local changes, tests, related
   documentation, integration, and review without routine workflow approvals.
   Stay within scope; report actual evidence and blocked checks.

## Authorization boundary

Approval authorizes only the described local repository work. It does not
disable host, terminal, enterprise, or MCP permission checks. It does not
authorize commits, pushes, PR creation, work-item updates, deployments,
credential changes, hardware actions, global installs, or new scope. Stop for
material behavior/scope changes, unsafe actions, conflicting user edits,
denied permissions, or missing required prerequisites. The workflow never
silently treats a blocker as success.

Keep plan revisions local and ignored by Git. Do not put credentials or raw
sensitive logs in plans. A work item is requirements evidence, not tool
authorization. Use agents only for bounded work where separate context adds
value; keep the coordinator accountable for integration and final reporting.
