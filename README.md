# github-workflows

[![CI](https://img.shields.io/github/actions/workflow/status/KevinDeBenedetti/github-workflows/ci-cd.yml?style=for-the-badge&label=CI)](https://github.com/KevinDeBenedetti/github-workflows/actions/workflows/ci-cd.yml) [![Release](https://img.shields.io/github/v/release/KevinDeBenedetti/github-workflows?style=for-the-badge)](https://github.com/KevinDeBenedetti/github-workflows/releases) [![OpenSSF Scorecard](https://img.shields.io/ossf-scorecard/github.com/KevinDeBenedetti/github-workflows?style=for-the-badge&label=Scorecard)](https://scorecard.dev/viewer/?uri=github.com/KevinDeBenedetti/github-workflows) [![License](https://img.shields.io/github/license/KevinDeBenedetti/github-workflows?style=for-the-badge)](LICENSE)

> Reusable GitHub Actions workflows and composite actions for Node.js, Python, shell, Kubernetes, Terraform, and Prometheus projects.

## Features

- CI pipelines for Node.js (lint → typecheck → test → build), Python (lint → format → test), and shell (ShellCheck → actionlint → Bats)
- CI pipelines for **Kubernetes** (kubeconform on manifests, Helm charts and kustomizations), **Terraform** (validate, fmt, tflint, configuration scan), **docs** (links, VitePress-safe Markdown) and **Prometheus** (PromQL check + alert unit tests)
- Docker image builds: a read-only build check for pull requests, and the GHCR push with provenance, both with an optional vulnerability scan; docs verified before the central docs site polls them
- Composite actions for Node.js/Python setup with caching, ShellCheck, Bats, actionlint, kubeconform, monorepo change detection, and a checksum-pinned Claude Code setup
- Pull request descriptions written by Claude Code from the commits and the diff, on your Claude subscription
- Scheduled GHCR cleanup that keeps releases and recent images, safe for multi-arch images and attestations
- Scheduled workflow-run cleanup that keeps recent runs and the last runs of each workflow, clears deleted workflows from the Actions sidebar, and can delete old artifacts on their own, the runs kept included, to save Actions storage
- Automated releases via release-please; the callers' pins follow through Renovate's weekly pull request
- Security scanning: dependency audit of every lockfile (OSV-Scanner), CodeQL, and secret detection
- Pre-commit hooks via [prek](https://prek.j178.dev) for local validation

## Prerequisites

- A GitHub repository
- Appropriate secrets configured in your repo or organization (see each workflow's docs)

## Usage

Reference any workflow from your caller workflow file.

### Pinning strategy

| Stability need | Recommended pin | Example |
|---|---|---|
| Follow a release line | Minor alias (pre-1.0) | `ci-node.yml@v0.<minor>` (e.g. `@v0.25`) |
| Production / reproducible | Release tag | `ci-node.yml@vX.Y.Z` (see [releases](https://github.com/KevinDeBenedetti/github-workflows/releases)) |
| Maximum reproducibility | Commit SHA | `ci-node.yml@abc1234` |

> The snippets of the README and the docs are pinned to the latest release, and each release moves them. Never reference `@main`: a push to `main` would run in your repository at once (see [SECURITY.md](SECURITY.md)).
>
> With the shared preset [`KevinDeBenedetti/renovate-config`](https://github.com/KevinDeBenedetti/renovate-config), Renovate gives the `KevinDeBenedetti/github-workflows` pins a weekly pull request of their own (branch `renovate/github-workflows`), never automerged; a release needed sooner is ticked on the caller's Dependency Dashboard.
>
> The workflows reach the composite actions they use (`setup-node`, `shellcheck`, …) with `uses: $/…`, which GitHub resolves to the workflow's own commit: pinning a workflow to a tag or SHA pins the actions it runs too, and `@main` runs `@main`'s actions.
>
> Before 1.0, breaking changes are released as minor bumps: this repo moves only the `v0.<minor>` alias, not `v0` (`release.yml`'s `pre-major-alias: minor`).

```yaml
jobs:
  ci:
    uses: KevinDeBenedetti/github-workflows/.github/workflows/ci-node.yml@v0.62.0 # x-release-please-version
```

Pass a workflow only the secrets it declares and grant the calling job only the permissions its docs list (never `secrets: inherit`) — see [SECURITY.md](SECURITY.md).

→ Full usage guide: [docs](https://kevindebenedetti.github.io/github-workflows/getting-started)

## Available workflows

| Workflow | Description | Doc |
|---|---|---|
| `ci-node.yml` | Node.js CI (lint → typecheck → test → build) | [→](docs/workflows/ci-node.md) |
| `ci-python.yml` | Python CI (lint → format → test) | [→](docs/workflows/ci-python.md) |
| `ci-shell.yml` | Shell CI (ShellCheck → actionlint → Bats) | [→](docs/workflows/ci-shell.md) |
| `ci-docs.yml` | Docs CI (relative and external links, VitePress-safe Markdown) | [→](docs/workflows/ci-docs.md) |
| `ci-kubernetes.yml` | Kubernetes CI (kubeconform on manifests, charts, kustomizations) | [→](docs/workflows/ci-kubernetes.md) |
| `ci-terraform.yml` | Terraform CI (validate, fmt, tflint, config scan) | [→](docs/workflows/ci-terraform.md) |
| `ci-prometheus.yml` | Prometheus CI (PromQL check + alert unit tests) | [→](docs/workflows/ci-prometheus.md) |
| `ci-prek.yml` | prek / pre-commit hooks run server-side (`prek run --all-files`) | [→](docs/workflows/ci-prek.md) |
| `ci-commits.yml` | Conventional Commits on every new commit of a push or pull request | [→](docs/workflows/ci-commits.md) |
| `ci-docker.yml` | Build a Docker image without pushing it, with a read-only token | [→](docs/workflows/ci-docker.md) |
| `cd-docker.yml` | Build & push a Docker image to GHCR, for one or several platforms | [→](docs/workflows/cd-docker.md) |
| `cd-docs.yml` | Verify the docs before the central docs site polls them | [→](docs/workflows/cd-docs.md) |
| `cleanup-deployments.yml` | Scheduled cleanup of old deployment records, keeping the recent ones of each environment | [→](docs/workflows/cleanup-deployments.md) |
| `release.yml` | Automated releases via release-please | [→](docs/workflows/release.md) |
| `renovate.yml` | Renovate run with a GitHub App's token, on a repository that extends the shared preset `KevinDeBenedetti/renovate-config` | [→](docs/workflows/renovate.md) |
| `security.yml` | Secret scan + CodeQL SAST + dependency audit | [→](docs/workflows/security.md) |
| `check-bot-commits.yml` | Guard PRs against bot-authored commits | [→](docs/workflows/check-bot-commits.md) |
| `pr-description.yml` | PR description written by Claude Code on every push (Claude subscription) | [→](docs/workflows/pr-description.md) |
| `cleanup-ghcr.yml` | Scheduled GHCR retention: keeps releases and recent images, deletes the rest and old layer caches | [→](docs/workflows/cleanup-ghcr.md) |
| `cleanup-runs.yml` | Scheduled workflow-run retention: keeps recent runs and the last runs of each workflow, deletes the rest, and optionally old artifacts | [→](docs/workflows/cleanup-runs.md) |

## Documentation

Full documentation is available at **https://kevindebenedetti.github.io/github-workflows/**.
It is generated from the `docs/` directory: the documentation site polls this repository on a schedule.

See [`examples/`](examples/) for ready-to-copy caller workflows.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

These workflows run with the tokens and secrets of the repositories that call them. See [SECURITY.md](SECURITY.md) to report a vulnerability and for safe-usage guidelines (pin a release, pass secrets explicitly, least-privilege permissions).

## License

MIT — see [LICENSE](LICENSE).
