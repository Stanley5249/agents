---
name: python
description: Python project conventions for coding, pyproject, uv, ruff, and pyrefly. Use when writing, reviewing, or setting up Python code or a uv project.
---

# Python

## Project setup

Use uv by default. Follow the [Pixi conventions](../project-config/references/pixi.md) for Pixi projects.

### uv

- Start new projects with `uv init --bare`.
- Add `--package` for packaged projects.
- Pin the development Python version with `uv python pin <major.minor>` and commit `.python-version`.

## Dependencies

- Look up the latest version before editing a version constraint, or let `uv` edit it. The versions below are examples.

```toml
[project]
# Allow updates below the next major version, or below the next minor one before 1.0.
dependencies = ["foo>=1.2.3,<2", "bar>=0.4.1,<0.5"]

[dependency-groups]
# Use the dev group for tests, formatters, and type checkers.
dev = ["pytest", "ruff", "pyrefly"]
```

## Tools

- Use the `ruff` formatter and linter, starting with all rules, Google-style docstrings, and LF output.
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

## Quality

- Use the latest syntax supported by the project's minimum Python version.
- Avoid `from __future__` imports.
- Don't edit `sys.path`; make the code a project.
- Use a `src` layout for packages and put tests in `tests/`.
- Default to `argparse` for CLIs and scripts instead of reading `sys.argv`.

## Lockfile

Configure `uv.lock` in `.gitattributes`:

```gitattributes
uv.lock merge=binary linguist-language=TOML linguist-generated=true -diff
```

## Justfile

- Run project tools with `uv run` without `--locked`.
- Use `uvx <tool>@latest` for one-off tools.
