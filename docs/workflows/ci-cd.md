---
title: CI / CD (orchestrator)
---

# CI / CD (orchestrator)

The repository's **own** top-level pipeline. Unlike the other docs here, this is **not** a reusable
`workflow_call` workflow — it is the caller that wires the reusable workflows together on pushes to
the default branch. Use it as a reference example for composing the building blocks in your own repo.

## Triggers

```yaml
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]
  workflow_dispatch:
```

- `concurrency` is keyed on <code v-pre>${{ github.workflow }}-${{ github.event.pull_request.number || github.ref }}</code>; only pull-request runs are cancelled by a newer push, so an in-flight release on `main` always finishes. A pull request groups on its number because, once it is merged, `github.ref` of its runs is the base branch: a run approved or re-run after the merge would otherwise join `main`'s group and cancel the release run.
- Top-level `permissions: {}` (deny-all): each job grants only what it needs, and a reusable workflow never gets more than its caller job grants.

## Jobs

| Job              | Runs when       | Calls                               | Purpose                                                                                 |
| ---------------- | --------------- | ----------------------------------- | --------------------------------------------------------------------------------------- |
| `ci-shell`       | push + PR       | `ci-shell.yml`                      | ShellCheck, actionlint and Bats, with the actions of this commit                        |
| `ci-docs`        | push + PR       | `ci-docs.yml`                       | Relative links, links escaping `docs/`, external links of changed pages, VitePress      |
| `ci-actions`     | push + PR       | `./.github/actions/*`               | The actions no workflow of the pipeline runs: detect-changes, notify-deployment and the pinned Claude Code |
| `ci-zizmor`      | push + PR       | `zizmorcore/zizmor-action`          | GitHub Actions security lint, pedantic persona                                          |
| `ci-prek`        | push + PR       | `ci-prek.yml`                       | This repo's prek hooks                                                                  |
| `ci-kubernetes`  | push + PR       | `ci-kubernetes.yml`                 | A manifest, a rendered chart and a rendered kustomization validated, removed APIs checked |
| `ci-terraform`   | push + PR       | `ci-terraform.yml`                  | validate, fmt, tflint and the configuration scan on a fixture module                    |
| `ci-image`       | push + PR       | `./…/ci-docker.yml` (local)         | A fixture image built for `linux/amd64` with a read-only token, then scanned             |
| `security`       | push + PR       | `security.yml`                      | Gitleaks, the OSV scan, dependency review and CodeQL (`actions`, `python`)              |
| `ci-checksums`   | push + PR       | `scripts/update-tool-checksums.py`  | `install-tool`'s `tools.json` matches the release assets, when a pin changed            |
| `ci-commits`     | push + PR       | `change-base`, `check-commit-msg`   | Conventional Commits on every commit since the change base                              |
| `ci-gate`        | push + PR       | —                                   | The ruleset's single required check: every job above succeeded                          |
| `pr-description` | PR              | `./…/pr-description.yml` (local)    | Pull request description written by Claude Code, outside the gate                       |
| `release`        | push to `main`  | `./…/release.yml` (local)           | release-please PR, tags and `v0.<minor>` alias, once `ci-gate` passed                   |
| `propagate`      | after a release | `./…/propagate-release.yml` (local) | A pull request in each consumer repository that moves its pins to the release           |

## Notes

- The CI jobs also run on the release-please PR and on the `chore(main): release` commit: the reusable workflows reach their actions with `uses: $/…`, so nothing points at a tag that does not exist yet. A PR opened by `GITHUB_TOKEN` waits for "Approve workflows to run".
- `pr-description` is not in `ci-gate`'s needs: a missing `CLAUDE_CODE_OAUTH_TOKEN` secret or a model error never blocks a merge.
- `release` uses a local ref: GitHub validates `with:` inputs against the referenced workflow at parse time, so a remote `@main` ref would reject inputs a branch adds to `release.yml` before they are merged.
- `propagate` runs only when the `PROPAGATE_REPOSITORIES` variable is set, with the GitHub App of `RELEASE_APP_CLIENT_ID` and `RELEASE_APP_PRIVATE_KEY`; `propagate.yml` runs it by hand as a dry run. See [`propagate-release`](./propagate-release.md).
- Dependency updates come from the hosted Renovate GitHub App (`renovate[bot]`), outside this pipeline: no workflow of this repository runs Renovate. `renovate.json`, on top of the shared preset `KevinDeBenedetti/renovate-config`, decides what is updated and when.
- A Renovate pull request that bumps a tool of `install-tool`'s `tools.json` gets its checksums from `tool-checksums.yml`, also outside this pipeline: one job runs `scripts/update-tool-checksums.py` with a read-only token, a second one commits `tools.json` to the branch through the API with the job's token, then starts `ci-cd.yml` on the branch with a `workflow_dispatch` (a commit made with the job's token starts no workflow). `renovate.json` lists `github-actions[bot]` in `gitIgnoredAuthors`, so Renovate keeps managing the branch. It runs on `renovate/` branches of this repository only, never on a fork's pull request.
- Docs are not pushed anywhere: the central docs site polls this repo on a schedule (see [`cd-docs.md`](./cd-docs.md)). `ci-docs` verifies them.
