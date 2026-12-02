# Mocking

Use real collaborators when they are practical within the target repository's test conventions. Mock at an external or otherwise uncontrollable seam when the test needs a deterministic, isolated response.

Good candidates include third-party APIs, time or randomness, and costly external resources. A database or filesystem may have a local test implementation; follow the repository's guidance rather than defaulting to a mock.

Avoid mocking modules the change owns or internal collaborators merely to assert call counts and ordering. Those tests describe implementation, not behavior, and tend to break during refactoring.

When a test double is needed, keep it specific to the dependency and scenario. Prefer injecting a dependency at an existing approved seam over adding a generic abstraction solely for tests. Any interface or dependency change must remain inside the approved file map and plan.

---

Adapted from Matt Pocock's `skills/engineering/tdd/mocking.md` at commit `5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and provenance](../../MATT-POCOCK-LICENSE.md).
