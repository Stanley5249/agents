---
name: feedback-loop
description: Use when the user asks for repeated review and revision with delegated agents.
argument-hint: "[target] [agent or model]"
disable-model-invocation: true
---

# Feedback loop

Reviewers read and report. You verify findings and make corrections.

- Prefer native subagent or delegation tools. Ask which reviewer to use if the user has not specified one.
- Default to at most three rounds with a fresh reviewer each round.
- Give reviewers the current work, review scope, and relevant user decisions.
- Focus on actionable issues with realistic consequences. Review to converge, not to expand scope.
- Verify findings before applying corrections.
- Revise, verify, and commit locally as appropriate without asking between rounds. Follow existing approval rules for remote actions.
- Stop early when no actionable findings remain. Report applied corrections, unresolved issues, and verification gaps.
