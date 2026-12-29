---
name: coding
description: Use when designing, developing, reviewing, debugging, or testing software, including reusable scripts and dependencies. Skip temporary scripts used only to complete another task.
---

# Coding

Read the guide that matches the task:

- [Python](references/python.md)
- [Rust](references/rust.md)
- [JavaScript](references/javascript.md)
- [Pixi](references/pixi.md)

## Tools

- Prefer to add a tool as a dev dependency when it needs the project environment. Otherwise, use the latest release through a global installation, `bunx <tool>@latest`, or `uvx <tool>@latest`.
- Use package managers' lock flags only in CI, and only when the action does not already enforce the lockfile.

## Files

- Aim for around 400 lines of production code per source file when modularization can improve maintenance and readability.

## Lints

- Prefer to set the strictest linting and type-checking modes in the project configuration.
- Suppress a rule within a small scope and write down why.
- Disable a rule at file scope or above in the project configuration.

## Logging

- Introduce logging into the application early.

## Data

- Use libraries for parsing external data instead of parsing it manually.
