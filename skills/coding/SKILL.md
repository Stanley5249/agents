---
name: coding
description: Use when designing, developing, reviewing, debugging, or testing software, including reusable scripts and dependencies. Skip temporary scripts used only to complete another task.
---

# Coding

Read the relevant guides:

- [Python](references/python.md)
- [Rust](references/rust.md)
- [JavaScript, TypeScript and Svelte](references/javascript.md)
- [Pixi](references/pixi.md)

## Defaults

- Prefer dev dependencies for tools needing the project environment. Otherwise prefer latest global releases, `bunx <tool>@latest` or `uvx <tool>@latest`.
- Use lock flags only in CI when the action doesn't enforce the lockfile.
- Aim for around 400 lines of production code per file when splitting improves readability and maintenance.
- Prefer the strictest lint and type settings in project configuration.
- Keep suppressions narrow and explain why. Configure file-wide or broader exceptions in project settings.
- Add application logging early.
- Parse external data with libraries.
