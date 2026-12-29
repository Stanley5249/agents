# Agents

Shared instructions and skills for Antigravity CLI, Claude Code, Codex, and Pi.

## Prerequisites

- [uv](https://docs.astral.sh/uv/)

## Installation

Clone the repository and run this command from its root. On Windows, enable Developer Mode or use an elevated shell to create symlinks.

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

The script links each directory containing `skills/<name>/SKILL.md` into `~/.agents/skills/`. Claude Code gets a link to each shared skill in `~/.claude/skills/`. The script preserves custom instructions, third-party skills, and conflicting files.

## Update a checkout

Run these commands on each machine. The script removes broken links to skills deleted or renamed in this checkout.

```bash
git pull --ff-only
uv run --no-project python scripts/link.py
```

To inspect links without changing them, run `uv run --no-project python scripts/link.py --check`. It exits with code 1 for missing links, stale links, or conflicts. A normal run also exits with code 1 if conflicts remain.

[Antigravity CLI](https://antigravity.google/docs/skills/#cli-skill-locations) reads skills from `~/.agents/skills/` directly. Skills in `~/.gemini/config/skills/` take precedence when names match.

See [skills](docs/skills.md) and [tools](docs/tools.md) for what else I install.

## Contributing

See the [contribution guide](CONTRIBUTING.md) and [skill dependencies](docs/architecture.md).

## License

[MIT](LICENSE)
