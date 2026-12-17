---
title: notify-deployment
---

# notify-deployment

Composite action that generates a GitHub Job Summary with deployment details, environment information, and links to monitoring dashboards.

## Usage

::: v-pre

```yaml
- name: Notify Deployment
  if: always()
  uses: KevinDeBenedetti/github-workflows/.github/actions/notify-deployment@8d9d5b29d1c8d9d56a01dc6a00fabb1fec8db4c6 # v0.59.0 # x-release-please-version
  with:
    app-name: 'my-app-dev'
    environment: 'development'
    status: ${{ job.status }}
    version: 'dev-latest'
    url: 'app.example.com'
    argocd-url: 'https://argocd.example.com/applications/my-app-dev'
    infra-commit-url: 'https://github.com/<owner>/<infra-repo>/commit/<sha>'
```

:::

## Inputs

| Input | Description | Required | Default |
|-------|-------------|----------|---------|
| `app-name` | Name of the application (e.g. `my-app-dev`) | Yes | — |
| `environment` | Environment name (e.g., development, production) | No | `development` |
| `status` | Deployment status (success, failure) | No | `success` |
| `version` | Image version or tag | Yes | — |
| `url` | Application URL, with or without scheme (`https://` is added when missing) | No | — |
| `argocd-url` | ArgoCD application dashboard URL | No | — |
| `infra-commit-url` | Link to the infra commit behind the deployment | No | — |
| `infra-link-label` | Text of that link (e.g. `Infra PR` when the URL points to a pull request) | No | `Infra commit` |

## Output

The action generates a formatted Markdown table in the GitHub Job Summary containing:

- ✅ or ❌ status icon
- Environment name
- Version/tag information
- Application URL (if provided)
- Links to monitoring dashboards:
  - 🛰️ ArgoCD application (if provided)
  - 📝 Infra commit (if provided)
  - 📊 Workflow run logs

### Example Output

```markdown
✅ Deployment my-app-dev

| Property | Value |
| :--- | :--- |
| **Status** | ✅ success |
| **Environment** | `development` |
| **Version** | `dev-latest` |
| **URL** | [app.example.com](https://app.example.com) |

Monitoring:
- 🛰️ [View in ArgoCD](https://argocd.example.com/applications/my-app-dev)
- 📝 [Infra commit](https://github.com/<owner>/<infra-repo>/commit/<sha>)
- 📊 [Workflow run logs](...)
```

## Tips

- Use `if: always()` to ensure notifications are sent even if previous steps fail
- Use <code v-pre>${{ job.status }}</code> to automatically capture success/failure
- Set `url` to the production endpoint for visibility
- Link to ArgoCD for synchronization status checks
- The script is `notify-deployment.sh`; its tests are in `tests/notify-deployment.bats`.
