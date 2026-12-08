# Zed

## Project settings

- Global settings are at `%APPDATA%\Zed\settings.json`.
- To preserve inherited list values, put `"..."` before project entries. For example, use `"file_scan_exclusions": ["...", "**/node_modules"]`. Check the [Zed settings documentation](https://zed.dev/docs/reference/all-settings) for each setting's marker support and behavior.
- Set `language_servers` in each language block that needs an override. Per-language settings replace top-level settings.
- In `language_servers`, `"..."` includes other registered servers. Preserve explicit server priorities and `!server` exclusions from the defaults where needed. See [Zed's language server documentation](https://zed.dev/docs/configuring-languages#working-with-language-servers).
- Track `.zed/settings.json` for shared project tooling. Keep personal editor preferences in global settings.

## Formatting with oxfmt

- With `"formatter": "auto"`, Zed uses bundled Prettier when allowed. Otherwise, Zed uses the first language server that can format the file.
- Disable bundled Prettier and select `oxfmt` in each language block you add. Zed then uses `.oxfmtrc.json`.
- Always include `languages.JSONC` because Zed treats `.zed/settings.json` as JSONC by default. Add blocks for other languages as needed:

  ```json
  {
    "prettier": { "allowed": false },
    "languages": {
      "JavaScript": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "TypeScript": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "TSX": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "Svelte": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "JSON": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "JSONC": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "HTML": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "CSS": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "YAML": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "TOML": { "formatter": { "language_server": { "name": "oxfmt" } } },
      "Markdown": { "formatter": { "language_server": { "name": "oxfmt" } } }
    }
  }
  ```

- For TOML, use an Oxc extension version that supports TOML formatting.
- Remove `!oxfmt` from `languages.TOML.language_servers` if present.
- Keep the Tombi language server if the project uses its diagnostics.

## Linters

- In plain JavaScript or TypeScript projects, keep the Oxc extension's `oxlint` server active.
- In Svelte projects, use ESLint for code and template linting. Disable oxlint with `"language_servers": ["!oxlint", "..."]` at the top level and in each relevant language block.
- In Rust projects, configure rust-analyzer to check with Clippy so the editor uses the same lints as the `lint` recipe:

  ```json
  {
    "lsp": {
      "rust-analyzer": {
        "initialization_options": { "check": { "command": "clippy" } }
      }
    }
  }
  ```

## WSL

- In WSL, `zed` is available through Windows Zed's [WSL integration](https://zed.dev/docs/reference/cli#wsl-integration-windows).
