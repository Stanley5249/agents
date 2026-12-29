---
name: recall
description: Use when I ask you to recall past work, infer my intent or preferences, or decide for me.
---

# Recall

- Start here and in named threads. Search only for requested history or missing context.
- Trace requests through attempts and my reactions. Weight recent feedback slightly more. Keep one-offs local.
- Apply corrections to similar cases within the task.
- Recheck earlier reasons. Say when you would choose differently.
- Link supporting conversations. Separate my words from inference and flag material gaps.
- When asked to decide, choose and say what you chose. Keep approval limits in place.
- Keep recall, planning, suggestion and discussion requests in chat unless I ask for action.

## Search

- Read known threads with `t3_thread_read`. If the request is missing, read from `afterPosition: -1`.
- Check `createdBy: user` and distinguish my answers from questions, quotes and pasted prompts.
- Search earlier names, complaints and reversals in English and Chinese with `t3_thread_search`.
- Override its current-project default. Unless scoped, cover all local and linked projects using `t3_environment_links` and `t3_project_list` for `environmentId` and `projectId`.
- Check imports and older Claude Code or Codex history for gaps or conflicts. Stop once answered.
