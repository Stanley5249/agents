# README and Markdown

## README

Include only the sections the audience needs. Add badges, usage instructions, or frequently asked questions when useful.

- Give the README a title and an optional one-line description.
- Include installation instructions when users need them.
- List developer requirements and link each tool to its installation guide.
- Show how to run project commands and scripts directly. Refer to the justfile for shared development tasks such as `check`.
- Link to hosted documentation and use relative paths for local documentation.

## Markdown

- Put documents in `docs/` unless the project has another location.
- Use stable links, such as relative paths or links to the latest library documentation. Link to a commit SHA only when citing that exact version.
- Omit blank lines between list items unless most items contain paragraphs or code blocks.
- Keep table cells to a few words. Replace a table that needs a sentence in a cell with sections or a `label: text` list.
