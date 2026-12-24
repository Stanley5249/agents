---
name: maintain
description: Maintain a project's docs, agent rules, CI, Git and editor settings, and releases. Use when starting a project, when writing or trimming a README, docs/, AGENTS.md, or a skill, when changing CI workflows, formatting, or .gitattributes, before adding a just recipe, or when preparing a release.
---

# Maintain a project

## Tools and settings

Before you change one of these, read its guide:

| What you change | Guide |
| --- | --- |
| Formatter settings, or formatting Markdown, JSON, YAML, TOML | [oxfmt](references/oxfmt.md) |
| `.github/workflows/` | [CI](references/ci.md) |
| `.gitattributes` or `.gitignore` | [Git](references/git.md) |
| `.zed/settings.json` | [Zed](references/zed.md) |
| `LICENSE` | [Licenses](references/licenses.md) |
| Changelogs or release notes | [Releases](references/release.md) |
| `AGENTS.md`, `CLAUDE.md`, or skills, or a repeated agent mistake | [Agent instructions](references/agent-instructions.md) |

For a new project, read the Git guide too.

- For an audit, show the proposed changes and let the user choose. When the user asks for the change itself, make it.

## When to add a just recipe

- Keep conventional development tasks such as `fmt`, `check`, and `test`, even when they run a single tool.
- Add custom recipes for tasks that combine steps or require shared setup.
- Document direct commands for standalone scripts and applications.
- Keep defaults and validation in the tool's configuration or script.
- Let maintenance scripts ask for confirmation before deleting data.
- Skip the justfile if the project has no shared development tasks.

Use the `justfile` skill to write or edit recipes.

## Documentation

- Start with the essentials. Get approval before writing extensive documentation.
- Use the project name as the README title. Default to "Contributing" for `CONTRIBUTING.md` and "Agent instructions" for `AGENTS.md`.
- Explain what the project does. Name the software it builds on when that clarifies its role.
- Organize the README around what readers want to do, and show a common task early with a short example.
- List prerequisites by task, with an installation command or link. Mention optional tools where readers need them, and skip basics they already know.
- Document development setup and common commands. Move them to `CONTRIBUTING.md` when they distract from using the project.
- Put supporting documents in `docs/`, such as `docs/design.md` for rules any implementation must keep and `docs/decisions.md` for choices and failed approaches that still matter.
- Write what the code cannot show. Omit details that change often and are easy to look up, such as directory trees. Repeat short, stable facts when that saves readers a lookup.
- Rewrite the affected section when something changes instead of appending a note.
- Refer only to what readers can open. Leave out ignored files, temporary branches, and private projects.
- Keep the user's wording when editing their text, and leave out what they deleted.
