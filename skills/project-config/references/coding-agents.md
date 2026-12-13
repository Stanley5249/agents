# Coding agents

- Keep `AGENTS.md` to project-specific instructions an agent cannot infer from the code.
- Omit architecture and file layout.
- Enforce rules without exceptions through checks, formatters, or agent configuration.
- Move rarely used procedures into project skills.

## Migration

- Merge project instructions from `CLAUDE.md` into `AGENTS.md`.
- Remove `CLAUDE.md` when Claude Code reads `AGENTS.md` directly.
- Otherwise, keep only `@AGENTS.md` in `CLAUDE.md`.
