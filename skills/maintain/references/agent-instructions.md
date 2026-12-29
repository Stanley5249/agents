# Agent instructions

## Decide whether to write

- Fix code or defaults first. Automate rules without exceptions before adding prose.
- Keep explicit preferences, workflows and approval limits even without incidents. Drop other rules agents already follow unaided.
- Generalize beyond the incident. Omit one-time requests and model workarounds that constrain other models.
- State the goal, constraints and desired action. Leave methods open.

## Placement

- Write each rule once at the narrowest useful scope.
- Reserve `AGENTS.md` for non-obvious rules most tasks need. Link project workflows and design by task.
- Merge `CLAUDE.md` into `AGENTS.md`. Delete `CLAUDE.md` if Claude Code reads `AGENTS.md` directly. Otherwise leave only `@AGENTS.md`.
- Keep project standards local. Put shared topic workflows in skills.

## Skills

- Extend an existing skill when possible.
- Describe triggers briefly in the user's words with key filenames like `README.md`.
- Keep common guidance in `SKILL.md`. Link setup and rare workflows by task or file.

## Review

- Read as a new agent. Check what examples encourage, such as adding unnecessary recipes.
- Check loading, conflicts and visibility before strengthening an ignored rule.
- Compare real tasks with and without the change before relying on it.
