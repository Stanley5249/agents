---
name: project-config
description: Use when setting up or maintaining a project's development tools, repository conventions, or build and release workflows.
---

# Project configuration

Read only the references and language skills relevant to the task.

## References

- [Git](references/git.md) when changing attributes or ignore rules.
- [CI](references/ci.md) when creating or changing workflows.
- [Licenses](references/licenses.md) when choosing or updating project licenses.
- [oxfmt](references/oxfmt.md) when configuring or running the formatter.
- [Pixi](references/pixi.md) when configuring Pixi environments or dependencies.
- [Zed](references/zed.md) when changing editor settings.
- [Releases](references/release.md) when preparing changelogs or release notes.

Use the `agent-instructions` skill for `AGENTS.md`, `CLAUDE.md`, and skills.

## Development tools

- Declare tools in the project manifest when they need the project environment or a shared version.
- Otherwise, use the latest release through a global installation, `bunx`, or `uvx`.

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

## Audits and migrations

- Compare the project's configuration against these conventions.
- Show the proposed changes and let the user choose which to apply.
