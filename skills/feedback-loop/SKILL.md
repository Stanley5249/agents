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
- Run up to three rounds by default, with a fresh reviewer each round.
- Give reviewers the current work, scope, and relevant user decisions.
- Request actionable findings with concrete consequences.
- Verify each finding before making changes.
- Apply fixes, run checks, and commit locally as appropriate without asking between rounds.
- Stop when no actionable findings remain.
- Report fixes, unresolved issues, and verification gaps.
