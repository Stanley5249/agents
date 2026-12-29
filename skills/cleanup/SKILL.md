---
name: cleanup
description: Use for cleanup, wrap-up or disk space requests and when your work leaves files, processes, worktrees or branches to clean up.
---

# Cleanup

Limit routine cleanup to this session's leftovers. Include older items on request.

- Remove what you can regenerate without asking, like caches and build outputs.
- Check unfamiliar files for origin and current use. Separate user work from generated files in mixed folders.
- Ask before deleting weights, datasets, trained models, uncommitted work or user files. Leave private files unopened.
- Keep requested servers and jobs, and files open elsewhere.

## Git

- Verify the intended target includes all branch changes. After squash or rebase, compare content and check later commits.
- After merge, remove the clean, idle worktree before deleting its local branch. Protect needed ignored files too.
- Keep and report unmerged branches and remaining work unless explicitly discarded.

## Finish

- Remove links, settings, ignore rules and docs that refer to what you deleted.
- Report leftovers needing attention. Measure space freed only for disk cleanup.
