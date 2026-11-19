# MAX agents

MAX is a local, plan-first workflow for turning a work request into reviewed
changes. It coordinates a small set of roles instead of giving one agent
unlimited permission.

## How it works

- **max-agent** takes the request, coordinates the work, and reports the result.
- **planner** turns requirements and local evidence into a measurable plan.
- **researcher** and **item-reader** perform bounded, read-only investigation.
- **implementer** changes only the approved file map.
- **reviewer** checks the completed work.

Small tasks may be handled directly, but the same approval and scope boundaries
still apply. Agent files describe intended behavior; their presence does not
prove that a host has registered or invoked them.

## Use MAX

1. Ask **max-agent** for work in plain language, or use `/max-plan` for plan-only
   work.
2. Review the proposal and its exact file map.
3. Approve only by naming the exact displayed `plan_id` and `revision`.
   Ambiguity, silence, or a changed revision is not approval. Approval records
   the decision; it does not start implementation.
4. Separately invoke `/max-build <selector>` to execute an approved,
   dependency-ready stage. For example, use `/max-build next` for the next
   unfinished stage.

Investigations and planning are read-only. Implementation remains limited to
the approved file map and must stop for material scope changes or conflicts.
Host, terminal, editor, and MCP permission prompts remain separate and are
never auto-approved. MAX does not perform remote writes: it does not update
work items, commit, push, create pull requests, or deploy.

For optional MCP host setup and bundled server details, see:

- [MCP host configuration](docs/mcp/README.md)
- [Bundled SonarQube MCP server](src/max_mcp_server/README.md)
