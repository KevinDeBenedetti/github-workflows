---
title: Security
---

# Security

Runs **dependency audit → secret scanning → CodeQL SAST**, and on pull requests an optional **dependency review**. The audit reads every lockfile of the repository, whatever the ecosystem.
Each job is independently toggleable.

## Usage

```yaml
jobs:
  security:
    uses: KevinDeBenedetti/github-workflows/.github/workflows/security.yml@16a5d2d6a6677645db358ee81b5507e7e3027435 # v0.63.0 # x-release-please-version
    permissions:
      security-events: write  # upload the Gitleaks and CodeQL results to code scanning
      actions: read           # code scanning reads the workflow run metadata
      contents: read
    with:
      run-codeql: true
      codeql-languages: '["javascript-typescript"]'
```

## Inputs

| Input                      | Type    | Default                         | Description                                                                 |
| -------------------------- | ------- | ------------------------------- | --------------------------------------------------------------------------- |
| `run-osv-scan`             | boolean | `true`                          | Audit the dependencies of every lockfile of the checkout with [OSV-Scanner](https://github.com/google/osv-scanner) |
| `run-secret-scan`          | boolean | `true`                          | Run [Gitleaks](https://github.com/gitleaks/gitleaks) secret scanning        |
| `secret-scan-fetch-depth`  | number  | `0`                             | Clone depth for the secret scan (`0` = full history)                        |
| `secret-scan-ignore-inline-allow` | boolean | `false`                  | Ignore inline `gitleaks:allow` comments                                     |
| `secret-scan-upload-sarif` | boolean | `true`                          | Upload the Gitleaks SARIF report to code scanning when a leak is found — set `false` where code scanning is unavailable (private repository without GitHub Code Security) |
| `run-dependency-review`    | boolean | `false`                         | On PRs, fail when a vulnerable dependency is added (needs the dependency graph; GHAS on private repos) |
| `dependency-review-fail-on-severity` | string | `moderate`              | Lowest advisory severity that fails the review                              |
| `run-codeql`               | boolean | `true`                          | Run CodeQL SAST analysis                                                    |
| `codeql-languages`         | string  | `'["javascript-typescript"]'` | JSON array of CodeQL languages — JS and TS are one language: `javascript-typescript` |
| `runner`                   | string  | `'"ubuntu-26.04"'`              | Runner labels as JSON — e.g. `'"ubuntu-26.04"'` or `'"ubicloud-standard-2"'`  |

## Jobs

| Job            | Condition                                |
| -------------- | ---------------------------------------- |
| `osv-scan`     | `run-osv-scan: true` (default)           |
| `secret-scan`  | `run-secret-scan: true`                  |
| `codeql`       | `run-codeql: true` (matrix per language) |
| `dependency-review` | `run-dependency-review: true`, pull request events only |

## Notes

- `osv-scan` uses the [`osv-scan`](../actions/osv-scan.md) action: one job audits every lockfile of the checkout (npm, pnpm, bun, PyPI, Go, Cargo, …) against the OSV database, without installing anything. A known vulnerability fails the job; a repository without any lockfile passes with a notice. Ignore an advisory in an `osv-scanner.toml`.
- The per-ecosystem audits are removed, with their inputs (`run-node-audit`, `node-working-directory`, `run-python-audit`, `python-working-directory`): `osv-scan` reads the same lockfiles. It runs by default and, unlike `audit-node` (high and critical only), fails on a known vulnerability of any severity: ignore an advisory in `osv-scanner.toml`, or set `run-osv-scan: false`. A caller that still passes one is refused by GitHub when the run starts (an unexpected input).
- Secret scanning uses `actions/checkout` with `fetch-depth: 0` (full history) by default — see `secret-scan-fetch-depth`.
- Scanned range and Gitleaks configuration: the job is the [`change-base`](../actions/change-base.md) and [`secret-scan`](../actions/secret-scan.md) actions, whose pages hold the rules. In short: a pull request or a push scans the commits it brings (`base..HEAD`, from the fork point with the default branch for a new or force-pushed branch), anything else scans all fetched history; `.gitleaks.toml` and `.gitleaksignore` are read from a trusted commit, never from the commits under scan, so a change cannot allowlist its own leak.
- A finite `secret-scan-fetch-depth` can leave the change base (and the default branch) out of the clone: the scan then covers all fetched history with Gitleaks' default rules and no ignore list, and warns. Every finding `.gitleaksignore` had triaged is reported again.
- Only the PR scan is a real gate: on a push to a feature branch, the trusted commit is the branch's previous tip, which its author controls. Make the secret scan a required check on pull requests.
- Inline `gitleaks:allow` comments still silence their line (existing fixtures keep working); the job warns when a change adds one. Set `secret-scan-ignore-inline-allow: true` to disregard them.
- CodeQL analyses interpreted languages with `build-mode: none`; compiled ones (`go`, `c-cpp`, `swift`, `java-kotlin`) use `autobuild`.
- Gitleaks SARIF results are uploaded to the Security tab on failure, unless `secret-scan-upload-sarif: false`. On a private repository without GitHub Code Security, code scanning is unavailable and the upload fails; the step is `continue-on-error`, so only its error annotations show it. Turn the upload off there: the findings stay in the job log.
- CodeQL runs in a matrix — add multiple languages to scan them in parallel.
- The calling job grants `security-events: write`, `actions: read` and `contents: read`, as in Usage: the secret-scan and CodeQL jobs request them, and a caller that grants less fails at startup. The secret-scan job requests `security-events: write` even with the upload off: job permissions cannot depend on an input.
- This workflow declares no secrets; Gitleaks is installed directly from its GitHub release and runs with no license.
- Use the [`secret-scan`](../actions/secret-scan.md) action directly for a secret scan outside this workflow.
