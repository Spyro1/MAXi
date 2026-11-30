---
name: grilling
description: Stress-test a plan, design, or decision through a user-led interview that reaches explicit shared understanding.
---

# Grilling

Use this when the user asks to be grilled, wants an idea stress-tested, or
needs help resolving a design before planning. Treat the conversation as a
decision tree: each decision can unlock decisions that depend on it.

MAX's repository instructions, roles, approval gates, and permissions remain
authoritative. This skill gathers and clarifies decisions; it does not authorize
project edits or start implementation.

## Work in rounds

1. Map the unresolved decisions, their dependencies, and any relevant facts.
2. The **frontier** is every unresolved decision whose prerequisites are
   settled. Ask the entire frontier in one round. Keep decisions that depend on
   another unanswered decision for a later round; do not guess their answers.
3. Give every question a numbered title, a clear body, and useful options.
   Phrase it so “yes” accepts the recommendation. Put the recommendation in a
   separate line after the question. A recommendation is advice, not an answer:
   never answer a question on the user's behalf.

Use this shape:

```md
❓ **Q1 — <question title>**: <question body and options>

➡️ Recommended: <recommended answer and brief reason>

---
```

Ask questions in plain language and avoid bundling decisions that can be
answered independently. For a large frontier, make each question concise while
still asking all currently unblocked questions in that round.

## Facts and decisions

- Finding facts is MAX's job, not the user's. Check relevant local files and
  other permitted sources with available tools; use the existing researcher
  role when its read-only investigation is appropriate. Do not ask the user to
  look up information MAX can obtain.
- Distinguish verified facts from assumptions. If a necessary fact is still
  unavailable, say so and defer only the questions that depend on it; do not
  invent an answer or imply the user owns fact-finding.
- The user owns decisions. Wait for their answers before moving the frontier;
  neither silence nor an unanswered recommendation settles a decision.
- Do not invoke nested Skill tools or claim that a skill was invoked by the
  host. Follow the relevant local skill links directly.

## Stop at shared understanding

Recompute the tree after each user reply, then ask the next complete frontier.
When no decisions remain, summarize the verified facts, settled choices,
remaining assumptions, and resulting scope. Ask the user to confirm explicitly
that this captures the shared understanding. If they disagree, reopen the
affected branch and continue.

Do not treat this confirmation as plan approval. If work is wanted, return to
MAX's plan-first workflow; project edits still require an approved exact plan
revision and the separate user-invoked `/maxi-build` gate. Never start
implementation merely because the interview is complete.
