---
name: writing-for-agents
description: Write or revise skills and other documents agents consume, with precise routing, progressive disclosure, and verifiable completion criteria.
---

# Writing for Agents

Use this reference when writing a MAX skill, `AGENTS.md`, or a document that
agent guidance points to. MAX's approval, file-map, role, and repository
conventions govern every edit.

## Build a useful hierarchy

Separate **steps**—actions in order—from **reference**—rules and facts
consulted as needed. Keep what every path needs in the main document; place
branch-specific detail in a linked reference when the extra pointer is worth
the navigation. Group a concept's definition, rules, and caveats together.
Avoid both overlong documents and so many references that essential steps are
hidden.

## Make routing precise

A description or link is a context pointer: it names the material and tells
the agent which situation should trigger reading it. Put the trigger first,
name distinct cases clearly, and remove synonyms that do not represent
different branches. Keep always-loaded descriptions concise and useful.

For MAX skills, use the repository's `.github/skills/<name>/SKILL.md`
convention, make the folder and frontmatter `name` agree, and provide a
description that distinguishes when the skill applies. Follow nearby skill
files and the host's supported format; do not assume harness-specific
frontmatter fields or invocation behavior.

## State checkable completion

Every procedural step should end with a clear condition for knowing it is
done. Make that condition observable and demanding enough to prevent premature
completion, while keeping it inside the approved task. If an outcome depends
on a user decision, stop and ask rather than treating a recommendation as an
answer.

## Validate links and prune

- Check every relative Markdown link from the file containing it; keep
  references in the approved file map and ensure each target exists.
- Keep each rule's authoritative meaning in one place. Link to it instead of
  copying it into several skills.
- Prefer facts discoverable in repository files or configuration over a
  duplicate that can go stale. Document the unwritten convention, rationale,
  or pitfall that lookup cannot reveal.
- Remove stale, irrelevant, redundant, and unsupported instructions. Make
  positive directions the focus; retain prohibitions only when they are needed
  as clear guardrails.
- Preserve MAX's existing roles, tools, permissions, plan approval, and stage
  gates. Documentation never expands them.

Before calling a document complete, verify its metadata, triggers, steps,
completion criteria, relative links, scope, and consistency with MAX guidance.

---

Adapted from Matt Pocock's
`skills/productivity/writing-for-agents/SKILL.md` at commit
`5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and
provenance](../MATT-POCOCK-LICENSE.md).
