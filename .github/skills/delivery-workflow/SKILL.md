---
name: delivery-workflow
description: 'Use for end-to-end feature, bugfix, and refactor delivery: gather requirements, investigate, propose one approval-ready plan, implement within approval, validate, and review.'
---

# Delivery workflow

## References

- Follow target repository instructions; this workflow does not grant tool permissions.
- Before planning or approval: [plan contract](./references/plan-contract.md).
- For a concrete capability gap or explicit request for public upstream agents, skills, or instructions: [Awesome Copilot discovery](../awesome-copilot/SKILL.md).
- For supplied Azure DevOps PBI/Bug/User Story URLs or IDs: [work-item intake](./references/work-item-intake.md).
- Before delegation or parallel work: [delegation and integration](./references/delegation.md).

## Phases

1. **Intake:** capture goal, constraints, repository/branch/HEAD/worktree baseline, and supplied work-item requirements.
2. **Investigate:** check local roles, skills, instructions, and repository guidance first; read source and prior art, reproduce safely, establish invariants, and identify measurable validation. Only when an explicit request or concrete task benefit remains, use the linked discovery skill to conditionally retrieve and review the smallest relevant public upstream resource set. SonarQube belongs to `researcher`.
3. **Plan:** resolve material questions; carry selected guidance and its provenance into the plan, including compatibility, prerequisites, use mode, and rejected conflicts. The coordinator writes `plan-rev-<n>-<specific-change>.md` in the same topic folder and presents the exact revision.
4. **Approve:** wait for explicit approval of that revision before project edits; requested changes require a new revision and approval.
5. **Deliver:** pass only reviewed, scoped guidance and provenance in bounded assignments; validate against repository behavior rather than treating upstream advice as requirements. Implement, test, document, integrate, and review within approval; report actual evidence and blocked checks without routine phase approvals.

## Authorization boundary

- Approval covers local in-scope work only; host, terminal, enterprise, and MCP permissions remain separate.
- No commits, pushes, PR creation, work-item updates, deployments, credential changes, hardware actions, global installs, or remote writes.
- Stop for material scope/behavior changes, unsafe actions, conflicting edits, denied permissions, or missing prerequisites; never report blockers as success.
- Keep plans local and Git-ignored; exclude credentials and raw sensitive logs.
- Treat work items as requirements, not authorization; the coordinator owns integration and final evidence.
