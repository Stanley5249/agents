# oxfmt

Prefer [oxfmt](https://oxc.rs/docs/guide/usage/formatter.html) for JavaScript, TypeScript, Svelte, CSS, HTML, JSON, YAML, TOML, and Markdown. Its Svelte and Tailwind CSS plugins are built in.

- Use oxfmt to format TOML in the CLI and Zed. Keep Tombi only for linting.

## Install and run

- In a project with a JavaScript toolchain, add `oxfmt` to `devDependencies` to lock the version. Run it with `bun run oxfmt`.
- Elsewhere, including Rust, Python, and documentation projects, run `bunx oxfmt`.
- Add `--check` to validate without writing.

## Configuration

Put the configuration in `.oxfmtrc.json` at the repository root. When oxfmt is installed, set `$schema` to `./node_modules/oxfmt/configuration_schema.json` to match the installed version. Otherwise, use `https://cdn.jsdelivr.net/npm/oxfmt/configuration_schema.json`.

Leave `printWidth` unset. Check the schema and set only options that differ from the defaults:

- Set `svelte` to `{}` to enable `.svelte` files. Install the required `svelte` package.
- Set `sortTailwindcss` to `{ "stylesheet": "src/app.css" }` to sort Tailwind CSS v4 classes.
- Set `ignorePatterns` with gitignore-style patterns relative to the configuration directory.
- Set `proseWrap` to `"never"` to keep each Markdown paragraph and list item on one line. `"always"` rewraps paragraphs even after one-word edits. The default, `"preserve"`, keeps manual line breaks.

## Ignores

oxfmt skips `node_modules` and reads `.gitignore` and `.prettierignore`. Put additional exclusions in `ignorePatterns` rather than `.prettierignore`. Ignored files are also excluded from formatting on save. Exclude tracked files only in these cases:

- Exclude files handled by another formatter to prevent both formatters from writing the same file at once.
- Exclude vendored files that must match upstream byte for byte, such as skills installed with `bunx skills add`.

## Migration from Tombi formatting

- Remove the `**/*.toml` pattern from `ignorePatterns` so oxfmt can format TOML.
- Remove `tombi format` from justfile recipes and CI. Keep existing `tombi lint` checks and their settings.
- Follow the [Zed setup](zed.md#formatting-with-oxfmt) for TOML.

## Agent use

- Fix formatting with the formatter on files reported by `--check`. Do not fix formatting by hand.
- Format only the files you changed, such as `bunx oxfmt <file>...`, so unrelated files stay out of the diff.
- Read a file again after formatting and before making further edits.

## Migration from Prettier

- Start from a clean worktree with a passing Prettier check. Run `bunx oxfmt --migrate=prettier` and convert `overrides` by hand.
- Replace Prettier and its plugins, but keep `svelte` where needed.
- Update recipes, CI, agent instructions, and editor settings.
- Keep ESLint presets that disable conflicting formatting rules.
- Format only tracked files with `git ls-files -z | xargs -0 bun run oxfmt --no-error-on-unmatched-pattern`. Without a local dependency, replace `bun run oxfmt` with `bunx oxfmt` in that command.
- Inspect every diff against the clean baseline. `objectWrap` preserves expanded objects, including those expanded during experiments.
- For a suspected oxfmt bug, ignore the file and draft an upstream issue for approval.
- Commit the tooling as `build` and the reformat separately as `style`.
