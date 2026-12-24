---
name: experiment
description: Use when planning, running, or reporting an experiment, benchmark, or comparison, including performance optimization and model evaluation.
---

# Experiment

## Plan

- Write down the question and which result would change the decision. Skip the experiment if no result would.
- Look for earlier results first and reuse them when the conditions match.
- Start from the defaults of an established project when it already solves the task.
- Run the cheapest check that can expose each likely mistake before a long run.
- Stop when the question is answered or the time budget is spent.

## Compare

- Define the baseline by its commit and settings, and use the same one throughout.
- Change one condition at a time. When several differ, say which.
- Use the same metric, workload, and measuring tool on both sides.
- Judge the result by what the user experiences from start to finish. Use small benchmarks to find the cause.
- Measure startup and the first run separately from later runs.
- Repeat a run when the difference could be noise.
- Confirm that the output is still correct before claiming a speedup.

## Explain

- Check that the parts add up to the total, and look for what is missing.
- Compare each result with earlier ones and explain a surprising difference.
- Find out what a number measures and why it changed, or leave it out.
- Separate measurements, estimates, and guesses.

## Report

- Start with the conclusion, then show before and after with units and conditions.
- Record the commit, command, and settings needed to repeat it.
- Keep a failed attempt when it rules out an approach.
