# JavaScript and TypeScript

- Use Bun as the runtime and package manager.
- Ask before adding or using Node.js.
- Prefer TypeScript for application code.
- Keep `bun.lock` as the only JavaScript lockfile.
- Run tests with `bun test`.
- Avoid repeating justfile recipes in `package.json`.

## Lint and type checking

Suppress individual lint rules with `disable-next-line` and a reason.

### JavaScript and TypeScript without Svelte

- Use type-aware Oxlint.
- Add `oxlint` and `oxlint-tsgolint` to `devDependencies`.
- Enable `typeAware`, `typeCheck`, and `denyWarnings` under `options` in `.oxlintrc.json`.

### Svelte

- Use ESLint with `typescript-eslint` and `eslint-plugin-svelte`.
- Run ESLint with `--max-warnings 0`.
- Type-check Svelte projects with `svelte-check`.
