# Coding agents

- Keep a project's `AGENTS.md` to facts an agent cannot infer from the code and would otherwise need to rediscover each session. Examples include check commands, explanations of misleading code, and decisions made outside the repository.
- Leave architecture and file layout out of `AGENTS.md`.
- Enforce rules that need no exceptions through checks, formatters, or agent configuration.
- Move rarely needed procedures into a project skill.
- In a monorepo, move subproject rules to `<subproject>/AGENTS.md` when they make the root file hard to scan.
- Refer to the global instructions instead of repeating them.

## Migration

- Merge project instructions from `CLAUDE.md` into `AGENTS.md`.
- Remove `CLAUDE.md` when Claude Code reads `AGENTS.md` directly.
- Otherwise, keep only `@AGENTS.md` in `CLAUDE.md`.
