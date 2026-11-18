# Deepening a Cluster

Use the vocabulary in [SKILL.md](../SKILL.md): **module**, **interface**,
**seam**, and **adapter**. This reference helps reason about grouping behavior
behind a smaller interface; it does not authorize a refactor.

## Dependency categories

Classify dependencies before choosing how a deepened module should be tested:

1. **In-process**: pure computation or in-memory state. Test through the
   resulting interface.
2. **Locally substitutable**: a local test implementation exists, such as a
   test database or in-memory filesystem. Use it when repository conventions
   support it; avoid adding a new dependency just to obtain one.
3. **Remote but owned**: a service the project controls. A port at the seam
   can keep behavior in the module while a production adapter handles
   transport and a local adapter supports tests, if both are justified.
4. **External**: a third-party service outside the project's control. Keep its
   dependency behind an injected interface and use a focused test double when
   needed.

## Seam discipline

One adapter can indicate a hypothetical seam; multiple justified adapters
usually indicate real variation. Avoid adding indirection without a concrete
need. Keep internal seams private to the module unless callers genuinely need
them as part of its interface.

## Testing a deepened module

Test behavior at the deepened module's interface rather than layering tests
for every former shallow module. Remove or replace prior tests only as part of
an approved change. Assert observable outcomes and keep tests resilient to
internal refactoring.

---

Adapted from Matt Pocock's
`skills/engineering/codebase-design/DEEPENING.md` at commit
`5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and
provenance](../../MATT-POCOCK-LICENSE.md).
