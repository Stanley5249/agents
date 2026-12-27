# Python setup

Use uv by default. Follow the [Pixi conventions](pixi.md) for Pixi projects.

## Project setup

- Start new projects with `uv init --bare`. Add `--package` for packaged projects.
- Pin the development Python version with `uv python pin <major.minor>` and commit `.python-version`.
- Use a `src` layout for packages and put tests in `tests/`.
- Look up the latest version before editing a version constraint, or let `uv` edit it. The versions below are examples.

```toml
[project]
# Allow updates below the next major version, or below the next minor one before 1.0.
dependencies = ["foo>=1.2.3,<2", "bar>=0.4.1,<0.5"]

[dependency-groups]
# Use the dev group for tests, formatters, and type checkers.
dev = ["pytest", "ruff", "pyrefly"]
```

## Lint and type checking

- Use the `ruff` formatter and linter, starting with all rules, Google-style docstrings, and LF output. Leave `line-length` unset.
- Use the `pyrefly` type checker, starting with the strict preset.

```toml
[tool.ruff.lint]
select = ["ALL"]
ignore = [
  "COM812", # conflicts with the formatter
]

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.ruff.format]
line-ending = "lf"

[tool.pyrefly]
preset = "strict"
```
