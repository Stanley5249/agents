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

## Documentation

- Start with minimal documents and expand them as needed. Get approval before writing extensive documentation.
- Tailor the README to its audience and project type.
- List prerequisites with links to their installation guides, such as `[uv](https://docs.astral.sh/uv/getting-started/installation/)`.
- Document environment setup and common development commands for contributors.
- Put supporting documents in `docs/` and avoid duplicating information maintained elsewhere.
- Use relative links for repository files and stable links for external documentation.
- Reference specific versions only when necessary. Prefer six-character commit hashes, such as a1b2c3, without backticks or explicit links.

## Migration

When the user ask for audit or migrate the project configs, check against these conventions and show the proposed changes. Let the user choose which changes to apply.
