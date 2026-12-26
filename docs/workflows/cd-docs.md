---
title: Deploy — Docs to Central Repo
---

# Deploy — Docs to Central Repo

Verifies a repo's `docs/` before the centralized docs site
(`KevinDeBenedetti/kevindebenedetti.github.io`) picks them up.

The central site is **pull-based**: its `docs-poll.yml` workflow compares the `docs/` tree SHA of
every public repo with the state the live site was built from (every 12 hours, or on demand) and
rebuilds when something changed. Its `sync-docs.ts` then re-clones the latest `docs/` from every
public repo. Source repos therefore need no token, App or secret: this workflow only makes sure
the docs are valid before they are published.

## Usage

```yaml
jobs:
  docs:
    uses: KevinDeBenedetti/github-workflows/.github/workflows/cd-docs.yml@16a5d2d6a6677645db358ee81b5507e7e3027435 # v0.63.0 # x-release-please-version
    permissions:
      contents: read
```

## Inputs

| Input                  | Type    | Default                                       | Description                                                                                                                           |
| ---------------------- | ------- | --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `docs-directory`       | string  | `docs`                                        | Docs folder in the calling repo, verified by the `verify` job; a folder that does not exist fails it                                  |
| `check-external-links` | boolean | `true`                                        | Also check the `http(s)` links of the Markdown files the push changed (lychee)                                                        |
| `runner`               | string  | `'"ubuntu-26.04"'`                            | Runner labels as JSON: GitHub's or Ubicloud's, e.g. `'"ubicloud-standard-2"'`                                                         |

## How it works

1. A `verify` job checks out the calling repo and runs
   [`check-docs-links`](../actions/check-docs-links.md) and
   [`check-vitepress-md`](../actions/check-vitepress-md.md) against `docs-directory`
   (default `docs`), so a broken doc fails the caller's CI instead of the central build.
2. With `check-external-links` (default), it also runs
   [`check-docs-external-links`](../actions/check-docs-external-links.md) on the Markdown
   files the push changed: a link that is already dead when written fails right after the
   push. Links that rot later are reported by the central site's weekly crawl.
3. The central site's scheduled poll notices the new `docs/` tree SHA and rebuilds.

## Migrating from the dispatch

The push-based sync is removed: the inputs `client-id`, `target-repo` and `target-directory`, the
secret `APP_PRIVATE_KEY` and the output `docs-synced`. A caller that still passes one of the inputs
or the secret is refused by GitHub when the run starts (an unexpected input, or an undefined
secret), and a job that reads `docs-synced` gets an empty value. Drop them from the caller, then
delete the `DOCS_APP_CLIENT_ID` variable and `DOCS_APP_PRIVATE_KEY` secret:

```diff
   docs:
     uses: KevinDeBenedetti/github-workflows/.github/workflows/cd-docs.yml@16a5d2d6a6677645db358ee81b5507e7e3027435 # v0.63.0 # x-release-please-version
-    with:
-      client-id: ${{ vars.DOCS_APP_CLIENT_ID }}
-    secrets:
-      APP_PRIVATE_KEY: ${{ secrets.DOCS_APP_PRIVATE_KEY }}
```
