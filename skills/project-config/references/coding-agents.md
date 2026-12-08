# Coding agents

- Keep a project's `AGENTS.md` to facts an agent cannot infer from the code and would otherwise need to rediscover each session. Examples include check commands, explanations of misleading code, and decisions made outside the repository.
- Leave architecture and file layout out of `AGENTS.md`.
- Enforce rules that need no exceptions through checks, formatters, or agent configuration.
- Move rarely needed procedures into a project skill.
- In a monorepo, move subproject rules to `<subproject>/AGENTS.md` when they make the root file hard to scan.
- Refer to the global instructions instead of repeating them.

## Migration

- Merge a project's `CLAUDE.md` into `AGENTS.md` and delete `CLAUDE.md`. Claude Code reads `AGENTS.md` when no `CLAUDE.md` exists. For contributors whose Claude Code version cannot read `AGENTS.md` directly, keep a `CLAUDE.md` that only imports `@AGENTS.md`.
