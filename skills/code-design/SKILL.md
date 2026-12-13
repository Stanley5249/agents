---
name: code-design
description: Design conventions for state, resource ownership, cleanup, lint suppression, file size, and test synchronization. Use when planning, writing, or reviewing a new module, a lifecycle, a background job, or a refactor.
---

# Code design

- Files around 400 lines are a review signal, not a cap. Split along a concept boundary only when the current change already edits the file.

## State

- Use an enum or tagged union to represent mutually exclusive states.
- Centralize state transitions when only certain transitions are valid.

## Resources

- Give each resource one owner responsible for its lifecycle.
- Define cleanup once and run it on every exit, including cancellation.
- Log errors where they are handled.
- Explain why an error can be ignored.

## Lints

- Silence a lint at the narrowest scope with a reason. Turn a lint off project-wide only in the lint config, with a comment.

## Tests

- Test a rule at the layer that decides it. Keep decision logic apart from I/O and test it with plain inputs and outputs.
- Synchronize a test on an explicit event, such as a message, a channel end, or a virtual clock, instead of a fixed wait, because a wait fails on a slow machine and hides late events.
