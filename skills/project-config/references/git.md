# Git configuration

- Add `* text=auto eol=lf` to the root `.gitattributes`.
- Mark generated lockfiles with `merge=binary linguist-generated=true -diff`.
- Remove redundant entries covered by nested `.gitignore` files, such as `.pytest_cache` and `.ruff_cache`.
- Group related `.gitignore` entries with minimal comments.
