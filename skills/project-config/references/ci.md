# CI workflows

- Read the relevant tool and CI documentation before changing a workflow.
- Prefer dedicated GitHub Actions, especially those maintained by the tool's authors.
- Leave out settings that an action already applies by default, such as caching or lockfile checks.
- In Pixi projects, install tools through the `global-environments` input of `setup-pixi` instead of `pixi exec`. The action already checks the lockfile.
- Follow the project's semantic versioning rules when pinning CI tools and actions.
- Run the same checks as local development.
- Call tools directly when CI needs different flags.
- Use GitHub annotations when supported, such as `--output-format=github`.
- Otherwise, keep the tool's default output.
- Choose parallel or sequential execution to balance runtime and runner cost.
- Keep workflows small. Put complex logic in Python scripts and avoid ad hoc workarounds.
