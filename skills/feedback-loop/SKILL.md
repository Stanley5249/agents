---
name: feedback-loop
description: Use when the user asks for repeated review and revision with delegated agents.
argument-hint: "[target] [agent or model]"
disable-model-invocation: true
---

# Feedback loop

Reviewers report findings. You verify them and make corrections.

- Use native delegation tools when available.
- Ask which reviewer to use if the user has not specified one.
- Run up to three rounds by default. Use the last one to finish instead of opening new topics.
- Use a fresh reviewer each round, or reuse one when it should check its earlier findings.
- Give reviewers the current work, scope, and relevant user decisions.
- To test whether readers understand the work, tell the reviewer who the audience is and leave out your intent.
- Request actionable findings with concrete consequences.
- Verify each finding before making changes. Reject the ones that do not matter in real use.
- Try cutting, renaming, or reordering before adding an explanation or a special case.
- Apply fixes, run checks, and commit locally as appropriate without asking between rounds.
- Stop when no actionable findings remain.
- Report fixes, unresolved issues, and verification gaps.
