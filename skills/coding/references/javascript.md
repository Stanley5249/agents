# JavaScript and TypeScript

- Use Bun for runtime, packages and `bun test`. Keep only `bun.lock` for JavaScript.
- Ask before adding or using Node.js.
- Prefer TypeScript for apps.
- Avoid duplicating justfile recipes in `package.json`.

## Without Svelte

- Add `oxlint` and `oxlint-tsgolint` to `devDependencies`.
- Enable `typeAware`, `typeCheck` and `denyWarnings` in `.oxlintrc.json` under `options`.

## Svelte

- Run ESLint with `typescript-eslint`, `eslint-plugin-svelte` and `--max-warnings 0`.
- Type-check with `svelte-check`.
