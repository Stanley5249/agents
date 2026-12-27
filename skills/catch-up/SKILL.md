---
name: catch-up
description: Use when I ask for a recap, say "catch me up", or ask how my agents are doing.
metadata:
  repository: https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills/catch-up
---

# Catch up

Help me decide whether to let the work run, change direction, or stop. A recap alone authorizes no action.

## Find the task

- Start with the current task. In a new thread, look for recent work in this project with `t3_thread_list`. Follow any scope I give you.
- For an overview of all my agents, check active work and unsettled results across projects and reachable machines with `t3_environment_links` and `t3_thread_list`. Mention any gaps.
- Group related threads by goal. Read the relevant top-level threads with `t3_thread_read` and use their `link` verbatim.
- Check the parent's updates and pending tasks for subagent progress. Reading a child's final result marks it delivered.

## Recap the work

- Recover my goal and any later corrections. Use the last result we discussed as the baseline. A short "go ahead" doesn't reset it.
- Lead with how close we are to the goal. Explain the change and why it matters in plain language.
- Show the evidence that changed the answer. For experiments, compare the best verified result with the baseline and target. Point out any difference in test conditions that prevents a fair comparison.
- Flag repeated attempts that taught us nothing or work that drifted from the goal. Say what a running test can still tell us.
- Name what remains, including deferred work. Leave out anything I explicitly skipped.
- Recommend the next step when there's a choice. Ask for input only if the work needs it.
- Keep the first pass short enough to read in 15 seconds. Skip the activity log.
