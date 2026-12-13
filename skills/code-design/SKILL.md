---
name: code-design
description: Use when designing, implementing, reviewing, or refactoring code involving state, resources, subprocesses, error handling, file organization, or test synchronization.
---

# Code design

## File size

- Aim for 400 lines or fewer per file to keep files easy to navigate.
- Keep related code together when splitting would make it harder to follow.
- Limit file splits to files already involved in the change.

## State

- Use an enum or tagged union to represent mutually exclusive states.
- Centralize state transitions when only certain transitions are valid.

## Resources

- Give each resource one owner responsible for its lifecycle.
- Define cleanup once and run it on every exit, including cancellation.
- When cancellation must stop multiple processes, manage them as a process group or Windows job object.
- Log errors where they are handled.
- Explain why an error can be ignored.

## Lints

- Suppress a lint at the narrowest scope and explain why.
- Disable project-wide rules in the linter configuration.

## Tests

- Test each rule where the decision is made.
- Separate decision logic from I/O.
- Wait for explicit events in tests instead of using fixed delays.
- Review tests for duplication when they exceed the implementation in length.
- Consolidate cases that differ only in inputs and expected outputs using parameterized tests.
