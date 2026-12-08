# Pixi

Read the [Pixi documentation](https://pixi.prefix.dev/) before changing Pixi configuration, including manifests, features, and GitHub Actions.

## Run tools

- Run development tools with `pixi run` in Pixi-managed projects.

## Python manifests

In a workspace that uses `pyproject.toml`:

- Prefer the standard fields shared with uv, such as `dependencies` under `[project]` and `[dependency-groups]`.
- Set the Python version with `requires-python` under `[project]`. Pixi uses that constraint for its Python dependency.
- Keep only packages that require conda in `[tool.pixi.dependencies]`.
- Add the `dev` dependency group to the default environment. Pixi installs the group's packages from PyPI.

```toml
[dependency-groups]
dev = ["pytest>=9.2.0,<10", "ruff>=0.17.6,<0.18", "pyrefly>=1.5.2,<2"]

[tool.pixi.environments]
default = ["dev"]
```
