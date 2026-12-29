# Agent instructions

Follow the [contribution guide](CONTRIBUTING.md) for commits.

## Convention

### Scope

- Put rules that apply to most tasks in `global/AGENTS.md`.
- Keep [skill dependencies](docs/architecture.md) unchanged unless I explicitly approve a change.

### Skills

- Describe when to use each skill as if it were the only one installed.
- Use relative paths for references and scripts.
- Record the upstream commit in `metadata.repository` for adapted skills.
- Preserve upstream instructions unless a local requirement calls for a change.

## Writing

- Write one rule per bullet.
- Start with the action.
- State the general rule.
- Use short inline examples when they show a convention more clearly than prose.
- Choose familiar examples that require no extra domain knowledge.
- Keep exceptions that change what the agent should do.
- Name tools in prose (GitHub CLI) and put commands in backticks (`gh`).

### Scripts

- Prefer Python instead of shell scripts.
- Skip and document edge cases that are expensive to support, and omit tests for those cases.

## How to review

Before proposing or applying changes:

- Check related rules for duplicates and remove them.
- Ask the user which rule to follow if two rules conflict and neither takes precedence.
