---
name: python
description: Python project conventions for coding, pyproject, uv, ruff, and pyrefly. Use when writing, reviewing, or setting up Python code or a uv project.
---

# Python

## Projects

- Look up the latest version before editing a version constraint, or let `uv` edit it. The versions below are examples.

```toml
[project]
# Allow updates below the next major version, or below the next minor one before 1.0.
dependencies = ["foo>=1.2.3,<2", "bar>=0.4.1,<0.5"]

# Prefer `uv_build`.
[build-system]
requires = ["uv_build>=0.9.0,<0.10"]
build-backend = "uv_build"

[dependency-groups]
# Use the dev group for tests, formatters, and type checkers.
dev = ["pytest", "ruff", "pyrefly"]
```

## Tools

- Run tools with `uv run` in uv-managed projects.
- Use the `ruff` formatter and linter, starting with all rules, Google-style docstrings, and LF output.
- Use the `pyrefly` type checker, starting with the strict preset.

```toml
[tool.uv]
package = false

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

## Quality

- Use the latest syntax that the version in `.python-version` or `requires-python` supports.
- Avoid `from __future__` imports.
- Don't edit `sys.path`; make the code a project.
- Use a `src` layout with a `tests` directory.
- Default to `argparse` for CLIs and scripts instead of reading `sys.argv`.

## Others

- In `.gitattributes`, configure `uv.lock`:

```gitattributes
uv.lock merge=binary linguist-language=TOML linguist-generated=true -diff
```

- An example justfile. Don't pass `--locked`. Use `uv run` in projects and `uvx <tool>@latest` elsewhere, and configure tools in the manifest rather than with flags, except output-only flags:

```just
fmt:
    uv run ruff format

check: _check-format lint typecheck test

_check-format:
    uv run ruff --quiet format --check

lint:
    uv run ruff --quiet check --output-format=concise

typecheck:
    uv run pyrefly check --progress-bar=no --output-format=min-text

test:
    uv run pytest --quiet
```

- In a pixi-managed environment, prefer the manifest fields that pixi shares with uv, such as dependencies and dependency groups. Some uv conventions apply to pixi as well; for example, run dev tools with `pixi run`.
- In a pyproject-based Pixi workspace, add the dev group to the default environment. Pixi installs the group from PyPI and adds Python from `requires-python`, so keep only conda-only packages in `[tool.pixi.dependencies]`:

```toml
[dependency-groups]
dev = ["pytest>=9.2.0,<10", "ruff>=0.17.6,<0.18", "pyrefly>=1.5.2,<2"]

[tool.pixi.environments]
default = ["dev"]
```
