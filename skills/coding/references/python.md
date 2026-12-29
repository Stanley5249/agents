# Python

- Use the latest syntax supported by the project's minimum Python version. Skip `__future__` imports.
- Make a project instead of editing `sys.path`.
- Load packaged data with `importlib.resources`.
- Default to `argparse` for scripts and CLIs.
- Use Pydantic for substantial structured validation or serialization.

## Tests

- Use pytest functions and fixtures instead of `unittest` classes.
- Call code directly. Reserve `subprocess` for CLI entry points, invoked without `uv run`.
- Run child Python with `multiprocessing.get_context("spawn")` and a test-module function. Keep pytest's default import mode for this.

## Setup

- Default to uv. Follow [Pixi conventions](pixi.md) in Pixi projects.
- Start with `uv init --bare`. Add `--package` for packages.
- Commit `.python-version` from `uv python pin <major.minor>`.
- Use `src` for packages and `tests/` for tests.
- Check latest versions or let uv edit constraints. Cap below the next major, or next minor before 1.0, as in `foo>=1.2.3,<2` and `bar>=0.4.1,<0.5`.
- Put testing, formatting and type tools in the `dev` dependency group.
- Format and lint with Ruff. Leave `line-length` unset. Type-check with Pyrefly.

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
