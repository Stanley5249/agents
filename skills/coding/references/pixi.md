# Pixi

Read the [Pixi documentation](https://pixi.prefix.dev/) before changing Pixi configuration, including manifests, features, and GitHub Actions.

## Run tools

- Call global tools directly instead of through `pixi exec`.

## Environments

- Start with the default environment. Add a feature or another environment only when packages conflict or a task needs a different set.

## Python manifests

In a workspace that uses `pyproject.toml`:

- Prefer the standard fields shared with uv, such as `dependencies` under `[project]` and `[dependency-groups]`.
- Set the Python version with `requires-python` under `[project]`. Pixi uses that constraint for its Python dependency.
- Keep only packages that require conda in `[tool.pixi.dependencies]`.
- Add the `dev` dependency group to the default environment. Pixi installs the group's packages from PyPI.

```toml
[tool.pixi.environments]
default = ["dev"]
```
