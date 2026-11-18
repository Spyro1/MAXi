---
name: domain-modeling
description: Clarify project-specific language and record consequential domain decisions without bypassing MAX approval.
---

# Domain modeling

Use this when discussing domain terminology, shaping a domain model, or
considering a glossary or architecture decision record (ADR). Challenge
ambiguous or conflicting terms, propose precise alternatives, and test
relationships with concrete scenarios. Check relevant local code when a claim
about current behavior needs verification; MAX's existing roles and
permissions govern any investigation.

## Capture only when permitted

- Keep a glossary focused on project-specific domain language, not
  implementation details or general programming vocabulary. Use the
  [glossary format](references/GLOSSARY-FORMAT.md).
- Offer an ADR only when the choice is hard to reverse, surprising without
  context, and the result of a real trade-off. Use the
  [ADR format](references/ADR-FORMAT.md).
- First record clarified terms and candidate decisions in the conversation or
  plan. Edit project glossary/ADR files only if their exact paths are on the
  approved file map. A planning artifact under MAX's ignored
  `work/<topic>/` is allowed only when the user explicitly requests it.
- These boundaries never bypass MAX approval, expand an approved file map, or
  authorize implementation. A conversation-level confirmation is not plan
  approval.

When the relevant context or meaning is unclear, ask the user rather than
silently choosing a definition. Keep unresolved options explicit.
