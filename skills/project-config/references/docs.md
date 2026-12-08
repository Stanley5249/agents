# README and Markdown

## README

Start with the smallest shape the audience needs, and add sections such as badges, usage, or FAQ only when the project needs them:

- Title: with an optional one-line description.
- Installation: optional, user-facing.
- Requirements: developer-facing, linking each tool to its installation guide.
- Commands: show how to run project CLIs and scripts directly. Point to the justfile for shared development tasks such as `check`.
- Documents: links to hosted docs, plus relative paths to local docs.

## Markdown

- Put documents in `docs/` unless the project has another location.
- Link to a stable target, such as a relative path or the latest page of a library's docs. Pin a commit SHA only to cite that exact version.
- Use a tight list without blank lines unless most items hold paragraphs or code blocks.
- Keep table cells to a few words. Replace a table that needs a sentence in a cell with sections or a `label: text` list.
