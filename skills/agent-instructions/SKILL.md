---
name: agent-instructions
description: Use when writing, reviewing, or shortening AGENTS.md, CLAUDE.md, skills, or other agent rules, and when turning mistakes from a session into lasting fixes.
---

# Agent instructions

## Fix a repeated mistake

Use the first option that works:

1. Change the code or the default so the mistake cannot happen.
2. Add a check that fails early and says what to do.
3. Write a rule.

## Decide what to write

- Add a rule only when agents get something wrong without it. Delete rules that fail this test.
- Trust the agent's default behavior. Too many warnings make agents slow and overly careful.
- Write the general lesson behind an incident. Leave out one-time requests and the incident itself.
- Give the goal and the constraints instead of a fixed procedure.
- Say what to do instead of what to avoid.

## Decide where it goes

- Keep `AGENTS.md` to what agents need in most tasks and cannot learn from the code.
- Put project workflows and design in the project's documents, and link to them.
- Put knowledge that several projects need for one topic in a skill.
- Write each rule in one place, at the narrowest scope that covers it.

## Write a skill

- Look for an existing skill to extend first.
- Say briefly what the skill does, then when to load it, using words the user would say. Name a few common files, such as `README.md`, because agents miss general terms such as "repository conventions".
- Keep what every use needs in `SKILL.md`. Move the rest to references, and say which file or task needs each one.
- Keep the workflow in the skill and the project's standards in the project.
- Check what the skill encourages overall. A skill full of recipe examples makes agents add recipes.

## Review

- Read the rules as a new agent with no context, and remove what you would do anyway.
- When agents ignore a rule, check whether it loads, conflicts with another rule, or is buried before making it stricter.

## CLAUDE.md

- Merge project instructions from `CLAUDE.md` into `AGENTS.md`.
- Remove `CLAUDE.md` when Claude Code reads `AGENTS.md` directly.
- Otherwise, keep only `@AGENTS.md` in `CLAUDE.md`.
