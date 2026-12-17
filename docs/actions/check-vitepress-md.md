---
title: Action — check-vitepress-md
---

# Action — check-vitepress-md

Detects unescaped Vue template interpolations (<code v-pre>{{ expr }}</code>) in
`docs/` markdown files. VitePress compiles every Markdown file as a Vue SFC, so
any interpolation left outside a fenced code block or a `v-pre` wrapper is
evaluated at SSR build time and crashes the build with a `TypeError` when the
referenced variable is undefined.

## Usage

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1

  - uses: KevinDeBenedetti/github-workflows/.github/actions/check-vitepress-md@8d9d5b29d1c8d9d56a01dc6a00fabb1fec8db4c6 # v0.59.0 # x-release-please-version
    with:
      docs-directory: docs # optional — defaults to docs
```

## Inputs

| Input            | Default | Description                          |
| ---------------- | ------- | ------------------------------------ |
| `docs-directory` | `docs`  | Path to the docs folder to scan; `.` for the repository root. A folder that does not exist fails the step |

## Notes

- Scans every `docs/**/*.md` file line by line for unescaped <code v-pre>{{ ... }}</code> interpolations.
- Lines inside fenced code blocks (` ``` ` or `~~~`) are treated as safe and skipped.
- Lines inside a `::: v-pre` block, or any line containing a `v-pre` attribute (e.g. `<code v-pre>`, `<span v-pre>`), are treated as safe and skipped.
- Fails (exit `1`) and prints `file:line` for each remaining unescaped interpolation, along with fix options.
- Suggested fixes:
  - Inline code: `<code v-pre>${{ expr }}</code>`
  - Inline text: `<span v-pre>{{ expr }}</span>`
  - Block: `::: v-pre` / `{{ expr }}` / `:::`
- Dual-mode: in CI / standalone runs with no arguments it discovers all `docs/**/*.md`; under prek / pre-commit the staged `.md` files are passed as arguments.
