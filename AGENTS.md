# Agent instructions

Follow the [contribution guide](CONTRIBUTING.md) for commits.

## Scope

- Put rules that apply to most tasks in `global/AGENTS.md`.
- Keep [skill dependencies](docs/architecture.md) unchanged unless I explicitly approve a change.
- Describe each skill's trigger as if installed alone.
- Use relative paths for references and scripts.
- Record the upstream commit in `metadata.repository` for adapted skills.
- Preserve upstream instructions unless a local requirement calls for a change.

## Writing

- Write one general rule per bullet, starting with the action.
- Use short, familiar inline examples when clearer than prose.
- Keep exceptions that change what the agent should do.
- Name tools in prose (GitHub CLI) and put commands in backticks (`gh`).

## Scripts

- Prefer Python over shell.
- Skip and document expensive edge cases. Omit their tests.

## Before proposing or editing rules

- Remove duplicates among related rules.
- Ask me to resolve conflicts when neither rule takes precedence.
