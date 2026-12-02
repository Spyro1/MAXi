---
name: diagnosing-bugs
description: Diagnose a hard, intermittent, or performance-related bug through reproduction, minimization, hypotheses, approved instrumentation, and verification.
---

# Diagnosing Bugs

Use this discipline for a bug that resists a first look. MAX's assigned roles, repository instructions, approved plan, file map, and checks stay in control. Do not treat diagnosis as permission to edit or instrument unapproved files.

## 1. Reproduce

Build the tightest available pass/fail loop that exercises the reported behavior: usually a test, then a local command or a repeatable fixture. Make the signal specific to the user's symptom, deterministic, and as fast as practical. Run it and record a redacted command and result. If no usable loop can be built, state what is missing and ask for an appropriate redacted artifact or access; do not present an untested theory as a diagnosis.

Redact credentials, personal data, and unrelated sensitive content from commands, logs, traces, and screenshots before sharing them. If redaction removes the evidence needed to proceed, ask for a safer artifact.

## 2. Minimize

Reduce the failing input, setup, and steps one at a time, rerunning the loop after each change. Keep the smallest case that still reproduces the same reported symptom. Confirm the minimized case is load-bearing before hypothesizing.

## 3. Hypothesize

List three to five ranked, falsifiable explanations. For each, state what observation or controlled change would support or disprove it. Share the list for user correction when useful, then test explanations against evidence rather than changing several variables at once.

## 4. Instrument

Prefer read-only inspection, a debugger, or a targeted existing diagnostic. Each probe should distinguish a stated hypothesis. For performance issues, measure a baseline and compare equivalent runs.

Any new or temporary instrumentation is still a project edit: it must be within the approved file map and authorized task. If that map does not permit the instrumentation, use an allowed read-only probe or stop and request a plan revision. Redact captured output, mark temporary diagnostics clearly, and remove them within the approved scope.

## 5. Fix and regress

Write a regression test at a seam that reproduces the actual failure, before the fix, when the approved task permits it. Confirm the test fails for the reported reason, apply the smallest in-scope fix, then confirm it passes. If there is no suitable approved seam, report that architectural limitation instead of creating an unapproved one.

## 6. Verify and clean up

Rerun the original reproduction loop and the task-assigned checks. Remove temporary instrumentation and throwaway artifacts only when their paths are approved. Report the evidence, remaining uncertainty, and any blocked check.

---

Adapted from Matt Pocock's `skills/engineering/diagnosing-bugs/SKILL.md` at commit `5863806dd4e15c63174bee4e7515a4256792ecfa`. See the [MIT notice and provenance](../MATT-POCOCK-LICENSE.md).
