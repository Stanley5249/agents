# Project setup

## Git configuration

- Add `* text=auto eol=lf` to the root `.gitattributes`.
- Mark each generated lockfile in `.gitattributes`:

  ```gitattributes
  uv.lock merge=binary linguist-language=TOML linguist-generated=true -diff
  Cargo.lock merge=binary linguist-language=TOML linguist-generated=true -diff
  bun.lock merge=binary linguist-language=JSON linguist-generated=true -diff
  pixi.lock merge=binary linguist-language=YAML linguist-generated=true -diff
  ```

- Remove redundant entries covered by nested `.gitignore` files, such as `.pytest_cache` and `.ruff_cache`.
- Group related `.gitignore` entries with minimal comments.

## Licenses

- Check upstream and dependency licenses for compatibility.
- Prefer MIT `LICENSE`.
- For Rust projects, prefer dual `LICENSE-APACHE` and `LICENSE-MIT`.
