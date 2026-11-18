---
name: prototype
description: Create a throwaway prototype only when requested, to answer a specific logic or UI design question.
---

# Prototype

A prototype is disposable evidence for one design question, not production
implementation. Create prototype files only after the user explicitly asks for
a prototype. First state the question being tested and choose the matching
branch:

- **Logic, state transitions, or data shape** → [logic
  prototype](references/LOGIC.md).
- **Visual layout or interaction design** → [UI
  prototype](references/UI.md).

If the request is ambiguous, ask which question they want answered. Do not
silently create files or treat a prototype request as approval to implement
the resulting design.

## File and behavior boundaries

- Prototype files may be created only at exact paths on the approved file map,
  or as explicitly requested planning artifacts under MAX's ignored
  `work/<topic>/`. The latter are planning artifacts, not project edits.
- MAX approval gates remain authoritative. A prototype never expands the
  approved file map, starts implementation, or grants permission for other
  project edits.
- Keep state in memory by default. If persistence itself is the question,
  explain the exception and use only a path and approach explicitly allowed by
  the approved plan.
- Prefer a small, runnable, clearly labeled throwaway artifact and make its
  relevant state visible. Avoid dependencies, remote data, tracker writes,
  branches, commits, and pushes.
- Do not promote prototype code directly to production. After the user
  evaluates it, summarize the finding; any implementation returns through
  MAX's planning and approval workflow.

## Choose the branch

Read the linked reference for the selected branch before creating anything.
Keep a logic model separate from its display, or keep UI variations distinct
enough to compare. For a UI prototype, use an existing route or component only
if the exact edit is approved; otherwise keep the explicitly requested
planning artifact under `work/<topic>/`.
