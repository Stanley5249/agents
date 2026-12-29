# Zed

- Track shared tooling in `.zed/settings.json`. Keep personal settings global (`%APPDATA%\Zed\settings.json` on Windows).
- Prefix inherited lists with `"..."` before additions. Check [support per setting](https://zed.dev/docs/reference/all-settings).
- Override `language_servers` per language. These replace top-level settings.
- Include other registered servers with `"..."`. Preserve [default priorities and exclusions](https://zed.dev/docs/configuring-languages#working-with-language-servers) where needed.

## Formatting with oxfmt

Auto formatting can select bundled Prettier first. Disable it and select oxfmt per language. Include JSONC for Zed's settings file.

```json
{
  "prettier": { "allowed": false },
  "languages": {
    "JSONC": { "formatter": { "language_server": { "name": "oxfmt" } } }
  }
}
```

For TOML, use a compatible Oxc extension and remove `!oxfmt` from `languages.TOML.language_servers`. Keep Tombi for diagnostics when used.

## Linters

- Keep Oxc's `oxlint` server for plain JS and TypeScript.
- Use ESLint for Svelte code and templates. Set `"language_servers": ["!oxlint", "..."]` globally within the project and in relevant language blocks.
- Configure rust-analyzer to use Clippy.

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

Use `zed` through Windows Zed's [WSL integration](https://zed.dev/docs/reference/cli#wsl-integration-windows).
