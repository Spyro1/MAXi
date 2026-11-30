# MAXi Agentic System Guidelines

## Ponytail

Use the local Ponytail skills in `.github/skills/` to keep solutions small
without cutting correctness, validation, security, accessibility, or required
error handling.

- Use `ponytail` for coding, fixing, refactoring, dependency selection, and
  other implementation tasks. It is the default lean-solution mode.
- Use `ponytail-review` for explicit change, diff, PR, or code-review requests.
- Use `ponytail-audit` for whole-repository audits.
- Use `ponytail-debt` to report deferred `shortcut:` or legacy `ponytail:`
  decisions.
- Use `ponytail-gain` only when the user asks about Ponytail's benchmark impact.
- Use `ponytail-help` when the user asks how Ponytail modes or commands work.

These are on-demand skills. Select the narrowest matching skill instead of
loading every Ponytail skill for every task. The existing MAX workflow,
approval gate, specialist boundaries, and repository-specific instructions
remain authoritative.
