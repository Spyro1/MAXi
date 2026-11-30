---
name: ask-maxi
description: Route a request to an installed MAXi skill or an existing MAXi workflow.
---

# Ask MAXi

Use this router when the right MAXi skill or workflow is unclear. Read the
recommended skill's `SKILL.md` before applying it; this list is an index, not a
substitute for its instructions.

## Pick a route

- **Clarify a design or decision**: use `/grill-with-docs` in a repository,
  `/grill-me` when no repository is involved, or `/grilling` when the interview
  primitive itself is wanted. Use `/domain-modeling` for domain terms and
  consequential decision candidates.
- **Answer one design question with a prototype**: use `/prototype` only when
  the user asks for one.
- **Plan and build work**: use `/plan` to prepare a plan, then wait for approval
  of its exact revision. The user starts implementation separately with
  `/maxi-build <selector>`. Never treat a design confirmation as plan approval.
- **Build or fix test-first**: use `/tdd` within an approved MAX task and its
  permitted file map.
- **Investigate a hard bug**: use `/diagnosing-bugs` when an issue resists a
  first look or is intermittent; use `/maxi-build` for approved changes.
- **Shape a module or seam**: use `/codebase-design` for its shared vocabulary.
- **Write agent-facing guidance**: use `/writing-for-agents` for skills,
  `AGENTS.md`, or documents agents are directed to read.
- **Keep implementation lean**: use `/ponytail` for coding tasks. Use
  `/ponytail-review` for a requested diff review, `/ponytail-audit` for a
  repository-wide audit, or `/ponytail-help` for Ponytail usage.

Choose the narrowest applicable route. MAX's repository instructions, assigned
roles, approved scope, tools, and stage gates remain authoritative. Skills
provide guidance; they do not add roles, permissions, or a parallel lifecycle.
If a request does not fit an installed skill or existing MAX workflow, explain
the gap rather than routing to an unavailable capability.

---

Adapted from Matt Pocock's `skills/engineering/ask-matt/SKILL.md` at commit
`5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and
provenance](../MATT-POCOCK-LICENSE.md).
