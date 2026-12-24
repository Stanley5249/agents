---
name: cleanup
description: Use when the user asks to clean up, wrap up, or free disk space, and after your own work leaves files, processes, worktrees, or branches behind.
---

# Cleanup

After your own work, clean up what the session created. Include older leftovers when the user asks for a cleanup.

## Decide

- Delete what can be regenerated without asking, such as temporary files, logs, caches, and build outputs.
- Find out what made an unfamiliar file and whether anything still uses it. Being unsure is a reason to look, not to keep it.
- Ask before deleting model weights, datasets, trained models, uncommitted work, or the user's own files. Leave private files unopened.
- Keep servers and jobs the user asked for, and files that another process has open.

## Git

- Remove a worktree when its changes are committed and its branch is merged or abandoned.
- Use `git cherry <main> <branch>` to find commits that are missing from the main branch. A squash merge also shows up as missing, so compare the changes themselves.
- Move useful unmerged commits to the main branch or list them for the user before deleting a branch.
- Delete old branches instead of keeping backup copies.

## Finish

- Remove links, settings, ignore rules, and documentation that refer to what you deleted.
- Report what you removed, the space it freed, and what you kept with the reason.
