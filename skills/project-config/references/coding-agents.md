# Coding agents

- Keep a project's `AGENTS.md` to what an agent cannot infer from the code and would otherwise rediscover every session, such as the check commands, misleading code, and decisions made outside the repository. Leave out architecture and file layout.
- Move rules that need no exceptions into a check, a formatter, or harness configuration, and move rarely needed procedures into a project skill.
- In a monorepo, move subproject rules to `<subproject>/AGENTS.md` once they crowd the root file.
- Refer to the global instructions instead of repeating them.
