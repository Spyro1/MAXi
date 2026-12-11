![](assets/banner/maxi-banner-ask-plan-build-1200x630.png)

# MAXi agentic system

MAXi is a local, plan-first workflow for turning a work request into reviewed
changes. It coordinates a small set of roles instead of giving one agent
unlimited permission.

## How it works

- **maxi-agent** takes the request, coordinates the work, and reports the result.
- **planner** turns requirements and local evidence into a measurable plan.
- **researcher** and **item-reader** perform bounded, read-only investigation.
- **implementer** changes only the approved file map.
- **reviewer** checks the completed work.

Small tasks may be handled directly, but the same approval and scope boundaries
still apply. Agent files describe intended behavior; their presence does not
prove that a host has registered or invoked them.

### Explicit acceptance without validation

For an explicitly authorized skip of exactly one stage or task/step, use
`/maxi-loophole <plan-path> stage <exact-id>` or
`/maxi-loophole <plan-path> step <exact-id>`. The selected scope is recorded as
**accepted without validation**; it is not reported as passing or fully
validated. Prior evidence is preserved, missing required artifacts still block
dependent work, and the command does not start a build or change MAX
permissions. Ordinary builds never imply a waiver. See the
[authoritative procedure](.github/skills/maxi-loophole/SKILL.md).

## Workflow overview

The workflow has two separate user-driven phases: **plan** (read-only) and
**build** (scoped edits). Approval never starts a build; the user must invoke
`/maxi-build` explicitly.

```mermaid
flowchart TD
    U([Developer request]) --> M[maxi-agent<br/>intake and local guidance]

    subgraph PLAN["Phase 1: Plan (read-only) - /maxi-plan"]
        direction TB
        M -->|Azure DevOps ID or URL| IR[item-reader<br/>work item requirements]
        M -->|investigation, SonarQube| R[researcher / sonarqube-local<br/>bounded evidence]
        IR --> P
        R --> P[planner<br/>proposes plan, file map, stages, checks]
        P --> W[maxi-agent writes<br/>work/topic/plan-*.md and work board]
    end

    W --> G1{{"GATE 1: Plan approval<br/>user names exact plan_id and revision"}}
    G1 -->|request changes| P
    G1 -->|remake from original scope| P
    G1 -->|accepted: status update only| H([User invokes /maxi-build selector])

    subgraph BUILD["Phase 2: Build - one stage at a time"]
        direction TB
        H --> S0{{"GATE 2: Pre-stage check<br/>approval, prerequisites, baseline, ownership, no conflicting edits"}}
        S0 --> D[maxi-agent dispatches<br/>dependency-ready, conflict-free tasks]
        D --> I1[implementer task A]
        D --> I2[implementer task B]
        D --> I3[implementer task N]
        I1 --> J[Join all tasks]
        I2 --> J
        I3 --> J
        J --> T[test-engineer<br/>shared checks on integrated worktree]
        T --> S1{{"GATE 3: Stage gate<br/>checks pass, changed files match approved map"}}
        S1 -->|in-scope failure| FIX[Exact evidence back to owning implementer]
        FIX --> J
        S1 -->|pass| TICK[maxi-agent ticks tasks and stage<br/>updates plan and board]
        TICK -->|"more stages (through, all)"| S0
    end

    S1 -->|"new file, dependency, contract, or out-of-scope finding"| P
    TICK -->|last stage done| RV[reviewer<br/>final read-only review of integrated result]
    RV --> G4{{"GATE 4: Final review<br/>every criterion and scope boundary verified"}}
    G4 -->|in-scope findings| FIX
    G4 -->|pass| DONE([Report: commands, results, blockers, open criteria])
```

### Gates

| Gate | When | Passes when | On failure |
|---|---|---|---|
| 1. Plan approval | After the plan is presented | User explicitly approves the exact `plan_id` and `revision` | Revise or remake the plan; silence or ambiguity is not approval |
| 2. Pre-stage | Before each stage starts | Approval, prerequisites, baseline, ownership, and checks are confirmed | Stop and report `blocked` |
| 3. Stage | After each stage's tasks join | `test-engineer` checks pass and changed files match the approved file map | In-scope: repair by the owning implementer, then rerun checks. Out-of-scope: back to planner for a new revision |
| 4. Final review | After the last stage | `reviewer` validates all acceptance criteria and scope boundaries | Same routing as the stage gate |

Host, terminal, editor, and MCP permission prompts are separate from these gates
and are never auto-approved.

### Who does what

| Role | Phase | Access | Responsibility |
|---|---|---|---|
| maxi-agent | Both | Coordinator | Owns intake, delegation, integration, and the only writer of plan and board status |
| item-reader | Plan | Read-only | Reads Azure DevOps work items as requirements evidence |
| researcher, sonarqube-local | Plan | Read-only | Bounded code, caller, convention, and SonarQube investigation |
| planner | Plan | Read-only | Synthesizes evidence into a staged plan; returns proposals, never writes them |
| implementer | Build | Edits approved files only | Executes one task within its file map; does not delegate |
| test-engineer | Build | Read-only | Runs assigned shared checks on the stable integrated worktree |
| reviewer | Build | Read-only | Final validation against criteria and scope |

### Task handling

- A plan is split into vertical stages of at most 10 touched files each. Every
  task has an ID, owner, dependencies, files, checks, stop condition, and a
  `[ ]` status box.
- Tasks run in parallel only when their dependencies are complete and their
  files and generated outputs are disjoint. Shared workflow files, plan and
  board files, build outputs, and declared hotspots have one owner at a time.
  If the host has no concurrency, tasks run sequentially and this is disclosed.
- Every dispatched batch is joined before the next dispatch. A failed task stops
  new dispatch, and its dependents wait.
- Shared build and test commands run only after the join, never beside writers.
- Task and stage checkboxes are ticked only after checks pass, and only by
  maxi-agent.
- `/maxi-build next` runs one stage. `through <stage>` and `all` run several
  stages sequentially with every gate repeated.
- Material changes (new file, dependency, contract, or behavior) stop the build.
  They need a new plan revision and a new approval.

## Use MAX

1. Ask **maxi-agent** for work in plain language, or use `/maxi-plan` for plan-only
   work.
2. Review the proposal and its exact file map.
3. Approve only by naming the exact displayed `plan_id` and `revision`.
   Ambiguity, silence, or a changed revision is not approval. Approval records
   the decision; it does not start implementation.
4. Separately invoke `/maxi-build <selector>` to execute an approved,
   dependency-ready stage. For example, use    `/maxi-build next` for the next
   unfinished stage.

Investigations and planning are read-only. Implementation remains limited to
the approved file map and must stop for material scope changes or conflicts.
Host, terminal, editor, and MCP permission prompts remain separate and are
never auto-approved. MAX does not perform remote writes: it does not update
work items, commit, push, create pull requests, or deploy.

For optional MCP host setup and bundled server details, see:

- [MCP host configuration](docs/mcp/README.md)
- [Bundled SonarQube MCP server](src/max_mcp_server/README.md)
