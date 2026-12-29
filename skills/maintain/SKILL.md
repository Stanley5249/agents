---
name: maintain
description: Use when planning, auditing or changing project setup, docs, AGENTS.md, skills, CI, development commands, settings or releases. Use for branches, worktrees, commits, pushes, merges, issues and PRs. Skip routine Git checks.
---

# Maintain a project

For audits, offer changes for me to choose. Make requested changes directly.

Read only the relevant guides:

- [Git workflow, issues and PRs](references/workflow.md)
- [README and project docs](references/documentation.md)
- [AGENTS.md, CLAUDE.md, skills and repeated agent mistakes](references/agent-instructions.md)
- [New projects, licenses, .gitattributes and .gitignore](references/setup.md)
- [Formatter settings and formatting Markdown, JSON, YAML or TOML](references/oxfmt.md)
- [GitHub Actions](references/ci.md)
- [Zed](references/zed.md)
- [Changelogs and release notes](references/release.md)

## Development commands

- Use Just for shared setup and common tasks like `dev` and `prod`. Skip it without shared tasks.
- Keep standard recipes like `fmt`, `check` and `test` even for one tool.
- Prefer existing tools over custom recipes. Replace standalone script and app wrappers with the direct command in the docs.
- Keep defaults and validation in configuration or scripts.
- Ask for confirmation in maintenance scripts before deleting data.

## Writing

- Get approval before writing extensive documentation.
- Match my examples. Prefer revising to adding.
- Preserve my wording and deletions. Change approved text only as requested.
- Skip links for passing mentions or inaccessible resources.
