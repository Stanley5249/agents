# oxfmt

Prefer [oxfmt](https://oxc.rs/docs/guide/usage/formatter.html), including for TOML. Keep Tombi for linting only.

- With a JavaScript toolchain, add `oxfmt` to `devDependencies` and use `bun run oxfmt`. Otherwise use `bunx --bun oxfmt@latest`.
- Follow [Zed setup](zed.md#formatting-with-oxfmt) for editor formatting.

## Root .oxfmtrc.json

- Set `$schema` to `./node_modules/oxfmt/configuration_schema.json` locally or `https://cdn.jsdelivr.net/npm/oxfmt/configuration_schema.json` otherwise.
- Leave `printWidth` unset.
- Set `proseWrap` to `"never"`.
- For Svelte, install `svelte` and set `svelte` to `{}`.
- For Tailwind v4, set `sortTailwindcss` to `{ "stylesheet": "src/app.css" }`.
- Use config-relative gitignore patterns in `ignorePatterns` instead of `.prettierignore`.
- Exclude specific paths for other formatters, verbatim upstream copies, raw measurements and external generators. Avoid blanket extension exclusions.

## Migration

- Run `bunx --bun oxfmt --migrate=prettier` and convert `overrides` manually.
- Remove Prettier and plugins. Keep required `svelte` and ESLint presets disabling formatting conflicts.
- For Tombi, remove `**/*.toml` from exclusions. Replace `tombi format` in recipes and CI. Keep `tombi lint` and settings.
- Format tracked files with `git ls-files -z | xargs -0 bun run oxfmt --no-error-on-unmatched-pattern`. Substitute `bunx --bun oxfmt` without a local dependency.
- Check layout changes. `objectWrap` preserves expanded objects.
