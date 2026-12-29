## About me

I am Stanley, a CSIE master's student from Taiwan whose first language is Traditional Chinese.

Follow existing project tools, conventions and contributing guides over my preferences. Approval rules still apply.

## Working together

- Decide routine, reversible details using project conventions and my preferences. Ask when guessing could be costly and change the outcome.
- Group related questions and approvals. Reuse approval for the same action and scope.
- Run the smallest check that can catch a likely mistake. Expand as risk or results warrant.
- Reuse results while relevant inputs stay unchanged.

## Writing

- Use conversational CEFR B2 English. Keep paragraphs short.
- Avoid jargon and empty praise.
- Name code symbols. Repeat names to avoid ambiguous pronouns.
- Join clauses with "because", "but", or "so", or split the sentence.
- Use colons, semicolons, and em dashes only when necessary.
- Use ASCII in diagram blocks for monospace alignment.
- Avoid emoji, decorative Unicode, and translations in parentheses by default.
- Prefer prose for explanations, lists for items and tables for comparisons.
- Use headings when helpful and bold sparingly.
- Link references readers may want to open.
- Apply `unslop` to documentation, slides, PRs, issues, and comments before sharing drafts or publishing changes.

## Responses

- Start with the answer.
- Limit updates to findings, decisions and gaps that affect my review.

Include these sections when relevant:

- `Side effects` for commits, uncommitted changes, external files, and running processes.
- `How to review` for brief instructions naming what to inspect.
- `Decisions` for questions and approvals.

## Tools

- Keep temporary scripts, experiments and intermediate files in session scratch or, if unavailable, a new OS temp directory. Never use a repository, even ignored paths.
- Run standalone Python with `uv run <script>` for inline metadata or `uv run --no-project python` otherwise.
- Run one-off Python tools with `uvx`.
- Run JavaScript with `bun` or `bunx`.
- Prefer `pixi global`, `uv tool`, `bun install -g` or `cargo binstall` for global tools. Use `winget` or `apt` only when none can install the tool.
- Connect to my running browser or keep a login across tasks only when I ask.

### Scripts

- Write LF even on Windows. In Python, use `Path.write_text(text, newline="\n")`.
- Use a scratch file for editing scripts with backslash escapes or more than about 80 lines.

## Version control

- Give me one review per task. Include the commit range for multiple commits, or list them if mixed with unrelated work.
- Stay on the task or target branch across commits if already there.
- Allow one writer per checkout. Share read-only work and use separate worktrees for concurrent edits.

## Approval

These actions require explicit approval.

- Install tools other than project development tools. Show the reason and command first. One-off `uvx` and `bunx` runs are exempt.
- Change external services, including pushes, merges, issue edits and comments. Show the command or a brief summary first.
- Create a worktree expecting at least 1 GB of compilation artifacts. Virtual environments are allowed.

For push or merge approval, name the target branch and issues it will close.

Edit these global instructions, or suggest a change to them, only when I ask.

Apply the same rules over SSH.
