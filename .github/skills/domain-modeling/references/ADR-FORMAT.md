# ADR format

ADRs record decisions and why they were made. Keep them concise; one short paragraph may be enough.

```md
# {Short decision title}

{One to three sentences covering the context, decision, and reason.}
```

Add optional status, considered options, or consequences only when they help a future reader. Use sequential names such as `0001-short-slug.md`, choosing the next number after inspecting the existing ADR directory.

Offer an ADR only when **all three** are true:

1. The decision is meaningfully hard to reverse.
2. A future reader would find it surprising without context.
3. It follows a real trade-off among alternatives.

Architecture, context boundaries, costly technology choices, hidden constraints, and non-obvious rejected alternatives can qualify. Easy-to-reverse or obvious choices generally do not.

Do not create or edit a project ADR unless its exact path is on the approved file map. An explicitly requested planning artifact may instead be placed under MAX's ignored `work/<topic>/`; this does not bypass approval or authorize implementation.
