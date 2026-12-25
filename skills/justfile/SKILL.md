---
name: justfile
description: Use when creating, editing, or reviewing a justfile or .justfile, including recipe changes during project setup. Skip when only running an existing recipe.
---

# Justfile

Use Just to compose development tasks. Keep application logic in the CLI or a standalone script.

Before writing or changing a recipe, read the [Just repository README](https://github.com/casey/just/blob/master/README.md).

## Name recipes

- Use `set default-list` and give each recipe a description.
- Use conventional names such as `fmt`, `fix`, `lint`, `typecheck`, `test`, `check`, and `build`.
- Use `dev` and `prod` for startup that requires shared setup.
- Name custom recipes with a verb and object, such as `gen-docs`.
- Prefix private helpers with `_` instead of using `[private]`.
- Name shared tool helpers after the tool, such as `_ruff`, `_oxfmt`, or `_just-fmt`.
- Use suffixes for tools, languages, or test suites, such as `_fmt-rust`, `lint-js`, or `test-e2e`.
- Use `-all` for broader variants of a default task, such as `check-all`.

## Define development tasks

- Reserve `fmt` for formatting.
- Run `fmt` before applying linter fixes in `fix`.
- Keep `check` fast.
- Keep `check` and `ci` non-interactive.
- Check formatting with the same tools used by `fmt`.
- Leave source files unchanged in `lint`, `typecheck`, `check`, and `test`.
- Treat lint warnings as errors when supported.
- Use `ci` for the full set of checks, including slower tests.

## Share commands

- Extract a private helper when recipes share a command or need to pin a tool version.
- Use recipe dependencies instead of calling `just` recursively, except for `just --fmt`.
- Prefer native lists and mapped dependencies for fixed inputs.
- Opt in to unstable features when they help.
- Use `[parallel]` for independent recipes that do not write the same files.
- Move control flow and process management into scripts.
- Call tools directly from scripts.

## Run tools

- Run project tools through their package manager, such as `uv run` or `bun run`.
- Reserve `uvx` and `bunx` for undeclared tools.
- Use one package runner per command, such as `uv run ruff` instead of `pixi run uv run ruff`.
- Reuse existing Pixi tasks or package scripts to avoid duplicating commands.
- Call global tools directly. Do not add recipes to install them.
- Keep recipe output quiet while preserving failure details.
- Pass output flags such as `--quiet` and `--output-format=concise` in recipes.
- Use `[confirm("...")]` for irreversible operations unless the tool already asks for confirmation.

## Pass arguments

- Let the CLI parse complex arguments.
- Use `[arg(...)]` with a default for simple named options.
- Use `*args` for simple flags in private helpers or individual test suites. `{{ args }}` can lose argument boundaries.
- Keep aggregate recipes free of parameters.
- Run variadic recipes separately because they can consume subsequent recipe names.
- Double-quote scalar substitutions such as `"{{ parameter }}"` for PowerShell and `sh`.
- Migrate recipes that rely on `positional-arguments`, `quote(args)`, or `-CommandWithArgs` to direct CLI calls.

## Configure the environment

- Use `[env]` to override shell variables.
- Use `[working-directory]` instead of `cd`.
- Use `[windows]` and `[unix]` for platform-specific recipes.
- Select PowerShell explicitly when Windows recipes require it.

## Verify changes

- Check formatting with `just --fmt --check`.
- Review the public commands with `just --list`.

## Examples

### Share formatters between recipes

```just
[parallel]
fmt: _oxfmt _just-fmt

[parallel]
check: (_oxfmt "--check") (_just-fmt "--check")

_oxfmt *args:
    bunx oxfmt@latest {{ args }}

_just-fmt *args:
    just --fmt {{ args }}
```

### Extend the default checks

```just
[parallel]
check-all: check typecheck-py lint-js

ci: check-all test-all
```

### Pass arguments to one test suite

```just
test: test-targets test-docs

test-targets *args:
    cargo nextest run --workspace --all-targets {{ args }}

test-docs:
    cargo test --workspace --doc
```

### Build each document in a list

```just
set unstable
set lists

documents := ["guide.typ", "report.typ"]

build doc:
    typst compile "{{ doc }}"

[parallel]
build-all: *(build *documents)
```

### Start an app that needs shared setup

```just
# Start the web app on the development port.
[env("PORT", "3000")]
[working-directory("web")]
dev:
    bun run src/server.ts
```
