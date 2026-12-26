---
name: handoff
description: Use when writing a prompt, plan, issue, or handoff that another agent or a later session will carry out.
---

# Handoff

Write for a capable agent that has not seen this conversation.

## Include

- Start with the goal and the result that counts as done.
- Set a stopping point, such as a target, a time budget, or a number of attempts.
- State the constraints and permissions, such as which repositories it may change and whether it may push.
- Give the context that is slow to find: past decisions with their reasons, approaches that failed, and what is still running.
- Link to threads, files, and commits instead of copying their contents.
- When switching machines, identify the branch and any local work the next agent needs before resuming.
- Name the next writer if several agents could continue the same task.
- Mark ideas as hints, so the agent can tell them from requirements.

## Leave out

- Let the agent choose the steps, tools, and checks unless the user already chose them.
- Drop finished work that does not affect what comes next.
- Limit each prohibition to the case it is for. "Do not use subagents" also stops useful exploration when you only meant testing.

## Check

- Compare the draft with the original request, so the goal and baseline stay the same across sessions.
- Question a user instruction that would hurt the result before you pass it on.
- Reread the draft as the receiving agent. Every name and link should make sense without this conversation.
- Cut the draft until the user can review it in a minute.
- Show the draft in a code block and send it after the user agrees, unless they already told you to send it.
