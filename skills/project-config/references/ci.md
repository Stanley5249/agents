# CI workflows

- Read the relevant tool and CI documentation before changing a workflow.
- Check for official actions before writing a custom integration.
- Follow the project's semantic versioning rules when pinning CI tools and actions.
- Keep CI checks in sync with local recipes or scripts, including justfiles and Makefiles.
- Use quiet output locally where useful and GitHub annotations in GitHub Actions where supported.
- Choose parallel or sequential execution to balance runtime and runner cost.
- Keep workflows small. Put complex logic in Python scripts and avoid ad hoc workarounds.
