---
name: maintain
description: Maintain a project's docs, agent rules, CI, Git and editor settings, and releases. Use when starting a project, writing or trimming a README, docs/, AGENTS.md, or a skill, changing CI workflows, formatting, or .gitattributes, choosing or reviewing development commands and Just recipes, or preparing a release.
---

# Maintain a project

## Tools and settings

Before you change one of these, read its guide:

| What you change | Guide |
| --- | --- |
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

Use the `justfile` skill to write or review recipes.

## Documentation

- Get approval before writing extensive documentation.
- Write what readers need and cannot reliably recover from the project.
- Prefer fixing the interface or adding a check when that removes the need for instructions.
- Keep each fact in one place. Repeat a short, stable fact when it saves a lookup.
- Rewrite the affected section when behavior changes. Remove obsolete guidance.
- Keep the user's wording when editing their text, and leave out what they deleted.
