---
name: javascript
description: Use when writing, reviewing, or setting up JavaScript, TypeScript, Bun, or Svelte projects.
---

# JavaScript and TypeScript

- Use Bun as the runtime and package manager.
- Ask before adding or using Node.js.
- Prefer TypeScript for application code.
- Keep `bun.lock` as the only JavaScript lockfile.
- Configure `bun.lock` in `.gitattributes`:

  ```gitattributes
  bun.lock merge=binary linguist-language=JSON linguist-generated=true -diff
  ```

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

## Justfile

- Run development tools with `bun run <tool>`.
- Run tests with `bun test`.
- Avoid duplicating recipes in `package.json`.
