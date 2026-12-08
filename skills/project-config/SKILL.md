---
name: project-config
description: Use when setting up or maintaining a project's development tools, repository conventions, or build and release workflows.
---

# Project configuration

Read the references relevant to the task and the `rust`, `python`, or `javascript` skill for each language in the project.

## References

- oxfmt, or formatting JavaScript, JSON, YAML, TOML, or Markdown: `references/oxfmt.md`.
- Pixi: `references/pixi.md`.
- Zed project settings: `references/zed.md`.
- Agent configuration and instruction files: `references/coding-agents.md`.
- README and Markdown documents: `references/docs.md`.
- Changelogs and release notes: `references/release.md`.

## Project conventions

- Add `* text=auto eol=lf` to the root `.gitattributes` early in the project's history.
- Mark each generated lockfile `merge=binary linguist-generated=true -diff` to prevent corruption during three-way merges and keep its diff collapsed.
- Check upstream templates and dependency licenses for compatibility.
- Default to dual `LICENSE-APACHE` and `LICENSE-MIT` for Rust crates, and an MIT `LICENSE` otherwise.
- Keep a secondary language's toolchain confined to the subdirectory that needs it.

## CI

- Run the same checks locally and in CI.
- Run check tools directly or through development recipes, whichever makes CI easier to read.
- Run other project commands and scripts through their usual launcher.
- Run independent checks as parallel jobs.

## Migration

- Audit the repository against these conventions and show the proposed changes. Let the user choose which changes to apply.
- Work on a task branch.
- Commit each accepted change separately, such as a formatter switch, the reformat it causes, and a new `.gitattributes`.
- After changing line-ending rules, run `git add --renormalize .` and commit the result separately.
