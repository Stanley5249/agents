# Documentation

## Decide what to keep

- Name the reader, the task and the mistake the text prevents. Drop text that serves no reader.
- Keep defaults in configuration, arguments in help, field definitions in schemas and API contracts beside the API. Link to them when readers need details.
- Prefer a runnable example for common tasks. Explain any assumptions the example cannot show.
- Keep constraints that span modules, reasons a tempting alternative failed and limits on what evidence proves.
- Leave task progress, temporary plans and experiment logs outside permanent guides. Keep a roadmap only when someone maintains it for readers.
- Link only to resources readers can open. A fresh checkout should make sense without local artifacts or private discussions.

## Choose a home

Use the smallest existing section that answers the question. Split a guide when readers need the topics independently. The names below are defaults for new files, not a checklist or a required outline.

| File                   | Reader's question                                                  |
| ---------------------- | ------------------------------------------------------------------ |
| `README.md`            | What does this do, how do I start and where do I look next?        |
| `CONTRIBUTING.md`      | How do I change and test the project?                              |
| `AGENTS.md`            | What project rules would an agent otherwise miss?                  |
| `CHANGELOG.md`         | What changed for users between releases?                           |
| `docs/architecture.md` | Which boundaries and constraints must survive a rewrite?           |
| `docs/decisions.md`    | Why did we choose this approach, and when should we reconsider it? |
| `docs/ui.md`           | How should screens look and behave?                                |
| `docs/usage.md`        | How do I complete tasks beyond the quick start?                    |
| `docs/glossary.md`     | What do unfamiliar terms used across guides mean?                  |
| `docs/migration.md`    | How do users upgrade from a supported older version?               |

- Name other guides after the subject in lowercase kebab-case, such as `docs/replay-format.md`. Avoid vague names such as `design.md` and `notes.md`.
- Use the project name as the README title. Default to "Contributing" and "Agent instructions" for the corresponding guides.
- Show a common task early in the README. Give prerequisites and installation links where readers need them.
- Link to deeper guides by task. Add a nested README only when a directory needs its own navigation.
- Follow the [agent instructions guide](agent-instructions.md) for agent rules and the [release guide](release.md) for changelogs.

## Migrate existing guides

- Read the content before mapping old names to new ones. Keep established names that already convey the subject.
- Remove stale material and merge duplicates before renaming. Preserve the reasons, evidence and limits that still affect decisions.
- Update links, heading anchors, instructions and tooling together. Preserve published links that readers still rely on.
- Check references to old names and follow links from the README. Verify that a new reader can find the answer without knowing the old layout.
- Retire upgrade instructions when the versions they cover leave support.
