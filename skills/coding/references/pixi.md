# Pixi

- Check uncertain settings in the [Pixi docs](https://pixi.prefix.dev/).
- Call global tools directly instead of through `pixi exec`.
- Add features or environments beyond default only for conflicts or different package needs.

## pyproject.toml

- Prefer uv-compatible `[project]` dependencies and `[dependency-groups]`.
- Set Python via `[project]`'s `requires-python`.
- Reserve `[tool.pixi.dependencies]` for conda-only needs.
- Include the PyPI `dev` group in the default environment.

```toml
[tool.pixi.environments]
default = ["dev"]
```
