# Good and Bad Tests

Tests should specify behavior callers care about, through a suitable public
interface. Follow the target repository's approved test scope, framework, and
conventions first.

## Good tests

```typescript
test("user can retrieve a created account", async () => {
  const account = await createAccount({ name: "Ada" });

  expect(await getAccount(account.id)).toEqual(account);
});
```

This tests an observable outcome, uses the interface, and states what the
system guarantees without depending on its internal structure.

## Tests to avoid

- **Implementation-coupled**: asserting private methods, internal call order,
  or a mock of a module the test owns. These fail on harmless refactors.
- **Tautological**: calculating the expected value with the same logic as the
  implementation. Use an independently known literal or specified example.
- **Side-channel verification**: checking internal storage when the caller
  contract is observable through the module's interface.
- **Bulk speculative tests**: writing a large batch before learning from
  implementation. Prefer one behavior test and one minimal change per slice.

Choose a seam that reaches the planned behavior. If no suitable seam fits the
approved scope, report the gap rather than adding an unapproved test surface or
changing unrelated files.

---

Adapted from Matt Pocock's `skills/engineering/tdd/tests.md` at commit
`5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and
provenance](../../MATT-POCOCK-LICENSE.md).
