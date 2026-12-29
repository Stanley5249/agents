# Repository workflow

## Branches and worktrees

- Use `<type>/<topic>` when work needs isolation, such as experiments, PRs or delayed merges.
- Use the environment's worktree feature or `.agents/worktrees/<topic>`.
- Keep machine paths and environment-specific files out of Git.

## Issues and PRs

- Use existing issues. Suggest one for work spanning sessions or open decisions.
- Skip PRs on my projects unless review, required checks or project rules need one.
- Write `Closes #123` in the finishing commit or PR description. Use `Refs #123` for partial work.

## Commits

- Commit one reviewable change with its tests. Separate unrelated refactors and dependency updates.
- Amend your last unpushed commit for immediate corrections unless others depend on it. Otherwise follow up separately.
- Use Conventional Commits with an optional directory or package scope.
- Write an imperative subject of about 50 characters.
- Omit redundant bodies. Wrap at 72 characters.
- Reserve `!` and `BREAKING CHANGE` for projects with release tags or registry packages.
