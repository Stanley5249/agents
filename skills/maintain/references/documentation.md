# Documentation

- Keep what readers need and cannot recover reliably. Prefer fixing an interface or adding a check when that removes the need.
- Keep facts in one place unless repeating a short, stable fact saves a lookup.
- Keep defaults in configuration, arguments in help, fields in schemas and contracts beside APIs. Link for details.
- Show common tasks with runnable examples. Explain hidden assumptions.
- Preserve cross-module constraints, rejected alternatives' reasons and limits on evidence.
- Omit progress, temporary plans and experiment logs. Keep only maintained roadmaps.
- Make guides usable from a fresh checkout without private discussions.

## Placement

Use the smallest suitable section. Split topics readers need separately. Keep clear existing names. Default to these names when creating new guides.

| File                   | Purpose                             |
| ---------------------- | ----------------------------------- |
| `README.md`            | Purpose, quick start and navigation |
| `CONTRIBUTING.md`      | Development and testing             |
| `AGENTS.md`            | Rules agents would miss             |
| `CHANGELOG.md`         | User-visible changes by release     |
| `docs/architecture.md` | Boundaries a rewrite must preserve  |
| `docs/decisions.md`    | Reasons and when to reconsider      |
| `docs/ui.md`           | Screen appearance and behavior      |
| `docs/usage.md`        | Tasks beyond setup                  |
| `docs/glossary.md`     | Unfamiliar shared terms             |
| `docs/migration.md`    | Supported upgrades                  |

- Name other guides by subject in lowercase kebab-case, like `docs/replay-format.md`.
- Title the README after the project. Use "Contributing" and "Agent instructions" for those guides.
- Show a common task early in the README. Put prerequisites and installation links where needed.
- Link by task. Add nested READMEs only for local navigation.

## Migration

- Read, prune and deduplicate before renaming. Keep relevant reasons, evidence and limits.
- Update links, anchors, instructions and tooling together. Preserve published links still in use.
- Search for old names and test discovery from the README.
- Retire upgrade steps for unsupported versions.
