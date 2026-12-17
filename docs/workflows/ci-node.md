---
title: CI — Node.js
---

# CI — Node.js

Runs **lint → typecheck → test → build** for a Node.js application.
Auto-detects **pnpm**, **bun** or **npm** from the lockfile.

## Usage

```yaml
jobs:
  ci:
    uses: KevinDeBenedetti/github-workflows/.github/workflows/ci-node.yml@8d9d5b29d1c8d9d56a01dc6a00fabb1fec8db4c6 # v0.59.0 # x-release-please-version
    permissions:
      contents: read
    with:
      node-version: '24'
      working-directory: '.'
```

## Inputs

| Input                 | Type    | Default             | Description                                                                                                       |
| --------------------- | ------- | ------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `node-version`        | string  | `'24'`              | Node.js version                                                                                                   |
| `working-directory`   | string  | `'.'`               | Path to the app root (e.g. `apps/web`)                                                                            |
| `package-manager`     | string  | `auto`              | `pnpm` \| `bun` \| `npm` \| `auto` — auto-detects from lockfile                                                   |
| `framework`           | string  | `auto`              | `next` \| `nuxt` \| `vite` \| `auto` — picks the build output path to upload and turns on the Next.js build cache |
| `run-lint`            | boolean | `true`              | Run `lint` script                                                                                                 |
| `run-typecheck`       | boolean | `true`              | Run `typecheck` script                                                                                            |
| `run-test`            | boolean | `true`              | Run `test` script                                                                                                 |
| `test-args`           | string  | `--passWithNoTests` | Extra `test` script arguments (bun gets `--pass-with-no-tests`) — set `''` for runners rejecting unknown flags    |
| `run-build`           | boolean | `true`              | Run `build` script                                                                                                |
| `upload-build`        | boolean | `false`             | Upload build output as a workflow artifact                                                                        |
| `build-artifact-name` | string  | `build`             | Name of the uploaded artifact                                                                                     |
| `run-link-check`      | boolean | `false`             | **Deprecated**, use [`ci-docs`](./ci-docs.md). Check markdown files for broken relative links (offline, no HTTP requests)                                        |
| `link-check-paths`    | string  | `docs/`             | **Deprecated**, use [`ci-docs`](./ci-docs.md). Space-separated paths or directories of markdown files to check                                                   |
| `runner`              | string  | `'"ubuntu-26.04"'`  | Runner labels as JSON — e.g. `'"ubuntu-26.04"'` or `'"ubicloud-standard-2"'`       |
| `timeout-minutes`     | number  | `30`                | Minutes before the job is cancelled (GitHub's default is 360) — raise it for a slow build                         |

## Secrets

| Secret         | Required | Description                                                                                       |
| -------------- | -------- | ------------------------------------------------------------------------------------------------- |
| `github-token` | no       | GitHub token passed as `GITHUB_TOKEN` env var to the build step (e.g. for scripts calling the GitHub API) |

## Steps

1. Checkout
2. Setup Node.js + package manager (via [`setup-node`](https://github.com/KevinDeBenedetti/github-workflows/tree/main/.github/actions/setup-node))
3. Lint
4. Typecheck
5. Test (with `test-args`, default `--passWithNoTests`)
6. Build
7. Upload artifact *(only when `upload-build: true`)*
8. Link check *(only when `run-link-check: true`, deprecated: a warning is printed, use [`ci-docs`](./ci-docs.md))*; Markdown without any link passes

## Notes

- Build output path is resolved per framework: `next` → `.next`, `nuxt` → `.output`, otherwise `dist`.
- Setting `framework: auto` (default) detects the framework from config files (`next.config.*`, `nuxt.config.*`).
- A Next.js app, detected or set with `framework: next`, gets its `.next/cache` build cache restored before the build.
- Steps are individually skippable with their `run-*` flags, which is useful for partial pipelines (e.g. build-only).
- The dependency cache and the Next.js build cache are keyed on the runner's OS and architecture and on the lockfile [`setup-node`](../actions/setup-node.md) resolves — the repository root's for a workspace member — so a monorepo app gets a cache that follows its dependency set.
- `timeout-minutes` cuts off a hung install, test or build: without it a job holds the runner (and bills the minutes) for up to 6 hours.
