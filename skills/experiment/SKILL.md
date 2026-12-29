---
name: experiment
description: Use when planning, running, or reporting experiments, benchmarks, performance measurements, or model evaluations.
---

# Experiment

- State the question and what would change the decision. Skip runs that cannot change it.
- Start with established project defaults when suitable.
- Test likely mistakes cheaply before long runs.
- Stop at an answer or the time limit.

## Compare

- Fix the baseline commit and settings.
- Vary one condition or identify all differences.
- Measure end-to-end user experience. Isolate causes with small benchmarks.
- Separate startup, first and later runs.
- Repeat runs when noise could explain a difference.
- Verify correctness before claiming speedups.

## Report

- Lead with the conclusion and before/after values, units and conditions.
- Reconcile parts with totals and explain surprises against earlier results.
- Find out what each number measures and why it changed, or omit it.
- Distinguish measurements, estimates and guesses.
- Record the commit, command and settings for reproduction.
- Keep failures that rule out an approach.
