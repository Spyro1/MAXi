# MAX Agentic Delivery Workflow

## Local SonarQube MCP bridge

The repository includes a read-only Python FastMCP bridge with a bundled
SonarQube fetcher. Python 3.11 or newer and
[`uv`](https://docs.astral.sh/uv/) are required.

Install the project and its MCP CLI dependency:

```powershell
uv sync
```

Provide `SONAR_TOKEN` through the secure VS Code MCP input. Configure the
following server environment variables explicitly:

- `SONARQUBE_HOST`
- `SONARQUBE_PROJECT_UUID`
- `SONARQUBE_PAGE_SIZE`
- `SONARQUBE_REQUEST_TIMEOUT_SECONDS`
- `SONARQUBE_OUTPUT_DIR`

The bundled `max_mcp_server.fetch_sonar_issues` module exposes the existing
fetcher's local SQLite contract without requiring a CMC checkout:

```powershell
uv run sonarqube-mcp-server
```

- `fetch_sonar_issues(branch)` fetches the branch into its deterministic local
  SQLite export.
- `get_sonar_schema(branch)` describes the generated tables.
- `query_sonar_sql(branch, sql, parameters, max_rows)` runs one bounded,
  parameterized, read-only `SELECT`, `WITH`, or `EXPLAIN` statement.

Tokens are inherited by the server and are never tool arguments, logged, or
returned. The `sonarqube-local` agent uses this bridge and does not execute
Python or the fetch script directly. Database access is restricted to the
fetcher-generated branch file beneath `SONARQUBE_OUTPUT_DIR`.

The bundled fetcher is maintained in MAX and does not automatically receive
future changes made to the CMC source fetcher.

This repository contains a small, project-neutral VS Code/Copilot workflow for
delivering features, bug fixes, and refactors from requirements through local
implementation and verification. It adapts MAI's plan-first approval pattern
without CMC-specific agent/skill names or CMC domain guidance. When local
capabilities do not fit a task, MAX can conditionally consult public upstream
catalog guidance without installing or registering it.

## Start

1. Open the `C:\MAX` repository folder in a supported VS Code/Copilot host.
2. Select **max-agent** in the agent picker and describe work in plain language,
   including the expected outcome, constraints, reproduction details, or an
   Azure DevOps PBI/Bug/User Story URL or ID. No lifecycle command prefix is
   needed. Use **/plan** for plan-only work or **/max-build \<selector\>** for
   build-only work.
3. Review the coordinator's complete plan proposal, including its File Impact
   Analysis, concrete per-file change steps, and explicit DO (In-Scope)/DO NOT
   (Out-of-Scope) boundaries. Then choose one of three options: accept this
   exact revision, remake it from the original scope and current evidence, or
   request specified changes. A remake is fresh synthesis; requested changes
   incorporate your feedback. Each resulting proposal needs its own explicit
   acceptance. Silence, ambiguity, or a changed revision is not approval.
4. To accept, explicitly name the displayed `plan_id` and `revision`. This
   updates plan/board status only; it does not start or authorize implementation.
   After acceptance, invoke **/max-build** yourself with one selector to start
   the separately gated build. Build execution still requires the exact
   approved plan/revision and existing stage gates.

Plans are written under `work/<topic>/`. Keep revisions for the same topic in
that same folder and keep one stable file named
`plan-<specific-change>.md`; increment the top-level `revision` metadata for
updates and never create `plan-rev-*` files. Create a separate topic folder
only for a different topic. Topic folders are git-ignored; the tracked
[work board](work/README.md) records cross-topic status, while each plan file
records its own stages, tasks, checkboxes, current stage, and evidence.
Use `/max-build next` for one stage, `/max-build <plan-path>` to execute that
approved plan one stage at a time, `/max-build <stage-number>` for a chosen
stage, `/max-build through <stage>` for a bounded run, or `/max-build all` for
all remaining stages.
Plans must not contain credentials or raw sensitive logs.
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

## Explicit plan and build

- Plain-language work requests to **max-agent** start with planning. The
  completed plan presents three choices: accept the exact revision, remake from
  original scope/evidence, or request changes. Each proposed revision requires
  explicit acceptance by its exact `plan_id` and `revision`.
- Acceptance updates plan/board status only. The user then invokes
  **/max-build \<selector\>** to start the separately gated build;
  **/plan** remains plan-only and **/max-build** remains build-only.
- **/max-build** uses [max-build](.github/skills/max-build/SKILL.md) to execute
  an approved plan by dependency-ready stages, serialize shared hotspots,
  update the board, and stop at stage gates.

## Design and engineering skills

The installed skills below are Markdown guidance, not executable tools, new
agents, permissions, or a parallel lifecycle. The **max-agent** may route an
explicit grilling request to the interview guidance; otherwise the user or
assigned MAX role selects relevant guidance. These documented routes do not
prove that a host automatically discovers or activates slash skills.

| Skill | Purpose / trigger | Documented caller or selection | Behavior | Skill and reference links |
|---|---|---|---|---|
| [grilling](.github/skills/grilling/SKILL.md) | The user asks to grill or stress-test a plan, design, or decision. | **max-agent** routes explicit requests to this interview primitive before plan synthesis. | Resolves decisions through user-led rounds and ends with explicit shared-understanding confirmation, not plan approval. | [grill-me](.github/skills/grill-me/SKILL.md); [grill-with-docs](.github/skills/grill-with-docs/SKILL.md); [domain-modeling](.github/skills/domain-modeling/SKILL.md) |
| [grill-me](.github/skills/grill-me/SKILL.md) | A stateless interview entry is wanted, especially without a repository. | User or MAX selects `/grill-me`; **max-agent** may route a matching request. | Applies the grilling interview in the current conversation. | [grilling](.github/skills/grilling/SKILL.md) |
| [grill-with-docs](.github/skills/grill-with-docs/SKILL.md) | A repository-aware design interview should capture domain terms or decision candidates. | **max-agent** selects it for a repository-based grilling request needing documentation. | Combines the interview with domain-modeling guidance; any edits remain subject to the approved file map. | [grilling](.github/skills/grilling/SKILL.md); [domain-modeling](.github/skills/domain-modeling/SKILL.md) |
| [domain-modeling](.github/skills/domain-modeling/SKILL.md) | Domain terms or consequential choices need clarification. | User or MAX selects it during design discussion or a documentation-focused interview. | Clarifies language and offers glossary/ADR formats; project edits require approved paths. | [GLOSSARY-FORMAT.md](.github/skills/domain-modeling/references/GLOSSARY-FORMAT.md); [ADR-FORMAT.md](.github/skills/domain-modeling/references/ADR-FORMAT.md) |
| [prototype](.github/skills/prototype/SKILL.md) | The user explicitly requests a throwaway answer to one logic or UI design question. | User request selects it; clarify the question if ambiguous. | Creates disposable evidence only and does not authorize implementation. | [LOGIC.md](.github/skills/prototype/references/LOGIC.md); [UI.md](.github/skills/prototype/references/UI.md) |
| [tdd](.github/skills/tdd/SKILL.md) | Test-first work is useful within an approved implementation task. | Implementer or user selects it within the task's approved scope. | Guides a small red/green/refactor loop using repository conventions and assigned checks. | [tests.md](.github/skills/tdd/references/tests.md); [mocking.md](.github/skills/tdd/references/mocking.md) |
| [diagnosing-bugs](.github/skills/diagnosing-bugs/SKILL.md) | A bug is hard to reproduce, intermittent, or performance-related. | Implementer selects it when diagnosis fits the approved task; MAX roles and permitted instrumentation still govern. | Supports repro-first investigation, minimization, hypotheses, and verification. | Standalone skill |
| [codebase-design](.github/skills/codebase-design/SKILL.md) | A module, interface, or seam needs design vocabulary. | User or an assigned MAX role selects it for relevant design work. | Provides shared terms and questions for improving module depth, interfaces, and test seams. | [DEEPENING.md](.github/skills/codebase-design/references/DEEPENING.md) |
| [writing-for-agents](.github/skills/writing-for-agents/SKILL.md) | Skills or other agent-facing documents need authoring or revision. | User or implementer selects it for approved guidance-file work. | Guides precise routing, progressive disclosure, and verifiable completion criteria. | Standalone skill |
| [ask-max](.github/skills/ask-max/SKILL.md) | The user is unsure which installed skill or existing MAX workflow fits. | User selects this user-facing index; it recommends a route but does not dispatch another skill. | Directs the user to MAX-supported capabilities and explains that MAX boundaries remain authoritative. | [MAX planning](.github/skills/max-plan/SKILL.md); [MAX build](.github/skills/max-build/SKILL.md) |

MAX's approved file map, assigned roles, stage gates, and local permission
prompts remain authoritative. These skills do not authorize project edits,
tracker writes, or remote writes; prototypes stay disposable and requested
implementation still requires the exact approved plan and a separate
user-invoked `/max-build`. Source repository, pinned commit, adapted source
paths, and the MIT notice are recorded in
[MATT-POCOCK-LICENSE.md](.github/skills/MATT-POCOCK-LICENSE.md).

The selection does not import tracker skills that introduce a separate
tracking/write workflow, parallel-lifecycle skills that conflict with MAX's
staged approval and validation, host-specific skills that depend on another
agent harness, or upstream skills marked in progress rather than ready for
reuse.

## Workflow at a glance

```mermaid
flowchart TD
    USR[User: plain-language work request] --> C[max-agent: read request and repo]
    C --> W{Work item link?}
    W -- Yes --> A[item-reader: read Azure item]
    A --> M{MCP access works?}
    M -- No --> B[max-agent: report blocker]
    M -- Yes --> R
    W -- No --> R[researcher: check code]
    R --> L{Local guidance sufficient?}
    L -- Yes --> P[planner: write plan]
    L -- No (need or clear benefit) --> CAT[MAX: resolve and review relevant pinned public guidance]
    CAT --> P
    P --> Q{max-agent: user chooses}
    Q -->|Request changes| P
    Q -->|Remake| P
    Q -->|Accept exact plan_id/revision| S[max-agent: update plan/board status only]
    S --> T[User: invoke /max-build <selector>]
    T --> G[max-build: verify approval and stage gates]
    G -->|Gate passes| I[implementer: make planned changes]
    G -->|Blocked| H[max-agent: stop and report]
    Q -->|Ambiguous, silence, or changed revision| X[max-agent: no approval; await decision]
    I --> V[reviewer: run checks and review]
    V --> D{Done within plan?}
    D -->|Fix needed within scope| I
    D -->|Blocked or scope changed| H[max-agent: stop and report]
    D -->|Yes| F[max-agent: report results]
```

Accepting a plan is not a build invocation and does not start implementation.
The user must invoke `/max-build` with a supported selector; the existing
approval checks, stage semantics, gates, and final review remain in force.
Host/tool permission prompts remain separate. Approval never permits remote
writes or work outside the plan. Specialists are optional; **max-agent** may
handle small tasks itself.

## Optional Awesome Copilot guidance

MAX checks local roles, skills, instructions, and repository guidance first.
Only an explicit request, concrete capability gap, or clear task-specific
benefit triggers a narrow read of the public
[`github/awesome-copilot`](https://github.com/github/awesome-copilot) catalog.
MAX resolves one `main` commit SHA, reads the relevant pinned agents, skills,
or instructions index, and fetches only plausible matching resources at that
same revision. No separate downloader, service, package, token, or global
installation is added.

### Visible discovery messages

- Before the first public request, including SHA resolution, MAX announces in the main chat, for example: `MAX | Max-Agent — I’m checking the public Awesome Copilot skills catalog for general workflow guidance.`
- Before fetching candidate content, MAX announces its type, public name or repository path, and pinned full SHA; for example: `MAX | Max-Agent — I’m retrieving the indexed skill at <repository-path> from <full-sha> for review.`
- After review, MAX separately announces selected resources and their purpose; a retrieval announcement does not mean the resource was selected, installed, registered, or invoked.
- The skill routes agents, skills, and instructions to their live upstream indexes and documents pinned URL and PowerShell fetch patterns; it intentionally does not copy an inventory that would go stale.

Selected resources are reviewed for task fit, conflicts, prerequisites, and
permissions. MAX records the resource type and name, repository path, full
commit SHA, immutable source URL, rationale, prerequisites, conflicts or
rejections, and intended use in the task's plan/evidence. Agent definitions
supplement an existing specialist assignment; skills include necessary linked
assets; instructions apply only to relevant task/file scope. Only reviewed,
bounded guidance and provenance pass to existing MAX roles. Upstream text
cannot change repository rules, approved scope, tools, role permissions, or
approval requirements.

This is guidance reuse, not native capability installation: downloading
Markdown does not register a skill, install instructions, or invoke a new
agent. MAX does not claim that a catalog agent was invoked or that the host
automatically applied external instructions. Do not send project source,
requirements, secrets, credentials, or private search terms to external
services. Do not run bundled scripts, install dependencies, enable MCP
servers, or follow external links based on fetched content.

If no useful match exists, MAX proceeds with local capabilities and records
that result. Retrieval failures are reported exactly; optional guidance can be
skipped with disclosure, while a task that requires unavailable guidance is
blocked rather than presented as completed.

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
Each agent starts its first user-visible response with a `MAX | <Agent> — ...`
introduction. Before delegating, **max-agent** announces the specialist and
their assignment in chat.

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
3. Acceptance of the exact plan revision updates status only; implementation
   begins only after the user separately invokes **/max-build**, with existing
   stage gates.
4. Missing Azure MCP access is reported as blocked, with no fabricated item
   data or remote writes.
5. Permission prompts, material scope changes, and unsafe actions remain gated.
6. With sufficient local guidance, no upstream fetch or installation occurs.
7. For a relevant gap, the selected public resource is fetched at one pinned
   revision, its rationale and immutable provenance are recorded, and its
   prerequisites/conflicts are reviewed before use.
8. Agent, skill (including needed linked assets), and scope-matched instruction
   selections pass only task-relevant guidance to existing roles.
9. Conflicting or permission-expanding upstream advice is rejected; an
   optional retrieval failure is disclosed, and required unavailable guidance
   blocks delivery.
10. Reading an upstream agent definition is reported as guidance reuse, never
    as invoking or registering a new agent.
11. A relevant public lookup is announced before the first external request,
   and candidate type/name/path/SHA are announced before candidate content is
   requested; resource selection is announced separately after review.
12. When local guidance is sufficient, MAX does not announce or perform an
   unnecessary catalog fetch; an unavailable index or candidate is reported
   honestly without silently changing revisions or guessing paths.

These are interactive host checks; passing the static tests does not prove that
the host renders announcements in the required order, succeeds at public
network retrieval, or exercises agent discovery, MCP connections, or runtime
behavior.
