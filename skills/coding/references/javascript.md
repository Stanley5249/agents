# JavaScript and TypeScript

- Use Bun for runtime, packages and `bun test`. Keep only `bun.lock` for JavaScript.
- Set `bun = true` under `[run]` in `bunfig.toml` beside `package.json`. Run package binaries with `bun run` from that directory.
- Use `bunx --bun` for undeclared tools because `bunx` ignores the runtime setting.
- Ask before adding or using Node.js.
- Prefer TypeScript for apps.
- Avoid duplicating justfile recipes in `package.json`.

## Without Svelte

- Add `oxlint` and `oxlint-tsgolint` to `devDependencies`.
- Enable `typeAware`, `typeCheck` and `denyWarnings` in `.oxlintrc.json` under `options`.

## Svelte

- Run ESLint with `typescript-eslint`, `eslint-plugin-svelte` and `--max-warnings 0`.
- Limit ESLint caching to fast local checks. Run type-aware lint without the cache in CI because changes to imported types can affect unchanged files.
- Type-check with `svelte-check`. Use `--incremental` locally and exclude its cache directory from Git and linting.
