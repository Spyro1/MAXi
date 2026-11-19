---
agent: max-agent
name: plan
description: "Prepare a scoped, evidence-based MAX plan proposal for explicit user review."
argument-hint: "Describe the goal, target repository, baseline, and constraints"
---

# MAX planning

Follow the [MAX planning workflow](../skills/max-plan/SKILL.md). Planning
produces a proposal; it does not authorize implementation. Do not edit project
files or begin a build as part of planning.

Ground the proposal in the request, target repository, baseline, user changes,
and constraints. Present the exact `plan_id` and `revision`, then offer these
three choices:

1. Accept this exact plan revision.
2. Remake the plan from the original scope and current evidence.
3. Request specified changes.

For requested changes, collect the details, revise the proposal, and ask for a
new explicit decision on its exact revision. Remaking means fresh synthesis
from the original scope and current evidence, not applying feedback. Silence,
ambiguity, a change request, or a revision change is not acceptance. Treat
acceptance as plan approval only: update plan status as authorized by the
workflow, then ask the user to invoke `/max-build` with one supported selector;
do not start implementation. Use approval UI only if the host supports it.
