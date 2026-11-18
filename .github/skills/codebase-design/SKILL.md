---
name: codebase-design
description: Shared vocabulary for designing deep modules, choosing interfaces and seams, and improving testability within approved MAX scope.
---

# Codebase Design

Use this vocabulary when shaping a module, its interface, or the seam where
behavior varies. It is guidance for reasoning, not a separate design
workflow. MAX approval, domain language, and repository conventions remain
authoritative.

## Vocabulary

Use these terms consistently:

- **Module**: anything with an interface and an implementation, from a
  function to a package or a larger slice.
- **Interface**: everything a caller must know to use a module correctly:
  types, invariants, ordering, errors, configuration, and performance
  characteristics.
- **Implementation**: the module's internals. Use **adapter** for a concrete
  thing that fills a role at a seam.
- **Depth**: how much behavior a caller can use per unit of interface it must
  learn. A deep module hides substantial behavior behind a small interface; a
  shallow one exposes nearly as much complexity as it contains.
- **Seam**: the place where behavior can vary without editing the code at that
  point. The seam's location is distinct from the behavior behind it.
- **Adapter**: a concrete implementation that satisfies an interface at a
  seam.
- **Leverage**: the capability callers gain from depth.
- **Locality**: the concentration of change, knowledge, and verification in
  one place.

Prefer “module,” “interface,” and “seam” to vague substitutes such as
“component,” “API,” or “boundary.” Use domain-specific language where it has a
more precise meaning.

## Design questions

- Can the interface have fewer methods or simpler parameters?
- Can more behavior live behind that interface?
- Does deleting the module make complexity disappear, or spread it across
  callers?
- Can callers and tests observe behavior through the same seam?
- Do dependencies need to be accepted rather than created inside the module?
- Is a proposed seam justified by real variation, rather than a single
  hypothetical adapter?

Depth is a property of the interface, not a count of implementation lines.
Internal seams may help a module's own tests without becoming part of its
external interface. Tests should verify outcomes through the interface they
are meant to protect.

For dependency categories and deepening a cluster, see
[DEEPENING.md](references/DEEPENING.md). Apply any resulting code or test
changes only when authorized by the MAX plan and its file map.

---

Adapted from Matt Pocock's `skills/engineering/codebase-design/SKILL.md` at
commit `5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and
provenance](../MATT-POCOCK-LICENSE.md).
