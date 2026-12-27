# Agent instructions

## Fix a repeated mistake

Use the first option that works:

1. Change the code or the default so the mistake cannot happen.
2. Enforce rules without exceptions through a check, linter, hook, or permission rule.
3. Write a rule.

## Decide what to write

- Add a rule only when agents get something wrong without it. Delete rules that fail this test.
- Keep explicit preferences, workflows, and approval limits even without a past mistake.
- Trust the agent's default behavior. Too many warnings make agents slow and overly careful.
- Link documents by task instead of requiring agents to read them before every edit.
- Keep model-specific workarounds out of shared rules when they can overconstrain other models.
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
- Keep skill descriptions short and avoid trigger overlap. State what the skill does and when to load it in words the user would say, including key file names such as `README.md`.
- Keep what every use needs in `SKILL.md`. Move setup and rare workflows to references, and say which file or task needs each one.
- Keep the workflow in the skill and the project's standards in the project.
- Check what the skill encourages overall. A skill full of recipe examples makes agents add recipes.

## Review

- Read the rules as a new agent with no context, and remove what you would do anyway.
- When agents ignore a rule, check whether it loads, conflicts with another rule, or is buried before making it stricter.
- Compare real tasks with and without a rule change before relying on it to change agent behavior.

## CLAUDE.md

- Merge project instructions from `CLAUDE.md` into `AGENTS.md`.
- Remove `CLAUDE.md` when Claude Code reads `AGENTS.md` directly.
- Otherwise, keep only `@AGENTS.md` in `CLAUDE.md`.
