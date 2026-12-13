---
name: project-config
description: Use when setting up or maintaining a project's development tools, repository conventions, or build and release workflows.
---

# Project configuration

Read the references relevant to the task and the `rust`, `python`, or `javascript` skill for each language in the project.

## References

- [Git](references/git.md) when changing attributes or ignore rules.
- [CI](references/ci.md) when creating or changing workflows.
- [Licenses](references/licenses.md) when choosing or updating project licenses.
- [oxfmt](references/oxfmt.md) when configuring or running the formatter.
- [Pixi](references/pixi.md) when configuring Pixi environments or dependencies.
- [Zed](references/zed.md) when changing editor settings.
- [Coding agents](references/coding-agents.md) when configuring agents or instruction files.
- [Releases](references/release.md) when preparing changelogs or release notes.

## Development tools

- Declare tools in the project manifest when they need the project environment or a shared version.
- Otherwise, use the latest release through a global installation, `bunx`, or `uvx`.

## Documentation

- Start with minimal documents and expand them as needed. Get approval before writing extensive documentation.
- Tailor the README to its audience and project type.
- List prerequisites in the README or contributor guide.
- Include installation commands or links to installation guides, such as `[uv](https://docs.astral.sh/uv/getting-started/installation/)`.
- Document environment setup and common development commands for contributors.
- Put supporting documents in `docs/` and avoid duplicating information maintained elsewhere.

## Migration

When the user ask for audit or migrate the project configs, check against these conventions and show the proposed changes. Let the user choose which changes to apply.
