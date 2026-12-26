---
title: CI — Commit messages
---

# CI — Commit messages

Checks that every new commit of a push or pull request follows
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), with the
type set release-please reads. The rules are those of the
[`check-commit-msg`](../actions/check-commit-msg.md) action, whose script also
backs the prek / pre-commit `commit-msg` hook: a commit made with the hook
installed passes here too.

## Usage

```yaml
jobs:
  commits:
    uses: KevinDeBenedetti/github-workflows/.github/workflows/ci-commits.yml@16a5d2d6a6677645db358ee81b5507e7e3027435 # v0.63.0 # x-release-please-version
    permissions:
      contents: read
    with:
      runner: '"ubuntu-26.04"'
```

## Inputs

| Input    | Type   | Default            | Description                                                 |
| -------- | ------ | ------------------ | ----------------------------------------------------------- |
| `runner` | string | `'"ubuntu-26.04"'` | Runner labels as JSON — `'"ubuntu-26.04"'` or a label array |

## Permissions

| Scope      | Level  | Why                                  |
| ---------- | ------ | ------------------------------------ |
| `contents` | `read` | Check out the history of the change  |

## Steps

1. Checkout with the full history (`fetch-depth: 0`): the check walks the commits
   between the change base and `HEAD`
2. [`change-base`](../actions/change-base.md) finds where the change starts: the
   pull request's base commit, the commit before the push, or on a new or
   force-pushed branch its fork point with the default branch
3. Without a change base (a manual or scheduled run, a force push to the
   default branch), a notice says that no message was checked, and the job
   passes
4. [`check-commit-msg`](../actions/check-commit-msg.md) checks every non-merge
   commit of `<base>..HEAD`

## Notes

- **Merge commits are skipped**, so a pull request merged with a merge commit
  titled `Merge pull request #…` does not fail the push to the default branch.
  A squash merge's commit is checked, so its title must be a Conventional
  Commit too.
- **No change base, no check**: a manual or scheduled run has none, nor does a
  force push to the default branch (its rewritten commits are not checked).
  The job passes with a notice. Call it on `push` and `pull_request` for the
  commits of every branch and pull request.
- **Not on `pull_request_target`**: that event checks out the base branch, so
  the range `<base>..HEAD` is empty and nothing is checked.
- **Rejected types**: `refactor` is refused (use `chore`), as is any type outside
  the release-please set. See the action's page for the full rules.
