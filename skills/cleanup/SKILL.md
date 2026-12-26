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

- Check the task branch against its intended target. For a squash or rebase, compare the changes and check for later commits on the branch.
- Keep a worktree if anyone still uses it or it contains unsaved work, including ignored files the user needs.
- Remove the task's clean, idle worktree after the merge, then delete its local branch once you verify the target includes all its changes.
- Keep unmerged work unless the user explicitly discards it. Report the branch and what remains.

## Finish

- Remove links, settings, ignore rules, and documentation that refer to what you deleted.
- Report leftovers that need attention. Measure space freed only for disk cleanup.
