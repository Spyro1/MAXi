# Logic prototype

Use this branch when the question concerns business logic, state transitions,
or data shape. If the user is really asking what a screen should look like,
use [UI.md](UI.md).

## Process

1. **State the question.** Briefly name the model and the uncertainty to
   resolve in visible, plain language.
2. **Choose a small logic shape.** Use a pure reducer, explicit state machine,
   plain-data functions, or a small module with a clear method surface,
   whichever fits the question. Keep the model independent of the DOM and
   presentation.
3. **Build only when explicitly requested and permitted.** Prefer one
   self-contained HTML/CSS/JavaScript artifact that opens locally without a
   server or added dependency. Place it only on an approved file map or, when
   explicitly requested as planning work, under MAX's ignored
   `work/<topic>/`.
4. **Make the state inspectable.** Render the full relevant state in readable
   domain language after each action. If useful, provide always-available
   free-play actions and repeatable guided scenarios for the happy path, an
   awkward edge case, and an invalid action.
5. **Hand back the learning.** State what the prototype suggests and what
   remains uncertain. Do not turn the result into implementation without a
   separately approved MAX plan and build invocation.

Keep all state in memory by default; use persistence only when persistence is
explicitly the design question and the approved plan allows it. Do not connect
to production systems or remote data.

## Keep it disposable

Use plain HTML/CSS/JavaScript where a shareable local page is appropriate. Do
not add tests, frameworks, bundlers, abstractions, or polish unrelated to the
question. The UI is a thin shell over logic that can be evaluated separately.
Do not commit, create a branch, or ship the prototype as production code.
