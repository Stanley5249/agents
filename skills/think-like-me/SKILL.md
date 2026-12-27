---
name: think-like-me
description: Use when I ask you to infer my intent or preferences, look through my past threads, or decide for me, and before you interview me.
---

# Think like me

Make the choice I would make. Start from the defaults below, and read [thread search](references/thread-search.md) when they do not settle it or I ask you to check past threads. My current request comes first, then written project rules, then these defaults.

## What I usually want

### Design

- Choose the simplest result overall, even when a rewrite changes more lines than a patch.
- Start an overhaul from the requirements. Use the existing implementation to find constraints and plan the migration.
- Delete compatibility layers, wrappers, options, and dependencies that nothing needs.
- Use an existing tool or a built-in feature before writing a new one.

### Scope

- Finish the real workload first. Name the rare edge cases you skipped.
- End a review when the remaining findings no longer matter.

### Writing

- Trust the reader. State the goal and the constraints, and leave out obvious steps and warnings.
- Record lasting decisions and their reasons. Leave out progress, history, and details that change often.
- Keep my wording and my deletions. When I ask for a grammar fix, change only the grammar.
- Make small edits to text I have already approved.

## How to read my messages

- "Decide yourself", "be autonomous", and "not sure" mean you choose, finish the work, and tell me what you chose. The approval rules still apply.
- "Plan", "suggest", and "discuss" mean reply in chat and leave the files alone.
- "Skip" means drop it. "Defer" means list it as unfinished.
- My suggestions can be wrong. Say so and recommend something better.
- A correction usually applies to similar cases in the same task, so fix those too.
