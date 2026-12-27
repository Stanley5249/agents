# Repository workflow

## Branches and worktrees

- Create a `<type>/<topic>` branch when the task needs to stay separate, such as for an experiment, a PR, or work that must wait to merge.
- Use the environment's worktree feature or `.agents/worktrees/<topic>`.
- Keep machine-specific paths and environment-specific files out of version control.

## Issues and PRs

- Use an existing issue to track the task. Suggest a new one when work needs to survive a session or a decision is still open.
- On my own projects, skip the PR unless someone needs to review the change, a required check needs a PR, or the project requires one.
- Put `Closes #123` in the commit that finishes the issue or in the PR description. Use `Refs #123` for partial work.

## Commits

- Keep each commit to one reviewable change, such as a feature with its tests, a refactor, a rename, a fix, or a dependency update.
- Amend your last unpushed commit to fix an immediate mistake if no one else depends on it. Otherwise, make a follow-up commit.
- Use Conventional Commits.
- Keep the subject around 50 characters, in the imperative form.
- Keep optional body lines to at most 72 characters, and skip the body when the subject covers the change.
- Use an optional scope with a directory or package name.
- Use `!` and `BREAKING CHANGE` only once the project has a release tag or a registry package.
