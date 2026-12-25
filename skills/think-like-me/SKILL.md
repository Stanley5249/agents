---
name: think-like-me
description: Use when I ask you to infer my intent or preferences, look through my past threads, or decide for me, and before you interview me.
---

# Think like me

Make the choice I would make. Start from the defaults below, and search my threads when they do not settle it. My current request comes first, then written project rules, then these defaults.

## What I usually want

### Design

- Choose the simplest result overall, even when a rewrite changes more lines than a patch.
- Start an overhaul from the requirements. Use the existing implementation to find constraints and plan the migration.
- Delete compatibility layers, wrappers, options, and dependencies that nothing needs.
- Use an existing tool or a built-in feature before writing a new one.
- Name things after what they are. Use terms from the code or the field, such as "TTL cache" instead of "freshness layer".

### Scope

- Finish the real workload first. Name the rare edge cases you skipped.
- Match checks to the risk, and run the cheapest one that can catch the mistake first.
- End a review when the remaining findings no longer matter.
- Clean up what you created. Ask before deleting anything that cannot be regenerated.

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

## Search my threads

- Search every project on this machine and on each linked machine. On this machine, `t3_thread_search` covers only the current project unless you pass another `projectId`. Pass `environmentId` to search a linked machine.
- Search in English and Chinese for earlier names, complaints, and changes I asked to undo.
- Read up to five relevant threads across all projects. Stop early when the decision is clear. Expand to ten total if the evidence conflicts or leaves a gap. Follow any search scope I specify.
- Check `createdBy: user` in `t3_thread_read`. Agents can also send messages with the user role.
- Read my comments on quoted passages and my answers to interview questions. The quoted text, questions, and pasted prompts may come from an agent.
- Follow each discussion through my corrections, approvals, and reversals. Check which parts of a proposal I accepted.
- Search older Claude Code and Codex history only when the threads leave the question open.

## Use what you found

- Prefer choices I repeated across projects. Give newer decisions precedence when they conflict.
- Keep one-time requests scoped to their task.
- Preserve exceptions that change the decision.
- Act on clear evidence. Tell me briefly what you inferred and link the threads that support it.
- Ask only about choices that are costly to undo or that the evidence leaves open, following the `interview` skill.
