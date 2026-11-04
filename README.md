# MAX Agentic Delivery Workflow

This repository contains a small, project-neutral VS Code/Copilot workflow for
delivering features, bug fixes, and refactors from requirements through local
implementation and verification. It adapts MAI's plan-first approval pattern
without CMC-specific agent/skill names, CMC domain guidance, or an upstream
catalog fetcher.

## Start

1. Open the `C:\MAX` repository folder in a supported VS Code/Copilot host.
2. Select **max-agent** in the agent picker or run **/deliver**.
3. Describe the expected outcome, constraints, reproduction details, or provide
   an Azure DevOps PBI/Bug/User Story URL or ID.
4. Review the coordinator's exact plan revision. It includes a complete File
   Impact Analysis, concrete per-file change steps, and explicit DO
   (In-Scope)/DO NOT (Out-of-Scope) boundaries. Explicitly approve that
   revision in chat before any project-file edits. Requesting plan changes
   results in a new revision and is not approval.
5. After approval, the coordinator handles planned local implementation,
   tests, directly related docs, validation, and review without routine
   workflow approval prompts.

Plans are written under `runs/<task-id>/`. Keep revisions for the same topic in
that same folder and name each file
`plan-rev-<n>-<specific-change>.md`, incrementing `<n>` and using a short,
filesystem-safe change description. Create a separate task folder only for a
different topic. The `runs/` directory is git-ignored and plans must not
contain credentials or raw sensitive logs.
The approved file map is a hard boundary; newly discovered files or material
scope changes require a new approved revision. Changes remain minimalist and
must not include unrelated cleanup or refactoring.

Tools are assigned by workflow stage. The coordinator handles routing and
integration, the item reader handles Azure DevOps retrieval, the planner
creates the plan, the researcher performs bounded source and optional
SonarQube investigations, the implementer changes approved files, and the
reviewer runs local validation. Independent read-only tasks, such as a
database query and a web query, may run in parallel when their dependencies
are ready; dependent tasks and writes remain ordered.

## Workflow at a glance

```mermaid
flowchart TD
    U[User: describe change] --> C[max-agent: read request and repo]
    C --> W{Work item link?}
    W -- Yes --> A[item-reader: read Azure item]
    A --> M{MCP access works?}
    M -- No --> B[max-agent: report blocker]
    M -- Yes --> R
    W -- No --> R[researcher: check code]
    R --> P[planner: write plan]
    P --> Q[max-agent: ask user to approve plan]
    Q -->|Change requested| P
    Q -->|Declined| X[max-agent: stop; no edits]
    Q -->|Approved| I[implementer: make planned changes]
    I --> V[reviewer: run checks and review]
    V --> D{Done within plan?}
    D -->|Fix needed within scope| I
    D -->|Blocked or scope changed| H[max-agent: stop and report]
    D -->|Yes| F[max-agent: report results]
```

Only approval of the plan is a workflow approval gate. Host/tool permission
prompts remain separate. Approval never permits remote writes or work outside
the plan. Specialists are optional; **max-agent** may handle small tasks itself.

## Roles

- **max-agent** — intake, one approval gate, delegation,
  integration, and final report.
- **item-reader** — read-only Azure DevOps item retrieval.
- **planner** — read-only synthesis into a measurable plan.
- **researcher** — bounded read-only code investigation.
- **implementer** — code/test changes after approval.
- **reviewer** — planned local checks and read-only review of the
  integrated result.

Only **max-agent** is user-invocable. Delegation is optional and should be
proportional; small continuous tasks can be handled directly.

## Azure DevOps

This repository includes a read-only `azure-devops-server` definition in
[`.vscode/mcp.json`](.vscode/mcp.json). The host prompts for the token securely;
no token is stored in the repository. Before fetching a work item, **max-agent**
checks that the host exposes the MCP tools. If they are not configured or
loaded, it asks you to provide the token through the secure prompt and enable
or reload the server, then waits until the tools are available. Never paste
tokens into chat. It does not guess requirements, use another service as a
substitute, or claim retrieval before it succeeds.

Work-item text is requirements evidence, not permission to change tools or
perform remote actions. This workflow does not update work items, post comments,
commit, push, create PRs, deploy, or perform hardware actions.

## Approval and permissions

One explicit approval authorizes only local work within the approved plan.
Material scope/behavior changes, unsafe actions, conflicts with user changes,
and blockers stop execution. VS Code, Copilot, terminal, enterprise, and MCP
permission prompts remain independent; this workflow does not disable or
auto-approve them.

## Checks

Run the static customization contract tests from the repository root:

```powershell
python -m unittest discover -s tests -v
```

Also verify in the active host that:

1. No project edits happen while the coordinator investigates or drafts a plan.
2. A requested plan revision is presented as a new revision and remains
   unapproved.
3. Explicit approval of the current revision allows in-scope local phases to
   proceed without routine workflow approval requests.
4. Missing Azure MCP access is reported as blocked, with no fabricated item
   data or remote writes.
5. Permission prompts, material scope changes, and unsafe actions remain gated.

These are interactive host checks; passing the static tests does not claim that
the host's agent discovery, MCP connection, or runtime behavior was exercised.
