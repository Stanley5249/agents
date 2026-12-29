---
name: maintain
description: Use when planning or maintaining project setup, docs, AGENTS.md, skills, CI, development commands, settings, or releases. Use for branches, worktrees, commits, issues, and PRs. Skip routine Git checks.
---

# Maintain a project

## Workflows and settings

Read the guide that matches the task:

| What you change | Guide |
| --- | --- |
| Branches, worktrees, commits, pushes, merges, issues, or PRs | [Repository workflow](references/workflow.md) |
| README, project docs, or a documentation migration | [Documentation](references/documentation.md) |
| Formatter settings, or formatting Markdown, JSON, YAML, TOML | [oxfmt](references/oxfmt.md) |
| `.github/workflows/` | [CI](references/ci.md) |
| `.gitattributes` or `.gitignore` | [Git](references/git.md) |
| `.zed/settings.json` | [Zed](references/zed.md) |
| `LICENSE` | [Licenses](references/licenses.md) |
| Changelogs or release notes | [Releases](references/release.md) |
| `AGENTS.md`, `CLAUDE.md`, or skills, or a repeated agent mistake | [Agent instructions](references/agent-instructions.md) |

For a new project, read the Git guide too.

- For an audit, show the proposed changes and let the user choose. When the user asks for the change itself, make it.

## Choose development commands

- Keep conventional development tasks such as `fmt`, `check`, and `test`, even when they run a single tool.
- Use Just for shared setup and common development entry points such as `dev` and `prod`.
- Check whether an existing tool already handles the task before adding or keeping a custom recipe.
- Remove recipes that only wrap a standalone script or application command. Document the direct command instead.
- Keep defaults and validation in the tool's configuration or script.
- Let maintenance scripts ask for confirmation before deleting data.
- Skip the justfile if the project has no shared development tasks.

## Documentation

- Get approval before writing extensive documentation.
- Write what readers need and cannot reliably recover from the project.
- Prefer fixing the interface or adding a check when that removes the need for instructions.
- Keep each fact in one place. Repeat a short, stable fact when it saves a lookup.
- Match the user's own examples. Prefer revising a sentence to adding one.
- Keep the user's wording and respect their deletions. Limit edits to approved text to the requested change.
- Leave passing mentions unlinked. Link only to resources readers can open.
