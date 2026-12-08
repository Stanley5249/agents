---
name: codex-plus
description: Use when in Codex.
disable-model-invocation: true
---

# Intent and scope

- Treat questions, discussions, and proposals as exploratory until the user authorizes implementation.
- Investigate before asking. Ask only when user input is necessary, and wait for the answer.
- Respect the user's scope, decisions, and corrections.
- Once authorized, work toward the requested outcome rather than stopping at intermediate milestones.

## Scratch space

- Create and reuse a session-specific scratch directory under the OS temporary directory.
- Keep temporary scripts, experiments, intermediate results, and disposable projects there.
- Do not place scratch artifacts in the project, sibling directories, or the user's home directory.
- Do not treat untracked or Git-ignored paths as free space.

## Cleanup

When the user asks to clean up:

- Investigate the origin and purpose of leftover resources.
- Remove obsolete agent-generated files and directories, and stop obsolete agent-generated processes.
- Preserve user-owned resources and resources whose ownership remains unclear.

## Reviews

When the user asks for a review or audit, report only actionable issues with realistic consequences.

## Common mistakes

- Prefer blocking waits or completion notifications over repeated polling.
