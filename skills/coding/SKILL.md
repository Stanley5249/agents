---
name: coding
description: Write, fix, refactor, review, and test code, and manage its language tools and dependencies. Use when working in Python, Rust, JavaScript, TypeScript, Svelte, or any other language, or when changing files such as pyproject.toml, pixi.toml, Cargo.toml, or package.json, even for a small fix.
---

# Coding

Design for the workloads the project really runs, and for one person who maintains all of it.

Read the guide that matches the task:

| What you work on | Guide |
| --- | --- |
| Python code or tests | [Python](references/python.md) |
| Python project setup, `pyproject.toml`, uv, Ruff, or Pyrefly | [Python setup](references/python-setup.md) |
| Rust code, modules, tracing, or checks | [Rust](references/rust.md) |
| Rust workspaces, `Cargo.toml`, `rust-toolchain.toml`, Clippy config, or cargo tools | [Rust setup](references/rust-setup.md) |
| JavaScript, TypeScript, or Svelte code, `package.json`, Bun, Oxlint, or ESLint | [JavaScript](references/javascript.md) |
| `pixi.toml`, or Pixi settings in `pyproject.toml` | [Pixi](references/pixi.md) |

## Design

- Fix a problem where it starts instead of handling it in every caller. Redesign a part when fixes keep piling up on it.
- Share code for decisions that must change together. Leave choices that can change independently with each caller.
- Keep caller-specific branches out of shared code. A shared change should touch one place, and a local change should stay local.
- Replace old behavior and update its callers. Keep both only when a released version or the user needs the old one.
- Handle the cases that real use reaches. Tell the user about rare ones you skipped instead of adding code for them.
- Validate input where it enters the program, and trust it after that.
- Check what the project's tools and dependencies already do before writing a wrapper, option, script, or custom check. Add a library when it replaces more code than it adds, and drop one when a few lines can do its job.
- Use the platform's defaults and standard locations before adding an environment variable or a path setting.
- Pass values explicitly. When code has to guess, show the guess in its output.
- Use types to rule out invalid states before adding runtime checks, such as an enum or tagged union for mutually exclusive states.
- Centralize state transitions when only certain transitions are valid.

## Tools

- Declare a tool in the project manifest when it needs the project environment or a shared version. Otherwise, use the latest release through a global installation, `bunx <tool>@latest`, or `uvx <tool>@latest`.
- When a task needs a tool that is not installed, suggest one from [favorite tools](https://github.com/Stanley5249/agents/blob/main/docs/tools.md).
- Use `--locked` only in CI, and only when the action does not already check the lockfile.

## Files

- Aim for 400 lines or fewer per file, but keep related code together when splitting would make it harder to follow.
- Limit file splits to files already involved in the change.

## Resources and errors

- Give each resource one owner, and run its cleanup on every exit, including cancellation.
- When cancellation must stop multiple processes, manage them as a process group or Windows job object.
- Log errors where they are handled, and explain why an error can be ignored.

## Lints

- Suppress a lint at the narrowest scope and explain why. Disable a rule for the whole project in the linter configuration.

## Tests

- Test the behavior the project depends on. Delete tests that repeat another test or restate the implementation.
- Separate decision logic from I/O, and test each rule where the decision is made.
- Review tests for duplication when they exceed the implementation in length.
- Use a parameterized test for cases that differ only in inputs and expected outputs.
- Wait for explicit events instead of fixed delays, with a timeout for anything that can hang.
