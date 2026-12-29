# CI workflows

- Verify uncertain inputs and flags in documentation.
- Prefer dedicated GitHub Actions from tool authors.
- Omit action defaults like caching and lock checks.
- Use `setup-pixi`'s `global-environments` for tools. It checks the lockfile.
- Follow project semantic versioning for action and tool pins.
- Match local checks. Call tools directly for different flags.
- Prefer GitHub annotations like `--output-format=github`.
- Move complex logic into Python scripts. Avoid ad hoc workarounds.
