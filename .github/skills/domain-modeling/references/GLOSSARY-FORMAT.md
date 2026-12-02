# Glossary format

Use a context heading, a short description of the context, and a `Language` section. Keep each definition to one or two sentences and define what a term means in this project.

```md
# {Context name}

{One or two sentences describing this context and why it exists.}

## Language

**{Canonical term}**:
{Concise, project-specific definition.}
_Avoid_: {Ambiguous or nonpreferred alternatives}
```

Be opinionated when several terms describe the same concept: choose one canonical term and list misleading alternatives under `_Avoid_`. Include only terms specific to the project's context; exclude general programming concepts. Group terms under subheadings only when useful.

For a single context, keep one glossary at the project root. For multiple contexts, use a root `GLOSSARY-MAP.md` linking each context glossary and describing important relationships. Inspect existing project documentation before choosing locations. Creating or editing a project glossary or map is permitted only when the exact file is on the approved file map; an explicitly requested planning artifact may instead live under MAX's ignored `work/<topic>/`. Neither permits work outside MAX's approval gates.
