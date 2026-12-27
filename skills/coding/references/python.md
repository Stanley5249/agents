# Python

## Code

- Use the latest syntax supported by the project's minimum Python version, without `from __future__` imports.
- Don't edit `sys.path`; make the code a project.
- Load data files that ship with a package through `importlib.resources`.
- Default to `argparse` for CLIs and scripts instead of reading `sys.argv`.
- Use Pydantic when a project validates or serializes a lot of structured data.

## Tests

- Write pytest functions and fixtures instead of `unittest` classes.
- Import and call the code under test. Use `subprocess` only to test a command-line entry point, and start it directly instead of through `uv run`.
- To run Python code in a child process, use `multiprocessing.get_context("spawn")` with a function from the test module instead of a source string. This needs pytest's default import mode.

For project setup, `pyproject.toml`, uv, Ruff, and Pyrefly, read [Python setup](python-setup.md).
