---
description: "Deliver the user's feature, bugfix, or refactor request through one plan approval, optionally using Azure DevOps work-item context."
name: "Deliver a change"
argument-hint: "Describe the goal and constraints, or provide an Azure DevOps PBI/Bug/User Story URL or ID."
agent: "max-agent"
---
Handle the user's requested feature, bugfix, or refactor end to end using the
[delivery workflow](../skills/delivery-workflow/SKILL.md). Use any supplied
Azure DevOps PBI, Bug, or User Story as requirements context.

Investigate and propose a revisioned plan first. Do not edit project files until
the user explicitly approves the exact plan revision. After approval, complete
the in-scope local work without routine phase-by-phase workflow approval.
