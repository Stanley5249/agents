---
name: handoff
description: Use when writing a prompt, plan, issue, or handoff for another agent or a later session.
---

# Handoff

Write for a capable agent that has not seen this conversation. Keep the draft short enough to review in a minute.

- State the goal, how to judge the result, and when to stop.
- State the user's constraints and permissions, such as whether the agent may push. Keep each restriction specific to the case it covers.
- Question instructions that would undermine the goal before passing them on.
- Include only context that affects the next step, such as past decisions and their reasons, failed attempts, or work still running.
- Link to relevant threads, files, and commits instead of copying them.
- Identify the branch and local work when switching machines.
- Name the next writer if several agents could continue.
- Distinguish requirements from suggestions. Leave methods, tools, and checks open unless the user chose them.
- Check the goal and baseline against the request. Make sure the names and links make sense without this conversation.
- Show the draft in a code block. Send it only if the user has authorized delivery.
