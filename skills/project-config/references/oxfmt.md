# oxfmt

Prefer [oxfmt](https://oxc.rs/docs/guide/usage/formatter.html) for formatting, including TOML. Keep Tombi only for linting.

## Install and run

- In projects with a JavaScript toolchain, add `oxfmt` to `devDependencies` and run `bun run oxfmt`.
- Elsewhere, run `bunx oxfmt@latest`.

## Configuration

- Use `.oxfmtrc.json` at the repository root.
- Set `$schema` to `./node_modules/oxfmt/configuration_schema.json` when installed locally, or `https://cdn.jsdelivr.net/npm/oxfmt/configuration_schema.json` otherwise.
- Leave `printWidth` unset.
- Set `proseWrap` to `"never"` to keep Markdown paragraphs and list items on one line.
- Set `svelte` to `{}` and install `svelte` for Svelte files. The formatter plugin is built in.
- Set `sortTailwindcss` to `{ "stylesheet": "src/app.css" }` for Tailwind CSS v4. The sorting plugin is built in.
- Put exclusions in `ignorePatterns`, using gitignore-style patterns relative to the configuration directory. Do not add a `.prettierignore`.
- Exclude tracked files only when another formatter handles them or they must match upstream byte for byte. Exclusions also disable formatting on save.

## Migration

- From Prettier, run `bunx oxfmt --migrate=prettier` and convert `overrides` by hand.
- Remove Prettier and its plugins, but keep `svelte` where needed. Keep ESLint presets that disable conflicting formatting rules.
- From Tombi, remove `**/*.toml` from `ignorePatterns` and replace `tombi format` in recipes and CI. Keep `tombi lint` and its settings.
- Follow the [Zed setup](zed.md#formatting-with-oxfmt) for editor formatting.
- Format tracked files with `git ls-files -z | xargs -0 bun run oxfmt --no-error-on-unmatched-pattern`. Without a local dependency, replace `bun run oxfmt` with `bunx oxfmt`.
- Check for accidental layout changes. `objectWrap` preserves objects expanded during experiments.
