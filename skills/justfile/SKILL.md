---
name: justfile
description: Use when creating, editing, or reviewing a justfile or .justfile, including recipe changes during project setup. Skip when only running an existing recipe.
---

# Justfile

Before writing or changing a recipe, read the [Just repository README](https://github.com/casey/just/blob/master/README.md).

## Decide whether to add a recipe

Run scripts and app commands through their usual launcher, such as Bun, uv, or Pixi. Document the direct command instead of giving it a recipe name. Let a maintenance script parse its own flags and ask before deleting data.

Keep shared development tasks such as `fmt`, `check`, and `test`. A conventional name helps contributors find the same task across projects even when it runs one tool. Add a custom recipe if it combines steps or sets required environment variables. Skip the justfile if the project has no shared development tasks.

Keep defaults and validation in the tool's config, manifest, or script so direct calls behave the same as recipes.

## Name shared tasks

- Use `set default-list` and give each recipe a description.
- Use conventional names such as `fmt`, `fix`, `lint`, `typecheck`, `test`, `check`, and `build`.
- Use `dev` and `prod` for startup that requires shared setup.
- Name custom recipes with a verb and object, such as `gen-docs`.
- Prefix private helpers with `_` instead of using `[private]`.
- Name shared tool helpers after the tool, such as `_ruff`, `_oxfmt`, or `_just-fmt`.
- Use suffixes for tools, languages, or test suites, such as `_fmt-rust`, `lint-js`, or `test-e2e`.
- Use `-all` for broader variants of a default task, such as `check-all`.

## Formatting and checks

- Reserve `fmt` for formatting.
- Run `fmt` before applying linter fixes in `fix`.
- Keep `check` fast and non-interactive.
- Check formatting with the same tools used by `fmt`.
- Leave source files unchanged in `lint`, `typecheck`, `check`, and `test`.
- Treat lint warnings as errors when supported.
- Use `ci` for the full set of checks, including slower tests.

## Compose recipes

- Extract a private helper when recipes share a command or need to pin a tool version.
- Use recipe dependencies instead of invoking `just` from a recipe. The exception is `just --fmt` for the justfile itself. Prefer native lists and mapped dependencies over shell loops for a fixed set of inputs. Opt in to unstable features when they help.
- Use the package manager's plain runner for project tools. Use `uvx` or `bunx` only for tools the project does not declare. Do not stack command runners.
- Call global tools directly. Do not add recipes to install them.
- Use `[parallel]` for independent recipes that do not write the same files. Keep output quiet enough to read and retain failure details.
- Pass output-only flags, such as `--quiet` or `--output-format=concise`, in recipes so direct runs keep the tool's default output.
- Put multi-line shell logic in a script. Have scripts call tools directly rather than invoking `just`.
- Check the file with `just --fmt --check` and use `just --list` to verify its public entry points.

## Arguments and environment

- Let scripts parse complex arguments. `{{ args }}` loses argument boundaries. For a simple recipe option, use a named `[arg(...)]` with a default rather than a positional option.
- Omit `*args` unless a private helper or a simple pass-through needs it. Keep aggregate recipes free of parameters. Run a variadic recipe on its own because it can consume later recipe names. Avoid `positional-arguments`, `quote(args)`, and `-CommandWithArgs`.
- Double-quote scalar substitutions such as `"{{ parameter }}"` for PowerShell and `sh`.
- Use `[env]` for values that should override the shell on every run and `[working-directory]` instead of `cd`. Use a dotenv file or launcher for more involved setup.
- Use `[windows]` and `[unix]` for platform-specific recipes. Select PowerShell explicitly for Windows recipes that need it.
- Use `[confirm("...")]` for irreversible work only when the underlying tool does not already ask. Do not prompt from `check` or `ci`.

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
check: fmt-check lint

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
