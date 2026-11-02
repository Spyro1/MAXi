---
description: "Bounded role selection, approval propagation, disjoint ownership, integration barriers, and specialist output requirements."
---

# Delegation and integration

The coordinator owns scope, approval, repository baseline, requirements,
integration, and final outcome. Use the focused agents only when independent
context or substantial work warrants delegation:

| Work | Agent | Allowed boundary |
|---|---|---|
| PBI/Bug/User Story retrieval | `item-reader` | Azure MCP read-only; no repository edits |
| Plan synthesis | `planner` | Read-only; no project edits or approval claims |
| Bounded code investigation | `researcher` | Read-only; no nested delegation |
| Approved code/test changes | `implementer` | Exact approved scope and owned files |
| Local checks and final review | `reviewer` | Integrated snapshot; read-only |

Every assignment states the goal, request/work-item requirements, target
repository and baseline, exact approved plan ID/revision for implementation,
acceptance criteria, owned and forbidden files, checks, dependencies, evidence
expected, and stop conditions. Pre-approval assignments must explicitly say
`read-only; no project edits`.

Parallelize only dependency-ready tasks with disjoint write ownership. Never
allow concurrent writers to shared project files or build outputs. Wait for all
writers before integration and shared validation. Review a stable integrated
snapshot; do not call a delegated self-check independent review.

Each specialist returns status (`done` or `blocked`), scope, source/change
anchors, checks with actual results, acceptance evidence, unresolved findings,
and deviations. The coordinator verifies the result rather than treating a
specialist's confidence as proof. If delegation is unavailable, proceed
sequentially and disclose that no independent agent review occurred.
