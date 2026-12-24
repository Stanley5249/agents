# Agents

Shared instructions and skills for Antigravity CLI, Claude Code, Codex, and Pi.

## Prerequisites

- [uv](https://docs.astral.sh/uv/)
- [Bun](https://bun.sh/)

## Installation

1. Clone the repository.

2. Link `AGENTS.md`.

On Windows, enable Developer Mode or run the command from an elevated shell to create symlinks.

```bash
uv run --no-project python scripts/link.py
```

The script creates these files:

| File                    | Content                          |
| ----------------------- | -------------------------------- |
| `~/.agents/AGENTS.md`   | Link to `global/AGENTS.md`.      |
| `~/.codex/AGENTS.md`    | Link to `~/.agents/AGENTS.md`.   |
| `~/.gemini/AGENTS.md`   | Link to `~/.agents/AGENTS.md`.   |
| `~/.pi/agent/AGENTS.md` | Link to `~/.agents/AGENTS.md`.   |
| `~/.claude/CLAUDE.md`   | The line `@~/.agents/AGENTS.md`. |

The script skips a file that already exists. To give one agent its own instructions, replace its link with a file.

3. Add skills.

Run [Vercel Skills](https://github.com/vercel-labs/skills) and choose which skills to install.

```bash
bunx skills add ./skills --global --agent claude-code codex pi
```

[Antigravity CLI](https://antigravity.google/docs/skills/#cli-skill-locations) reads skills from `~/.agents/skills/` directly. Skills in `~/.gemini/config/skills/` take precedence when names match.

See [skills](docs/skills.md) and [tools](docs/tools.md) for what else I install.

### Disabling skill invocation

In each skill directory:

- For Claude Code and Pi, set `disable-model-invocation: true` in `./SKILL.md`.
- For Codex, set `policy.allow_implicit_invocation: false` in `./agents/openai.yaml`.

## Contributing

See the [contribution guide](CONTRIBUTING.md).

## License

[MIT](LICENSE)
