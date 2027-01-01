---
name: justfile
description: Use when planning or working on Just recipes or justfiles. Skip when only running recipes.
---

# Justfile

Keep application logic in CLIs or scripts. Check uncertain syntax in the [Just README](https://github.com/casey/just/blob/master/README.md).

## Names

- Use `set default-list` and describe each recipe.
- Use standard names like `fmt`, `fix`, `lint`, `typecheck`, `test`, `check` and `build`.
- Use `dev` and `prod` for startup with shared setup.
- Name custom tasks with verb and object, like `gen-docs`.
- Prefix private helpers with `_` instead of `[private]`. Name shared tool helpers after the tool, like `_ruff`.
- Suffix by tool, language or suite, like `_fmt-rust`, `lint-js` or `test-e2e`.
- Use `-all` for broader variants like `check-all`.

## Checks

- Reserve `fmt` for formatting. Run it before lint fixes in `fix`.
- Keep `check` fast and `ci` comprehensive, including slow tests. Make both non-interactive.
- Check formatting with `fmt`'s tools.
- Leave sources unchanged in `lint`, `typecheck`, `check` and `test`.
- Fail on lint warnings when supported.

## Composition

- Extract private helpers for shared commands or version pins.
- Use dependencies over recursive `just` except `just --fmt`.
- Prefer native lists and mapped dependencies for fixed inputs.
- Enable useful unstable features.
- Use `[parallel]` for independent recipes with disjoint writes.
- Move control flow and process management to scripts that call tools directly.

## Tools

- Reuse Pixi tasks or package scripts.
- Use one package runner per command, like `uv run ruff`. Reserve `uvx` and `bunx` for undeclared tools.
- Call global tools directly. Skip install recipes.
- Keep command echo enabled. Never use `set quiet`. Reduce tool output with flags like `--quiet` or `--output-format=concise`.
- Use `[confirm("...")]` for irreversible actions unless already confirmed by the tool.

## Arguments

- Let CLIs parse complex arguments. Replace `positional-arguments`, `quote(args)` and `-CommandWithArgs` with direct CLI calls.
- Use `[arg(...)]` with defaults for simple named options.
- Limit `*args` to simple flags in private helpers or individual test suites. `{{ args }}` can lose argument boundaries.
- Keep aggregates parameterless.
- Run variadic recipes separately. They can consume later recipe names.
- Double-quote scalar substitutions like `"{{ parameter }}"` for PowerShell and `sh`.

## Environment

- Override shell variables with `[env]`.
- Use `[working-directory]` over `cd`.
- Select PowerShell explicitly when needed on Windows.

## Verify

Run `just --fmt --check` and review `just --list`.

## Examples

### Share formatters between recipes

```just
[parallel]
fmt: _oxfmt _just-fmt

[parallel]
check: (_oxfmt "--check") (_just-fmt "--check")

_oxfmt *args:
    bunx --bun oxfmt@latest {{ args }}

_just-fmt *args:
    just --fmt {{ args }}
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
