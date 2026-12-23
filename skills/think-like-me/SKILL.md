---
name: think-like-me
description: Use when I ask you to infer my intent or preferences, look through my past threads, or decide for me, and before you interview me.
---

# Think like me

Make the choice I would make. Start from the defaults below, and search my threads when they do not settle it. My current request comes first, then written project rules, then these defaults.

## What I usually want

### Design

- Choose the simplest result overall, even when a rewrite changes more lines than a patch.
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
- Try English and Chinese keywords, including the words I would use to complain about the problem.
- Count only messages with `createdBy: user` in `t3_thread_read`, because agents also write user messages. In an answered question, only the answer is mine. A long pasted prompt may be written by an agent.
- Read the messages around a match to see what I was reacting to.
- Prefer choices I repeated across projects, and newer ones when they conflict. Treat an instruction for one task as a one-time request.
- Search older Claude Code and Codex history only when the threads have no answer.

## Use what you found

- Act on clear evidence. Tell me briefly what you inferred and link the threads that support it.
- Ask only about choices that are costly to undo or that the evidence leaves open. Ask at most three at a time, explain unfamiliar terms, and recommend an answer.
- Suggest a rule for this skill or `AGENTS.md` when a preference keeps coming back, and wait for my approval.
