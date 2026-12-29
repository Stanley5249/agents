---
name: recall
description: Use when I ask you to recall past work, infer my intent or preferences, or decide for me.
---

# Recall

Recover what I wanted and why. Use that context to judge the task in front of you.

- Start with this conversation and any threads I named. Search only for missing context or the history I asked for.
- Follow the original request through what we tried and how I reacted.
- Give recent feedback a little more weight when comparing repeated choices across projects. Keep one-time requests scoped to their task.
- Apply my corrections to similar cases in the same task.
- Check whether the reasons behind an earlier decision still hold. Say when you would choose differently.
- Link the conversations that informed your answer. Distinguish what I said from what you inferred and flag gaps that matter.
- When I ask you to decide, make the choice and tell me what you chose. Keep approval limits in place.
- Answer in chat if I only asked for recall, a plan, suggestions, or discussion.

## Find past decisions

- Read known threads directly with `t3_thread_read`. Check `createdBy: user` and separate my comments and answers from quoted text, questions, and pasted prompts.
- Use `t3_thread_search` for earlier names, complaints, and reversals in English and Chinese. It defaults to the current project.
- When searching, cover all projects on this machine and linked machines unless I specify a scope. Use `t3_project_list` and `t3_environment_links` to get each `projectId` and `environmentId`.
- Check imported threads and older Claude Code or Codex history when recent evidence conflicts or leaves gaps. Stop when you can answer.
