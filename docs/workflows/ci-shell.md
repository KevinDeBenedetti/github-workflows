---
title: CI — Shell
---

# CI — Shell

Runs **ShellCheck → actionlint → Bats → Docker** for shell script projects.
Each stage is independently toggleable.

## Usage

```yaml
jobs:
  ci:
    uses: KevinDeBenedetti/github-workflows/.github/workflows/ci-shell.yml@16a5d2d6a6677645db358ee81b5507e7e3027435 # v0.63.0 # x-release-please-version
    permissions:
      contents: read
    with:
      run-shellcheck: true
      run-actionlint: true
      run-bats: true
      run-docker: false
```

## Inputs

| Input                      | Type    | Default                        | Description                                                                  |
| -------------------------- | ------- | ------------------------------ | ---------------------------------------------------------------------------- |
| `run-shellcheck`           | boolean | `true`                         | Run ShellCheck on all `.sh` files                                            |
| `shellcheck-severity`      | string  | `warning`                      | Minimum severity: `error` \| `warning` \| `info` \| `style`                  |
| `shellcheck-exclude-paths` | string  | `*/test_helper/*`              | Glob passed to `find -not -path` to exclude from analysis                    |
| `shellcheck-extra-paths`   | string  | `''`                           | Space-separated globs whose files are checked too, whatever their extension  |
| `run-actionlint`           | boolean | `true`                         | Run actionlint on GitHub Actions workflow files                              |
| `actionlint-paths`         | string  | `.github/workflows/`           | Space-separated files, directories and globs; one matching nothing fails     |
| `actionlint-flags`         | string  | `''`                           | Extra flags passed to actionlint, split like a shell command line            |
| `run-bats`                 | boolean | `true`                         | Run Bats unit tests                                                          |
| `bats-tests-dir`           | string  | `tests/`                       | Directory (or file) containing `.bats` test files                            |
| `bats-submodules`          | boolean | `true`                         | Checkout git submodules required by Bats helpers                             |
| `bats-recursive`           | boolean | `false`                        | Also run `.bats` files in sub-directories of `bats-tests-dir`                |
| `run-docker`               | boolean | `false`                        | Run Docker integration tests                                                 |
| `docker-file`              | string  | `tests/docker/Dockerfile.test` | Path to the test Dockerfile                                                  |
| `docker-targets`           | string  | `'[]'`                         | JSON array of `--target` names to build (e.g. `'["test-bats","test-init"]'`) |
| `runner`                   | string  | `'"ubuntu-26.04"'`             | Runner labels as JSON — e.g. `'"ubuntu-26.04"'` or `'"ubicloud-standard-2"'`  |

## Secrets

| Secret  | Required | Description                                                                                       |
| ------- | -------- | ------------------------------------------------------------------------------------------------- |
| `token` | no       | GitHub token or PAT used to checkout private submodules. Falls back to the default `GITHUB_TOKEN`. |

## Jobs

| Job             | Condition                                         |
| --------------- | ------------------------------------------------- |
| `shellcheck`    | `run-shellcheck: true`                            |
| `validate-yaml` | `run-actionlint: true`                            |
| `bats`          | `run-bats: true`                                  |
| `docker-test`   | `run-docker: true` (matrix over `docker-targets`) |

## Notes

- Docker targets run in parallel via a matrix strategy with `fail-fast: false`.
- The `bats-submodules` flag applies to both the `bats` and `docker-test` jobs, and so does the `token` secret: a private submodule is checked out with it in both.
- Every job is cut off after 15 minutes (`docker-test`: 30), so a hung check never holds a runner for GitHub's default 6 hours.
- ShellCheck and actionlint use their own composite actions: [`shellcheck`](https://github.com/KevinDeBenedetti/github-workflows/tree/main/.github/actions/shellcheck), [`actionlint`](https://github.com/KevinDeBenedetti/github-workflows/tree/main/.github/actions/actionlint). actionlint covers YAML syntax, expression type checking, and action input validation — no separate yamllint needed.
- The docs checks are removed, with their inputs (`run-link-check`, `link-check-paths`, `run-docs-link-check`, `run-docs-external-link-check`, `run-vitepress-check`, `docs-directory`): [`ci-docs`](./ci-docs.md) runs them, with the same inputs. A caller that still passes one is refused by GitHub when the run starts (an unexpected input).
