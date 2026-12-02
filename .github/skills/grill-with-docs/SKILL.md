---
name: grill-with-docs
description: Interview the user about a design while capturing approved domain terms and decision candidates in permitted documentation.
---

# Grill with docs

Use this when the user wants a design interview and documentation of the resolved domain language or important decisions. Follow the [grilling interview](../grilling/SKILL.md) and [domain-modeling guidance](../domain-modeling/SKILL.md) directly; do not call a nested Skill tool or claim that one was invoked.

Keep glossary terms separate from implementation details, and offer an ADR only for a difficult-to-reverse, surprising choice made after a real trade-off. Capture discoveries in the conversation or an appropriate planning artifact first. Edit a project glossary or ADR only when its exact path is on the approved file map, or when the user explicitly requests a planning artifact under MAX's ignored `work/<topic>/` directory. Neither option bypasses MAX approval or starts implementation.

End with the grilling skill's explicit shared-understanding confirmation gate. If the user confirms and wants implementation, return to MAXi planning; the confirmation itself is not approval.
