---
name: agent-browser
description: Use when a browser task needs the agent-browser CLI because the environment's browser is unavailable or insufficient, or when the user requests the CLI.
---

# Agent Browser

- Use `agent-browser <command> --help` to check options for a specific command.
- Give each task a unique `--session` and close only that session when done.
- Keep the browser headless unless I ask for a visible window.
- Use `--restore <name>` for a requested persistent login.
- Preserve the user's tabs and disconnect when done with their running browser.
- Use `snapshot -i` for controls and screenshots for visual checks.
- Use `screenshot --full` when the entire page matters.
