# UI prototype

Use this branch when the question is what a page or interaction should look
like. For logic or state-model questions, use [LOGIC.md](LOGIC.md).

## Process

1. **State the question and scope.** Name the page or interaction and how many
   alternatives are being compared. Default to three distinct variants and
   use no more than five.
2. **Pick a permitted home.** Prefer a nearby existing page only when the
   relevant file edits are on the approved file map. Otherwise, put an
   explicitly requested planning artifact under MAX's ignored
   `work/<topic>/`; do not invent an unapproved route or edit production UI.
3. **Make variants meaningfully different.** Vary layout, information
   hierarchy, or primary affordance, not just colors and copy. Respect the
   project's existing UI conventions if those files are approved for
   inspection or change.
4. **Switch variants clearly.** Where an approved existing route is used,
   `?variant=` can make choices reload-stable and shareable. A small switcher
   can show the current variant and cycle between them; avoid intercepting
   arrow keys while an input, textarea, or editable region has focus. Keep
   prototype-only controls out of production behavior.
5. **Keep interactions safe and disposable.** Use in-memory or stub data by
   default; do not perform real mutations, remote requests, or persistence.
   Make the prototype's purpose and throwaway status clear.
6. **Hand back the comparison.** Surface how to view each variant and capture
   the user's preference and remaining questions. Do not promote a prototype
   directly to production or implement a winner without a separately approved
   MAX plan and build invocation.

Create files only at paths on the approved file map or as explicitly requested
planning artifacts under MAX's ignored `work/<topic>/`. A prototype request
does not bypass MAX approval or authorize adjacent cleanup.
