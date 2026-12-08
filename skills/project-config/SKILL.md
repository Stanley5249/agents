---
name: project-config
description: Use when setting up or maintaining a project's development tools, repository conventions, or build and release workflows.
---

# Project configuration

Read the reference for each tool you touch and the `rust`, `python`, or `javascript` skill for each language in the project.

## References

- oxfmt, or formatting JS, JSON, YAML, or Markdown: `references/oxfmt.md`.
- Pixi: `references/pixi.md`.
- Zed project settings: `references/zed.md`.
- Agent configuration and instruction files: `references/coding-agents.md`.
- README and Markdown documents: `references/docs.md`.
- Changelogs and release notes: `references/release.md`.

## Repository metadata

- Add `* text=auto eol=lf` to a root `.gitattributes` before history accumulates.
- Mark each generated lockfile `merge=binary linguist-generated=true -diff`, so a 3-way merge cannot corrupt it and its diff stays collapsed.
- Check upstream templates and dependency licenses for compatibility.
- Default to dual `LICENSE-APACHE` and `LICENSE-MIT` for Rust crates, and an MIT `LICENSE` otherwise.
- Use oxfmt to format TOML in the CLI and Zed. Keep Tombi only for linting.
- Scope a secondary language's toolchain to the subdirectory that needs it.

## CI

Run the same checks locally and in CI. Use the tools directly or call conventional dev recipes, whichever makes CI easier to read. Run other project CLIs and scripts through their normal launcher. Run independent checks as parallel jobs.

## Migration

- Audit the repository against these conventions, show each gap with its planned change, and let the user choose which to apply. Work on a task branch.
- Merge a project `CLAUDE.md` into `AGENTS.md` and delete `CLAUDE.md`, because Claude Code reads `AGENTS.md` when no `CLAUDE.md` exists. Keep a `CLAUDE.md` that only imports `@AGENTS.md` when contributors may run Claude Code versions that cannot read `AGENTS.md` directly.
- Commit each accepted change separately, such as a formatter switch, the reformat it causes, and a new `.gitattributes`.
- After changing line-ending rules, run `git add --renormalize .` and commit the result on its own.
