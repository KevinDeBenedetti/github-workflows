# Changelog

## [0.63.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.62.0...v0.63.0) (2026-12-25)


### ⚠ BREAKING CHANGES

* **renovate:** renovate.yml is removed: a caller that moves its pin to this release fails when the run starts. Delete the caller and let the scheduled run of KevinDeBenedetti/renovate-config process the repository, or run renovatebot/github-action from a workflow of your own.

### Features

* **renovate:** remove the reusable renovate.yml workflow ([9c95ac5](https://github.com/KevinDeBenedetti/github-workflows/commit/9c95ac5664f6ea6ba0dde1983c2357f4d60c504d)), refs [#249](https://github.com/KevinDeBenedetti/github-workflows/issues/249)

## [0.62.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.61.1...v0.62.0) (2026-12-23)


### ⚠ BREAKING CHANGES

* a caller that still passes a removed input fails when the run starts. ci-shell.yml (run-link-check, link-check-paths, run-docs-link-check, run-docs-external-link-check, run-vitepress-check, docs-directory) and ci-node.yml (run-link-check, link-check-paths): call ci-docs.yml, which takes the same inputs. security.yml (run-node-audit, node-working-directory, run-python-audit, python-working-directory): the OSV scan replaces them, and run-osv-scan now defaults to true, so a caller with lockfiles gets a scan that fails on a known vulnerability of any severity (ignore an advisory in osv-scanner.toml, or set run-osv-scan: false). cd-docs.yml (client-id, target-repo, target-directory, the APP_PRIVATE_KEY secret, the docs-synced output): nothing replaces them, the central site polls the docs. ci-terraform.yml: run-tflint now defaults to true, so a module with tflint findings fails until fixed or run-tflint: false.

### Features

* remove the deprecated docs and audit inputs, turn run-tflint and run-osv-scan on ([7c87607](https://github.com/KevinDeBenedetti/github-workflows/commit/7c87607bd8e1770553ea877bf8cc8b752c4273ba)), closes [#203](https://github.com/KevinDeBenedetti/github-workflows/issues/203)

## [0.61.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.61.0...v0.61.1) (2026-12-18)


### Bug Fixes

* **install-tool:** retry the git clone of a tool like its downloads ([d2c3d2d](https://github.com/KevinDeBenedetti/github-workflows/commit/d2c3d2d381d585ae9f1cd2086b7acc40ca9e40e5)), closes [#276](https://github.com/KevinDeBenedetti/github-workflows/issues/276)

## [0.61.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.60.0...v0.61.0) (2026-12-18)


### ⚠ BREAKING CHANGES

* **propagate-release:** the reusable workflow propagate-release.yml and the propagate-release action are removed; no caller outside this repository used them. Pins move through Renovate: the shared preset KevinDeBenedetti/renovate-config opens a weekly pull request of the github-workflows pins.

### Miscellaneous Chores

* **propagate-release:** remove the release propagation ([3d29c1f](https://github.com/KevinDeBenedetti/github-workflows/commit/3d29c1f321cf9433e2612d3f9984a32cf5e5b33f)), closes [#250](https://github.com/KevinDeBenedetti/github-workflows/issues/250)

## [0.60.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.59.0...v0.60.0) (2026-12-18)


### Features

* **security:** turn the deprecated run-node-audit off by default ([6af22a5](https://github.com/KevinDeBenedetti/github-workflows/commit/6af22a5117433528b3347a51d5fbe29c47215ba9)), closes [#272](https://github.com/KevinDeBenedetti/github-workflows/issues/272)

## [0.59.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.58.2...v0.59.0) (2026-12-17)


### Features

* **ci-commits:** offer the commit-message check as a reusable workflow ([9c455b0](https://github.com/KevinDeBenedetti/github-workflows/commit/9c455b03e53f7493de5ba4dc49ef5cd1c5c222a0)), closes [#268](https://github.com/KevinDeBenedetti/github-workflows/issues/268)

## [0.58.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.58.1...v0.58.2) (2026-12-15)


### Bug Fixes

* **notify-release-reviewers:** ask a reviewer listed twice only once ([e990b8f](https://github.com/KevinDeBenedetti/github-workflows/commit/e990b8f0ab01ce234769e4d5233116ede5c3a139))

## [0.58.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.58.0...v0.58.1) (2026-12-12)


### Bug Fixes

* **propagate-release:** keep private consumers out of a public repository's propagation ([893feab](https://github.com/KevinDeBenedetti/github-workflows/commit/893feab0745721687c44fd0cbe36757f99f0a407)), closes [#255](https://github.com/KevinDeBenedetti/github-workflows/issues/255) [#238](https://github.com/KevinDeBenedetti/github-workflows/issues/238) [#227](https://github.com/KevinDeBenedetti/github-workflows/issues/227) [#237](https://github.com/KevinDeBenedetti/github-workflows/issues/237) [#247](https://github.com/KevinDeBenedetti/github-workflows/issues/247)

## [0.58.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.57.2...v0.58.0) (2026-12-04)


### Features

* name the keys a release no longer declares in the propagation pull request ([2e93551](https://github.com/KevinDeBenedetti/github-workflows/commit/2e93551b520d6125eaed8bf43dddcaa334d133f5)), closes [#233](https://github.com/KevinDeBenedetti/github-workflows/issues/233) [#243](https://github.com/KevinDeBenedetti/github-workflows/issues/243) [#244](https://github.com/KevinDeBenedetti/github-workflows/issues/244)

## [0.57.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.57.1...v0.57.2) (2026-12-04)


### Bug Fixes

* **ci:** key the check workflows' concurrency on the commit for a push ([0200d26](https://github.com/KevinDeBenedetti/github-workflows/commit/0200d26c6c96a7049bb07e3ee452d089ff6fc8f6))

## [0.57.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.57.0...v0.57.1) (2026-12-03)


### Bug Fixes

* close the audit findings [#228](https://github.com/KevinDeBenedetti/github-workflows/issues/228) to [#232](https://github.com/KevinDeBenedetti/github-workflows/issues/232), [#234](https://github.com/KevinDeBenedetti/github-workflows/issues/234) and [#235](https://github.com/KevinDeBenedetti/github-workflows/issues/235) ([248944c](https://github.com/KevinDeBenedetti/github-workflows/commit/248944cc31202fa08daaed9aa5b964c365804733)), closes [#229](https://github.com/KevinDeBenedetti/github-workflows/issues/229) [#230](https://github.com/KevinDeBenedetti/github-workflows/issues/230) [#231](https://github.com/KevinDeBenedetti/github-workflows/issues/231)

## [0.57.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.56.2...v0.57.0) (2026-11-26)


### ⚠ BREAKING CHANGES

* release.yml no longer declares app-client-id, app-workflows-permission, RELEASE_TOKEN and APP_PRIVATE_KEY.

### Features

* add docs, image, Terraform, Kubernetes and OSV checks, drop deprecated release inputs ([dc6b311](https://github.com/KevinDeBenedetti/github-workflows/commit/dc6b3112910f8ceb2dfd421f282825a0dc7cfa92)), closes [#135](https://github.com/KevinDeBenedetti/github-workflows/issues/135) [#191](https://github.com/KevinDeBenedetti/github-workflows/issues/191) [#192](https://github.com/KevinDeBenedetti/github-workflows/issues/192) [#193](https://github.com/KevinDeBenedetti/github-workflows/issues/193) [#194](https://github.com/KevinDeBenedetti/github-workflows/issues/194) [#195](https://github.com/KevinDeBenedetti/github-workflows/issues/195) [#196](https://github.com/KevinDeBenedetti/github-workflows/issues/196) [#197](https://github.com/KevinDeBenedetti/github-workflows/issues/197) [#198](https://github.com/KevinDeBenedetti/github-workflows/issues/198) [#199](https://github.com/KevinDeBenedetti/github-workflows/issues/199) [#200](https://github.com/KevinDeBenedetti/github-workflows/issues/200) [#201](https://github.com/KevinDeBenedetti/github-workflows/issues/201)

## [0.56.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.56.1...v0.56.2) (2026-11-24)


### Bug Fixes

* **renovate:** let the App token read Dependabot alerts ([1d23023](https://github.com/KevinDeBenedetti/github-workflows/commit/1d2302317c431743452ffff549841295bbdbc509))

## [0.56.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.56.0...v0.56.1) (2026-11-23)


### Bug Fixes

* **check-docs-external-links:** check broken links again before failing ([c31dee8](https://github.com/KevinDeBenedetti/github-workflows/commit/c31dee89506a4aaea74cd62c1c04db72c7d2f79b))

## [0.56.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.55.0...v0.56.0) (2026-11-23)


### Features

* **renovate:** share the Renovate preset and make renovate.yml reusable ([c93fe85](https://github.com/KevinDeBenedetti/github-workflows/commit/c93fe852a3345812af185140aa934e24984052e9))
* **setup-promtool:** add a tested promtool + yq installer, and stop repeating Renovate pins ([6f5f7cd](https://github.com/KevinDeBenedetti/github-workflows/commit/6f5f7cd595979e0ed5538ffdadc6be71c5ff418d)), closes [#151](https://github.com/KevinDeBenedetti/github-workflows/issues/151) [#154](https://github.com/KevinDeBenedetti/github-workflows/issues/154)

## [0.55.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.54.0...v0.55.0) (2026-11-22)


### Features

* **propagate-release:** move prek.toml hook revs with consumer workflow pins ([f763a35](https://github.com/KevinDeBenedetti/github-workflows/commit/f763a35ef880f120fd7d78feb86d8edf5f92ddd5))

## [0.54.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.53.0...v0.54.0) (2026-11-21)


### Features

* **ci-shell:** add shellcheck-extra-paths, and run Renovate from a workflow ([2e0aab8](https://github.com/KevinDeBenedetti/github-workflows/commit/2e0aab8cb68df5d34c360f841a5d272f4aee1685)), closes [#139](https://github.com/KevinDeBenedetti/github-workflows/issues/139) [#145](https://github.com/KevinDeBenedetti/github-workflows/issues/145)

## [0.53.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.52.0...v0.53.0) (2026-11-21)


### Features

* **cd-docs:** add a runner input, plus local hooks, tested action scripts and SHA pins in the docs ([2a0e20f](https://github.com/KevinDeBenedetti/github-workflows/commit/2a0e20f5d8ef0eddedb201209352853b8da8b250)), closes [#140](https://github.com/KevinDeBenedetti/github-workflows/issues/140) [#141](https://github.com/KevinDeBenedetti/github-workflows/issues/141) [#142](https://github.com/KevinDeBenedetti/github-workflows/issues/142) [#143](https://github.com/KevinDeBenedetti/github-workflows/issues/143)

## [0.52.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.51.0...v0.52.0) (2026-11-21)


### ⚠ BREAKING CHANGES

* **cd-docker:** cd-buildkit.yml is removed; call cd-docker.yml as docs/workflows/cd-docker.md describes.

### Features

* **cd-docker:** add runner, registry-cache and deployment inputs and remove cd-buildkit ([8aa3c39](https://github.com/KevinDeBenedetti/github-workflows/commit/8aa3c39930df338cc306cfaa8e271e3e78e31314)), closes [#134](https://github.com/KevinDeBenedetti/github-workflows/issues/134)

## [0.51.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.50.1...v0.51.0) (2026-11-19)


### ⚠ BREAKING CHANGES

* the buildkit-build and prek-home composite actions are removed. Callers that reference them must switch to another approach.

### Miscellaneous Chores

* remove self-hosted runner support and the buildkit-build and prek-home actions ([da2edee](https://github.com/KevinDeBenedetti/github-workflows/commit/da2edeea1b304e7eabfedfc3eb2b312620a29866))

## [0.50.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.50.0...v0.50.1) (2026-11-19)


### Bug Fixes

* **ci-node:** let a bun project with no tests pass ([dcf9f55](https://github.com/KevinDeBenedetti/github-workflows/commit/dcf9f55b2b4f6e0daefee58864472d8839d6eee3))

## [0.50.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.49.0...v0.50.0) (2026-11-18)


### Features

* **check-bot-commits:** add action to check for bot commits in pull requests ([d13cac7](https://github.com/KevinDeBenedetti/github-workflows/commit/d13cac78f008fbe5f33653738ed6f4380f4012bd))
* **image-tags:** compute OCI labels once for every container build ([da484bf](https://github.com/KevinDeBenedetti/github-workflows/commit/da484bfd754a6bb61da57288f76697392c172b53))


### Bug Fixes

* **actionlint:** honour shell quoting in flags ([cb024ac](https://github.com/KevinDeBenedetti/github-workflows/commit/cb024acba6c6448c7ae480d788b7bf7d2af0f836))

## [0.49.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.48.0...v0.49.0) (2026-11-18)


### Features

* **image-tags:** compute image name, tags and cache ref once for cd-buildkit and cd-docker ([73c8791](https://github.com/KevinDeBenedetti/github-workflows/commit/73c879154d82499d023b8ec92c00606e596599cb))

## [0.48.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.47.0...v0.48.0) (2026-11-16)


### Features

* **ci:** add ci-checksums workflow for tool checksum verification ([9271977](https://github.com/KevinDeBenedetti/github-workflows/commit/9271977d17ccb7d27af4221d584d29b5d17541c2))

## [0.47.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.46.0...v0.47.0) (2026-11-16)


### Features

* **secret-scan:** move the Gitleaks scan into a tested composite action ([4068625](https://github.com/KevinDeBenedetti/github-workflows/commit/40686252fa99165249c2f6a5fb54aa8f4355289b))


### Bug Fixes

* **ci:** keep a merged pull request's run out of its base branch's concurrency group ([6c2f59e](https://github.com/KevinDeBenedetti/github-workflows/commit/6c2f59ed096f6882a251a2494eeb7a0eb5519e83))

## [0.46.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.45.0...v0.46.0) (2026-11-16)


### ⚠ BREAKING CHANGES

* **change-base:** check-docs-external-links and detect-changes need runner 2.336.0 or newer and no longer run on GitHub Enterprise Server: they call change-base with `uses: $/`. detect-changes compares a new branch with its fork point instead of HEAD~1; with no change base (a manual or scheduled run, which used to compare HEAD~1, or a shallow clone, which used to fail) it counts every app as changed. check-commit-msg exits 2 on a range git cannot read, where it used to pass.

### Features

* **change-base:** find the commit a run's change starts from in one action ([6c0afce](https://github.com/KevinDeBenedetti/github-workflows/commit/6c0afcefab2a05f1a60ad46f3a75cab4bdaef393))
* **cleanup-deployments:** add a scheduled cleanup of old deployment records ([449dd87](https://github.com/KevinDeBenedetti/github-workflows/commit/449dd87a513be5c0bf499f5731f40f5db8033916))
* **docs:** add domain documentation and issue tracker guidelines ([de7320c](https://github.com/KevinDeBenedetti/github-workflows/commit/de7320c8e1eff924fe47acb16151488b404e30e7))

## [0.45.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.44.0...v0.45.0) (2026-11-14)


### Features

* **ci-prek:** keep the hook environments on the runner's node with prek-home ([1a546fa](https://github.com/KevinDeBenedetti/github-workflows/commit/1a546fa33784607e568ea874307fe812c7e57810))

## [0.44.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.43.0...v0.44.0) (2026-11-12)


### Features

* **pr-description:** add support for rewriting pull request titles as Conventional Commits ([ef5d292](https://github.com/KevinDeBenedetti/github-workflows/commit/ef5d29297ca4f7c4f8cd5e022894b2dafc94df97))

## [0.43.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.42.0...v0.43.0) (2026-11-12)


### Features

* **workflows:** add S3-compatible storage support for reports ([206819d](https://github.com/KevinDeBenedetti/github-workflows/commit/206819d74efc0ba35ca3df1ce0731ba2caac1b68))

## [0.42.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.41.0...v0.42.0) (2026-11-11)


### Features

* **cleanup-runs:** delete old artifacts on their own with artifacts-older-than-days ([d82cb9d](https://github.com/KevinDeBenedetti/github-workflows/commit/d82cb9dc66e77ba17e0b2ad847f39b14d57a0726))
* **workflows:** add artifact-retention-days to the perf and SEO workflows, 7 days by default ([4fb5d28](https://github.com/KevinDeBenedetti/github-workflows/commit/4fb5d28ae24ce5ee87e15efc5f5c8072be49f68e))

## [0.41.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.40.0...v0.41.0) (2026-11-09)


### Features

* **seo-crawl:** add retries for link checks and update documentation ([e98a391](https://github.com/KevinDeBenedetti/github-workflows/commit/e98a3918cffb858d6cd9e8b0782e3b6b1f4f1fdd))

## [0.40.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.39.1...v0.40.0) (2026-11-09)


### Features

* **ci-prek:** timeout-minutes input ([6e0f5d3](https://github.com/KevinDeBenedetti/github-workflows/commit/6e0f5d3b458c0a008014d0153a741767087f1e15))

## [0.39.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.39.0...v0.39.1) (2026-11-08)


### Bug Fixes

* **security:** scan a force-pushed branch from its fork point on the default branch ([3964d95](https://github.com/KevinDeBenedetti/github-workflows/commit/3964d95f7301577dfa1df004c44437e36d50148f))

## [0.39.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.38.0...v0.39.0) (2026-11-03)


### Features

* **propagate-release:** enhance auto-merge handling and documentation ([23ede96](https://github.com/KevinDeBenedetti/github-workflows/commit/23ede96b216b2344a6d305d31882bcd71a6f85d7))

## [0.38.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.37.0...v0.38.0) (2026-11-03)


### Features

* **workflow:** add propagate release workflow for consumer repositories ([6d075f6](https://github.com/KevinDeBenedetti/github-workflows/commit/6d075f687162a699ea65df6545200ca0bc595aff))
* **workflows:** add scheduled cleanup for workflow runs ([1c24848](https://github.com/KevinDeBenedetti/github-workflows/commit/1c2484806b5ca23d2726fd8ec93eb229cf37c16f))

## [0.37.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.36.1...v0.37.0) (2026-11-03)


### Features

* **cleanup-ghcr:** let pre-release images go with use-regex ([85cafc4](https://github.com/KevinDeBenedetti/github-workflows/commit/85cafc476a50f4a8676fc871c50fc0240eb80b28))
* **release:** cut pre-releases from a second branch with target-branch ([7782b49](https://github.com/KevinDeBenedetti/github-workflows/commit/7782b495151d26f22113bf188c6de7187166b79a))

## [0.36.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.36.0...v0.36.1) (2026-11-01)


### Bug Fixes

* **cd-buildkit:** add no major.minor alias to a pre-release ([f70a788](https://github.com/KevinDeBenedetti/github-workflows/commit/f70a788aaf36224912c998d205b2d36ae687dd89))
* **prerelease:** refuse a pre-release of a version already released ([976f72f](https://github.com/KevinDeBenedetti/github-workflows/commit/976f72fbc82797b2d1d863640ce9ad539b6fbe86))

## [0.36.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.35.0...v0.36.0) (2026-11-01)


### Features

* **prerelease:** add pre-releases of an integration branch ([27f586d](https://github.com/KevinDeBenedetti/github-workflows/commit/27f586d53ee2780e322cbef751caad367a0a684c))

## [0.35.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.34.0...v0.35.0) (2026-10-31)


### Features

* **security:** scan manual runs with the default branch's config, add secret-scan-upload-sarif ([6e191a8](https://github.com/KevinDeBenedetti/github-workflows/commit/6e191a87d62754bb87f1db9ff41ae91459116c49))


### Bug Fixes

* **perf:** upload the dot-folder reports of Lighthouse and Unlighthouse ([3a0e8fc](https://github.com/KevinDeBenedetti/github-workflows/commit/3a0e8fcfa238d50923e94c131bd1b74e59a4f543))

## [0.34.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.33.0...v0.34.0) (2026-10-30)


### Features

* **perf-lighthouse:** add Lighthouse CI workflow with one commit status per page ([54f80a9](https://github.com/KevinDeBenedetti/github-workflows/commit/54f80a9305c28296c4b446e5b77761f887042b05))

## [0.33.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.32.1...v0.33.0) (2026-10-30)


### Features

* **pr-description:** enhance context collection and description generation ([f3c3767](https://github.com/KevinDeBenedetti/github-workflows/commit/f3c3767d7504fc1f74d6674807e857f364804662))


### Bug Fixes

* **pr-description:** keep hyphens when dropping invisible characters ([c87cfc9](https://github.com/KevinDeBenedetti/github-workflows/commit/c87cfc9ef8d45104ede5cbb605cb1a7c4b8e1298))

## [0.32.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.32.0...v0.32.1) (2026-10-30)


### Bug Fixes

* **perf-sitespeed:** write the JSON the metrics extraction reads ([cf6273d](https://github.com/KevinDeBenedetti/github-workflows/commit/cf6273dc69d5ffa3fe4f6e40bef3c324ddea8700))

## [0.32.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.31.0...v0.32.0) (2026-10-28)


### Features

* **cleanup-ghcr:** add scheduled workflow for GHCR image retention ([46c33d5](https://github.com/KevinDeBenedetti/github-workflows/commit/46c33d5951a793d0133126bbb8f21ae4bc8e13ab))

## [0.31.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.30.0...v0.31.0) (2026-10-27)


### Features

* **cd-buildkit:** build with Docker Buildx on GitHub-hosted runners ([44d0f71](https://github.com/KevinDeBenedetti/github-workflows/commit/44d0f715899e6ff59af5f9e245d5474031cd8e74))

## [0.30.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.29.0...v0.30.0) (2026-10-27)


### Features

* **check-docs-external-links:** add action to check external links in Markdown files ([006ec9c](https://github.com/KevinDeBenedetti/github-workflows/commit/006ec9cbb57f71a5f11973eb356f1d500323f106))
* **pr-description:** add Claude Code integration for PR descriptions ([3fd57dc](https://github.com/KevinDeBenedetti/github-workflows/commit/3fd57dc34860aa312bd4aa61c9d138cdfb8c7244))
* **pr-description:** update language descriptions and enhance pull request template guidance ([b92ad7f](https://github.com/KevinDeBenedetti/github-workflows/commit/b92ad7fe2ba825962add39320d8afa51c22e51d4))

## [0.29.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.28.0...v0.29.0) (2026-10-24)


### Features

* **check-commit-msg:** add action to validate commit messages against Conventional Commits ([4890444](https://github.com/KevinDeBenedetti/github-workflows/commit/4890444cc0b3074c88f538eae1fc0bc4c38d60ba))

## [0.28.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.27.0...v0.28.0) (2026-10-24)


### ⚠ BREAKING CHANGES

* **supply-chain:** ci-terraform installs a pinned Terraform instead of the latest one, and ci-ansible pins ansible 14 (Python >= 3.12; set ansible-version on older interpreters).
* **workflows:** release.yml callers whose release PR edits .github/workflows/ files must set app-workflows-permission: true (the App token no longer carries every installation permission).

### Features

* **workflows:** add rootless BuildKit deploy and scorecard scanning ([088703d](https://github.com/KevinDeBenedetti/github-workflows/commit/088703d8a61fa1ed8bda4c1098281ed744343acb))


### Bug Fixes

* **ci:** close fork skip bypass and add single CI gate check ([52f9b69](https://github.com/KevinDeBenedetti/github-workflows/commit/52f9b6946dd111f8ad1f36b6dea492ecc68ac287))
* **security:** stop changes from silencing their own Gitleaks findings ([be7e1fc](https://github.com/KevinDeBenedetti/github-workflows/commit/be7e1fc113790198d03366bd6171dc8b647787f7))
* **supply-chain:** pin third-party actions by SHA, examples by release ([a74deb7](https://github.com/KevinDeBenedetti/github-workflows/commit/a74deb7ad85ce835679a673d1e67a87b9fa11c9f))
* **supply-chain:** verify downloaded tools, pin tool versions ([44f7bd0](https://github.com/KevinDeBenedetti/github-workflows/commit/44f7bd024f4e16ac8cdc7a5498b8496abe34ea5c))
* update workflows to use self-repository syntax and remove deprecated token inputs ([4387736](https://github.com/KevinDeBenedetti/github-workflows/commit/4387736fb6678ee887101482b9a2084cff0c00f2))
* **workflows:** attest images, scope tokens and harden build inputs ([9b9e897](https://github.com/KevinDeBenedetti/github-workflows/commit/9b9e89796fab37076cff4d1853e0f1ea14b66f07))
* **workflows:** harden security scanning and tool-install supply chain ([eb9acb1](https://github.com/KevinDeBenedetti/github-workflows/commit/eb9acb10b80a9a790476bb783b8d3be71777a6db))
* **workflows:** least-privilege tokens, no template injection, no persisted credentials ([e7af922](https://github.com/KevinDeBenedetti/github-workflows/commit/e7af922d7443c929b0dec1a7b77457925acb5208))

## [0.27.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.26.0...v0.27.0) (2026-10-20)


### Features

* **seo:** add scheduled SEO crawl for broken links and page tags ([c375b16](https://github.com/KevinDeBenedetti/github-workflows/commit/c375b16b4e66da1ed1d1837dc52c91eed3c41442))

## [0.26.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.25.0...v0.26.0) (2026-10-16)


### Features

* **perf:** add sitespeed.io and Unlighthouse performance workflows ([42bd36e](https://github.com/KevinDeBenedetti/github-workflows/commit/42bd36e45e67c3a69a2e4c68a0c8aa89c8e81420))

## [0.25.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.24.0...v0.25.0) (2026-10-11)


### ⚠ BREAKING CHANGES

* **release:** the v0 alias is no longer moved; pin @v0.<minor> instead.
* **workflows:** node-version defaults to 24 in ci-node, cd-pages and cd-vercel.
* **actions:** setup-node defaults to Node 24; shellcheck checks #!/bin/sh scripts as POSIX sh; notify-deployment only links an infra commit when infra-commit-url is set.
* **security:** codeql-languages defaults to ["javascript-typescript"].

### Features

* **release:** pin internal actions to the release, v0.&lt;minor&gt; alias ([d94a486](https://github.com/KevinDeBenedetti/github-workflows/commit/d94a48608f8c6bb442722555c7ead32f45f32a78))


### Bug Fixes

* **actions:** harden composite actions and test the docs checks ([9519ae5](https://github.com/KevinDeBenedetti/github-workflows/commit/9519ae51e1e7b5ba4f2786ce98e712e3f882114b))
* **ci:** prevent runner warnings for deprecated 'recursive' input in Bats action ([4803dcb](https://github.com/KevinDeBenedetti/github-workflows/commit/4803dcb9f66b18708640f1faca4ebe82cf2441d1))
* **security:** scan every PR and merged commit, audit the real Python deps ([6c31a59](https://github.com/KevinDeBenedetti/github-workflows/commit/6c31a59222348bbc11585337c39a7189ac77975d))
* **workflows:** bot-commit guard pagination, per-call concurrency, injection hardening ([875ed88](https://github.com/KevinDeBenedetti/github-workflows/commit/875ed884fa9c7e17171d63cdf53eb1bbd383a9dd))

## [0.24.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.23.0...v0.24.0) (2026-09-22)


### ⚠ BREAKING CHANGES

* **ci:** Add configurable clone depth for Gitleaks secret scanning

### Features

* **ci:** Add configurable clone depth for Gitleaks secret scanning ([188fb26](https://github.com/KevinDeBenedetti/github-workflows/commit/188fb2618a4daca84887c8efcdbd4a020cb55b8c))

## [0.23.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.22.0...v0.23.0) (2026-08-05)


### Features

* **ci:** add CI workflow for prek hooks and update release gates ([fc59952](https://github.com/KevinDeBenedetti/github-workflows/commit/fc5995237d860f4a31f05414e7ddaad2ebc677b3))

## [0.22.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.21.0...v0.22.0) (2026-08-04)


### Features

* **renovate:** add configuration for managing tool versions in workflows ([ff96a6f](https://github.com/KevinDeBenedetti/github-workflows/commit/ff96a6f22e6e9eb7d59f9b40decf8f53398f52c6))

## [0.21.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.20.0...v0.21.0) (2026-08-04)


### Features

* **.github/workflows:** add Prometheus rules CI workflow ([8cc5d3a](https://github.com/KevinDeBenedetti/github-workflows/commit/8cc5d3a66f39040283b457d821902700342418e2))

## [0.20.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.19.0...v0.20.0) (2026-08-04)


### ⚠ BREAKING CHANGES

* **release.yml:** improve tag handling and add resilience

### Bug Fixes

* **release.yml:** improve tag handling and add resilience ([0fe2f84](https://github.com/KevinDeBenedetti/github-workflows/commit/0fe2f843db398a468e46be881970e419767c3c13))

## [0.19.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.18.2...v0.19.0) (2026-07-29)


### ⚠ BREAKING CHANGES

* **deps:** update GitHub Actions workflows and add Dependabot configuration

### Miscellaneous Chores

* **deps:** update GitHub Actions workflows and add Dependabot configuration ([120e677](https://github.com/KevinDeBenedetti/github-workflows/commit/120e6771f30300db3c1170d488231103211ddba0))

## [0.18.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.18.1...v0.18.2) (2026-07-25)


### Bug Fixes

* **.github/workflows/ci-helm.yml:** add option to exclude paths during template dry-run ([0ee52fb](https://github.com/KevinDeBenedetti/github-workflows/commit/0ee52fbc2d3dc73ae438bc3bf29b4be81d67ebd7))
* **ci-helm:** drop --generate-name and bump setup-helm to v5 ([4a16860](https://github.com/KevinDeBenedetti/github-workflows/commit/4a16860520b3531a72e952176f445e214c4992ee))

## [0.18.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.18.0...v0.18.1) (2026-06-30)


### Bug Fixes

* **cd-kaniko:** add memory-reduction flags for executor ([b2cd4dc](https://github.com/KevinDeBenedetti/github-workflows/commit/b2cd4dcfa2713acd51116c72e72566fe75f30c31))

## [0.18.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.17.0...v0.18.0) (2026-06-22)


### Features

* **check-bot-commits:** add configurable runner input ([e30d34e](https://github.com/KevinDeBenedetti/github-workflows/commit/e30d34e87392821b49f8971147bd5b2c88f886fe))

## [0.17.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.16.0...v0.17.0) (2026-06-17)


### Features

* **check-docs:** add docs-directory input to link/vitepress actions ([f4dfe13](https://github.com/KevinDeBenedetti/github-workflows/commit/f4dfe13ed5e5cee53835f5f0a36c6e5bae42fb69))
* **purge-todo-done:** add prepare-commit-msg hook that flushes done tasks ([f3a4dc3](https://github.com/KevinDeBenedetti/github-workflows/commit/f3a4dc3a3eb0285d69f3f791106ff40b27878262))

## [0.16.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.15.1...v0.16.0) (2026-06-17)


### Features

* **ai-commit-msg:** add prepare-commit-msg hook that pre-fills messages via Claude ([6253c93](https://github.com/KevinDeBenedetti/github-workflows/commit/6253c93363c63df0a92ff6cd04eac9966b32ca16))

## [0.15.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.15.0...v0.15.1) (2026-06-16)


### Bug Fixes

* release config ([b0b202d](https://github.com/KevinDeBenedetti/github-workflows/commit/b0b202dc5a86ca8e96facba47c9b71466d1310b2))

## [0.15.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.14.1...v0.15.0) (2026-06-16)


### Features

* add notify on release PR updates & docs ([cfec09d](https://github.com/KevinDeBenedetti/github-workflows/commit/cfec09d2d5f23059e96cfde78d5e55129f5abf82))

## [0.14.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.14.0...v0.14.1) (2026-06-16)


### Bug Fixes

* pr notification ([be40a16](https://github.com/KevinDeBenedetti/github-workflows/commit/be40a169aafcacffc46d26a424b86bb1287087b9))

## [0.14.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.13.0...v0.14.0) (2026-06-16)


### Features

* release notification auto ([f9e4959](https://github.com/KevinDeBenedetti/github-workflows/commit/f9e49592ee023b614296c0ac49e4c6c6c87ac106))


### Bug Fixes

* release app gh ([2c2fe80](https://github.com/KevinDeBenedetti/github-workflows/commit/2c2fe80f367075e08ea4e27d1c34b05aef9cef8e))

## [0.13.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.12.2...v0.13.0) (2026-06-15)


### Features

* add github app for release ([44daff2](https://github.com/KevinDeBenedetti/github-workflows/commit/44daff2fc7aca492cfcaf81e456e6157e0df4c2c))

## [0.12.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.12.1...v0.12.2) (2026-06-15)


### Bug Fixes

* revert skip release ([265b896](https://github.com/KevinDeBenedetti/github-workflows/commit/265b8964d392d89907a3ddbb152b21f1fa68c401))
* terraform workflow ([740aa1e](https://github.com/KevinDeBenedetti/github-workflows/commit/740aa1eee0adaa8a791dc403e57c771c59585e75))

## [0.12.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.12.0...v0.12.1) (2026-06-15)


### Bug Fixes

* gh pages deployment ([3e9238a](https://github.com/KevinDeBenedetti/github-workflows/commit/3e9238a8773368d0209efbacff85f7900c1e5583))
* terraform ci ([aaef736](https://github.com/KevinDeBenedetti/github-workflows/commit/aaef7366606372fa9ad17c7467308d545a0a0950))

## [0.12.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.11.5...v0.12.0) (2026-06-15)


### Features

* update tags & review all workflows ([2d72b0c](https://github.com/KevinDeBenedetti/github-workflows/commit/2d72b0c321a53aeaed9b208ae56bd70bd0b44bce))


### Bug Fixes

* add allowed bots ([ec5ee0d](https://github.com/KevinDeBenedetti/github-workflows/commit/ec5ee0dfb3c35ed9edf4642d1f7bebb5d46a9caf))
* bots allowed ([d0c0ac4](https://github.com/KevinDeBenedetti/github-workflows/commit/d0c0ac4c69543a568f69330db3089b4361591495))
* clean todo & cd vercel ([1b025e1](https://github.com/KevinDeBenedetti/github-workflows/commit/1b025e1687f010913e21511258b2d3c5da2dd9ab))
* node runner ci ([ae48bd7](https://github.com/KevinDeBenedetti/github-workflows/commit/ae48bd706e88fa24ba30f2fafc68607124f45b5b))
* permissions ([3798436](https://github.com/KevinDeBenedetti/github-workflows/commit/3798436db2d11ffe1cbc413289a397b5e327fafb))

## [0.11.5](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.11.4...v0.11.5) (2026-06-13)


### Bug Fixes

* kaniko ([498897f](https://github.com/KevinDeBenedetti/github-workflows/commit/498897ffafb8bce664fe81ceafa2a4455d6d095d))

## [0.11.4](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.11.3...v0.11.4) (2026-06-13)


### Bug Fixes

* kaniko ([7569389](https://github.com/KevinDeBenedetti/github-workflows/commit/75693897678a05dfc3838e1af8feb7c83df22585))

## [0.11.3](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.11.2...v0.11.3) (2026-06-12)


### Bug Fixes

* kaniko ([fe36f9d](https://github.com/KevinDeBenedetti/github-workflows/commit/fe36f9d933d9cc60376782cd8619c7d84ce9ec2e))

## [0.11.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.11.1...v0.11.2) (2026-06-11)


### Bug Fixes

* gh app ([6a79b24](https://github.com/KevinDeBenedetti/github-workflows/commit/6a79b24d7a299d09fab3a18307b1842e934226a0))

## [0.11.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.11.0...v0.11.1) (2026-06-10)


### Bug Fixes

* gh app ([5dde701](https://github.com/KevinDeBenedetti/github-workflows/commit/5dde7012bc0f23b22fa030254524933449979373))
* runners ci ([19b41fd](https://github.com/KevinDeBenedetti/github-workflows/commit/19b41fdfc2b044f561afa839f18a0d0652c5de2d))

## [0.11.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.10.0...v0.11.0) (2026-06-10)


### Features

* self runners ([2ef4a7b](https://github.com/KevinDeBenedetti/github-workflows/commit/2ef4a7bd78418506a06aa68420fe19bb8e2a67b3))


### Bug Fixes

* add shellcheck ([16b1622](https://github.com/KevinDeBenedetti/github-workflows/commit/16b16225eee970631e5d9b400d57c00f35c93a4a))

## [0.10.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.9.2...v0.10.0) (2026-06-10)


### Features

* add kaniko ([7df3480](https://github.com/KevinDeBenedetti/github-workflows/commit/7df34801e3fa57b83b4db0c3ede67d630d5a6bca))

## [0.9.2](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.9.1...v0.9.2) (2026-06-08)


### Bug Fixes

* gitleaks version ([c1bef5b](https://github.com/KevinDeBenedetti/github-workflows/commit/c1bef5b5245b95bcf418216ad4ffb95060a27e18))

## [0.9.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.9.0...v0.9.1) (2026-06-08)


### Bug Fixes

* ci terraform ([e730bd1](https://github.com/KevinDeBenedetti/github-workflows/commit/e730bd15e4bb9021fb30e3a6cd2c80aa6fb7067b))

## [0.9.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.8.0...v0.9.0) (2026-06-06)


### Features

* add notify-deployment composite action ([2f37afe](https://github.com/KevinDeBenedetti/github-workflows/commit/2f37afe2cd5b199d86f79737b97f5d23e4874e21))


### Bug Fixes

* update release-please action to version 5 ([b5c10b2](https://github.com/KevinDeBenedetti/github-workflows/commit/b5c10b27de5086a4fb477431c0f8fc8629116e32))
* update setup actions for Python and Terraform to latest versions ([dba2df8](https://github.com/KevinDeBenedetti/github-workflows/commit/dba2df8107ddd30fee6f4dd1b95f848e494c3b46))

## [0.8.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.7.0...v0.8.0) (2026-04-18)


### Features

* enhance actionlint and kubeconform installation with retry logic and output redirection ([cef23e8](https://github.com/KevinDeBenedetti/github-workflows/commit/cef23e8f22d2b23caac0774109c82857945689c9))

## [0.7.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.6.0...v0.7.0) (2026-04-17)


### Features

* add CI workflows for Ansible, Helm, and Terraform with corresponding inputs and jobs ([e4255dc](https://github.com/KevinDeBenedetti/github-workflows/commit/e4255dc5b84981fb3716687696bd9fa7cff0b151))

## [0.6.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.5.0...v0.6.0) (2026-04-17)


### Features

* add deployments permission for Docker job ([96e567f](https://github.com/KevinDeBenedetti/github-workflows/commit/96e567f7b8934fccc56e0dc886e954c450a1776b))

## [0.5.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.4.0...v0.5.0) (2026-04-13)


### Features

* add optional GitHub token input to workflows for API access ([4aaedc6](https://github.com/KevinDeBenedetti/github-workflows/commit/4aaedc683f8cfe552c189fbbd82b487ea551ec8f))
* add version and build-args inputs to Docker workflow for enhanced flexibility ([f5b1e31](https://github.com/KevinDeBenedetti/github-workflows/commit/f5b1e312c3987145d949b4f8005f21c65d7e3514))
* enhance kubeconform action to support regex exclusion patterns and remove deprecated maintenance workflow ([4a0ea55](https://github.com/KevinDeBenedetti/github-workflows/commit/4a0ea5591a6428b0af745efc213579a7ded275c1))
* **kubeconform:** add ignore-missing-schemas input for custom CRDs ([9b7af88](https://github.com/KevinDeBenedetti/github-workflows/commit/9b7af88ccef5d5d086f8afea262b18ec729b774c))
* **kubeconform:** add kubeconform-ignore-missing-schemas input for custom CRDs ([204c7cb](https://github.com/KevinDeBenedetti/github-workflows/commit/204c7cb0c1c83a75af6b9349a532a908ee1eccdf))


### Bug Fixes

* update kubeconform exclude pattern to use regex format ([517fd88](https://github.com/KevinDeBenedetti/github-workflows/commit/517fd88881b9ca14de2bcd2b3a4d7472cecc149f))

## [0.4.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.3.0...v0.4.0) (2026-03-20)


### Features

* add VitePress markdown check action and update workflows for centralized docs deployment ([62ff767](https://github.com/KevinDeBenedetti/github-workflows/commit/62ff767e90a64590a7b3c33da56119fd22049381))
* update deployment workflow to directly deploy docs to GitHub Pages ([688549d](https://github.com/KevinDeBenedetti/github-workflows/commit/688549dfd35b9913410923e6b388462788a9049d))

## [0.3.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.2.1...v0.3.0) (2026-03-20)


### Features

* add pre-commit hook to check for unescaped Vue interpolations in markdown files ([aef16fd](https://github.com/KevinDeBenedetti/github-workflows/commit/aef16fdf6562afd3d8606bbd637297415ca133d4))


### Bug Fixes

* allow SARIF report upload to continue on error in CodeQL job ([38e2a8d](https://github.com/KevinDeBenedetti/github-workflows/commit/38e2a8d045282afe354fe402104089b844398db3))

## [0.2.1](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.2.0...v0.2.1) (2026-03-19)


### Bug Fixes

* update upload-pages-artifact action to version 4 in CI workflow ([0d7ab07](https://github.com/KevinDeBenedetti/github-workflows/commit/0d7ab077785b9b11a63b051a8e4de16afb07b7a8))

## [0.2.0](https://github.com/KevinDeBenedetti/github-workflows/compare/v0.1.0...v0.2.0) (2026-03-19)


### Features

* add .vitepressrc.json for documentation site configuration ([e0875bb](https://github.com/KevinDeBenedetti/github-workflows/commit/e0875bb43d3f57357db4f0bbd3d5ca4924d8de8a))
* add actionlint for validating GitHub Actions workflow files and remove yamllint ([f1fb3d0](https://github.com/KevinDeBenedetti/github-workflows/commit/f1fb3d0809aa5e8e0d6545081583085628211f2c))
* add actions autoupdate workflow with scheduling capabilities ([a043865](https://github.com/KevinDeBenedetti/github-workflows/commit/a0438651375587c32af1d4f706dca7cebb68d5b8))
* add CI workflows for shell scripts with ShellCheck, yamllint, and Bats tests ([1c93e8e](https://github.com/KevinDeBenedetti/github-workflows/commit/1c93e8e9b7bfe166e43eeba2f9b55f362ca7bfa4))
* Add CI/CD workflows for Node.js, Python, and Docker deployments ([fa0bccf](https://github.com/KevinDeBenedetti/github-workflows/commit/fa0bccfea17c7cce6a8084de4f34ac4cc300cc2f))
* add comprehensive documentation for GitHub Actions workflows and actions ([ba46545](https://github.com/KevinDeBenedetti/github-workflows/commit/ba46545c04923807722d638cf6b08ebdcb76237f))
* add default yamllint configuration and fallback to bundled config in action ([fd816b8](https://github.com/KevinDeBenedetti/github-workflows/commit/fd816b884488a0e53c6c2c5b0acb6814041311f7))
* Add Dependabot configuration files for various package ecosystems ([6402152](https://github.com/KevinDeBenedetti/github-workflows/commit/6402152f8e904dab41387bac7d7eada4e2b60457))
* add dispatch job to CI workflow and update PAT_TOKEN secret reference in dispatch workflow ([c4e99c9](https://github.com/KevinDeBenedetti/github-workflows/commit/c4e99c99982f17d3c17fd47698ea88c74c5703a1))
* add documentation for CI workflows and deployment processes for Node.js, Python, shell, and Docker ([1ac6793](https://github.com/KevinDeBenedetti/github-workflows/commit/1ac6793af4ff9bf6948feee532eebbbaebdc8f52))
* add documentation link check action and integrate into CI workflows ([c91bedb](https://github.com/KevinDeBenedetti/github-workflows/commit/c91bedb2d28c23f8e4e42f49393ad5d2857b76c0))
* add environment variable to force JavaScript actions to Node 24 in setup-bun ([88b2a7b](https://github.com/KevinDeBenedetti/github-workflows/commit/88b2a7bb88a5be1d24bc4338e1818bf37360757a))
* Add Gitleaks secret scanning to security workflow ([ee9606c](https://github.com/KevinDeBenedetti/github-workflows/commit/ee9606c308388be4f92811e588182e60eb2c1ee5))
* add kubeconform action and CI workflow for validating Kubernetes manifests ([242770d](https://github.com/KevinDeBenedetti/github-workflows/commit/242770dd5e65ac9744308009b9ab4522ace6567a))
* add label sync workflow and update sync-todo script for label management ([0ae2be0](https://github.com/KevinDeBenedetti/github-workflows/commit/0ae2be0790d8dade6c29e731ad63967158ca9ea8))
* add link check functionality to CI workflows for markdown files ([8fb305e](https://github.com/KevinDeBenedetti/github-workflows/commit/8fb305e5013aab79c5ffc8b72ce0f0b15cf0a44e))
* add maintenance workflow for purging deployments and workflow runs ([8b92def](https://github.com/KevinDeBenedetti/github-workflows/commit/8b92def143fc8134c8e8f478a2f52cba340c7783))
* add max-age-days input for deployment purge workflow to limit deletion by age ([858bdb4](https://github.com/KevinDeBenedetti/github-workflows/commit/858bdb4f1937532f4896c4d2c501d49390719ced))
* add new workflows for CI, deployment, and security checks ([a377b76](https://github.com/KevinDeBenedetti/github-workflows/commit/a377b7670f641230744e03410f9a86169924e301))
* add optional configuration for yamllint including config file path and strict mode ([8095739](https://github.com/KevinDeBenedetti/github-workflows/commit/8095739930ba010ff65f95de605c78a0fdcfc812))
* add optional GitHub token input for private submodule checkout in CI workflow ([bfa0ca5](https://github.com/KevinDeBenedetti/github-workflows/commit/bfa0ca537a45e0d359ed3050005fe06a5ea11cbc))
* add permissions for security job in test-security workflow ([1f2f53a](https://github.com/KevinDeBenedetti/github-workflows/commit/1f2f53ac08ae96dffa0976fa87a8101e0772ef34))
* add permissions for write access in todo-sync workflow jobs ([8225ac1](https://github.com/KevinDeBenedetti/github-workflows/commit/8225ac1609ed7bc512ff69f33cf656557a45111d))
* add purge-all-repos workflow and documentation for orchestrating maintenance across repositories ([5de5162](https://github.com/KevinDeBenedetti/github-workflows/commit/5de51621ba916166fad855f5c293149c34decc60))
* add purge-caches workflow for managing Action caches ([4863437](https://github.com/KevinDeBenedetti/github-workflows/commit/4863437285238234748309bdc6109ea779964438))
* add release configuration and update CI workflow to use specific action versions ([f504af1](https://github.com/KevinDeBenedetti/github-workflows/commit/f504af1d9a68e1f0e3b2e7b97a44b9f66fbb980f))
* Add reusable workflows for GitHub Pages, Vercel deployment, and maintenance tasks ([64da0f8](https://github.com/KevinDeBenedetti/github-workflows/commit/64da0f8af68b451932aae1ebd5d99d7d64857440))
* add TODO sync and label sync jobs to CI/CD workflow ([b7ce60d](https://github.com/KevinDeBenedetti/github-workflows/commit/b7ce60deab39fe3f85612a54dca6fccb246baf44))
* add TODO.md for backlog and documentation improvements ([afdb417](https://github.com/KevinDeBenedetti/github-workflows/commit/afdb4179d4286a14a7e9282f24e17395d5c79d00))
* add workflow_dispatch inputs for CI workflows and create test workflows for shell and security ([3a3381f](https://github.com/KevinDeBenedetti/github-workflows/commit/3a3381f9f26a7cc29da83cb9f53f953abdcb5782))
* add workflow_dispatch trigger to todo-sync workflow ([5d01859](https://github.com/KevinDeBenedetti/github-workflows/commit/5d018594ed8824f6841d6f656e6b1ffdaf9dd1f9))
* add workflows for bot commit checks and dependabot auto-merge with documentation ([810a9f8](https://github.com/KevinDeBenedetti/github-workflows/commit/810a9f8930852852b0b10a4d4edc9d425cf7bf9d))
* consolidate CI/CD workflows and add reusable test workflows ([60318cc](https://github.com/KevinDeBenedetti/github-workflows/commit/60318ccb42b375896d118173eac689b2b2d513d5))
* enhance CI workflow to include link checking and update documentation ([7614fb2](https://github.com/KevinDeBenedetti/github-workflows/commit/7614fb2eeaab7aa75c27d76ebc9e1b709ae1f52f))
* enhance prek.toml configuration for improved hook management ([a043865](https://github.com/KevinDeBenedetti/github-workflows/commit/a0438651375587c32af1d4f706dca7cebb68d5b8))
* enhance workflows for prek autoupdate and renovate with improved git identity handling and scheduling ([8627f73](https://github.com/KevinDeBenedetti/github-workflows/commit/8627f73d47ac034a14c0ad261b295b78eaba765b))
* implement bidirectional sync between TODO.yml and GitHub Issues ([b473245](https://github.com/KevinDeBenedetti/github-workflows/commit/b4732459736ed325b844c722989b10122bd5c98a))
* implement label synchronization and refactor sync-todo script ([155267e](https://github.com/KevinDeBenedetti/github-workflows/commit/155267e5777271b20182f595eac676814fafd3f6))
* improve PAT_TOKEN description for clarity and usage guidance ([fe78400](https://github.com/KevinDeBenedetti/github-workflows/commit/fe784006c1ae8aed6eda433cd4ccecd242295f14))
* refactor sync-todo script into modular structure and add linting support ([f3df955](https://github.com/KevinDeBenedetti/github-workflows/commit/f3df955ff65d84fa341cef3f659c53f8be921cc3))
* refactor sync-todo script to enhance issue fetching and updating logic ([1d6a95e](https://github.com/KevinDeBenedetti/github-workflows/commit/1d6a95e268021f44a502bc6870da0e50857131d0))
* remove VitePress configuration file as it is no longer needed ([eaf751b](https://github.com/KevinDeBenedetti/github-workflows/commit/eaf751b357971642a2d84c43f7c65bbcf688d311))
* restructure README for improved clarity and organization ([ceceab0](https://github.com/KevinDeBenedetti/github-workflows/commit/ceceab02e8c670789b98a69e5c04720a08a686d6))
* update action versions and improve CI workflows for consistency ([ff91b34](https://github.com/KevinDeBenedetti/github-workflows/commit/ff91b343a2b98edb5dcd3b5427a81855a7cd14c5))
* update action versions and improve workflow configurations across multiple files ([a043865](https://github.com/KevinDeBenedetti/github-workflows/commit/a0438651375587c32af1d4f706dca7cebb68d5b8))
* update actionlint installation path and improve file handling ([d1402e5](https://github.com/KevinDeBenedetti/github-workflows/commit/d1402e5a9493e31dc512e9f41bb8877f795d1d63))
* update Bats installation command to use sudo for proper permissions ([92f3cf1](https://github.com/KevinDeBenedetti/github-workflows/commit/92f3cf1593cee3e8a906f8789f831467fbc2e455))
* update documentation links to use absolute GitHub URLs and add link checking script ([f9c9022](https://github.com/KevinDeBenedetti/github-workflows/commit/f9c90223e0cad987daaf2d1212c4bed010fffbd4))
* update README for improved structure and usage clarity ([6f377f9](https://github.com/KevinDeBenedetti/github-workflows/commit/6f377f9ea81e4923152af364cb146cf894c28cef))
* Update README with detailed structure and reusable workflows for CI/CD actions ([efae6eb](https://github.com/KevinDeBenedetti/github-workflows/commit/efae6eb8d73b399a85e31ff071916a6ff0d3e5c8))
* update release configuration and enhance CI workflow with dynamic path detection ([4669284](https://github.com/KevinDeBenedetti/github-workflows/commit/46692844dbdea72a00cc70ff6279ac281b276aff))


### Bug Fixes

* add write permissions for actions in purge job ([67f2127](https://github.com/KevinDeBenedetti/github-workflows/commit/67f212709acecb65c91206e4d1de170b87319a3c))
* add write permissions for issues in release workflow ([d3e2505](https://github.com/KevinDeBenedetti/github-workflows/commit/d3e25051d8d4920645bc976a5e98cf38fd3b0f53))
* change priority of reusable workflow to low in TODO.yml ([455e59a](https://github.com/KevinDeBenedetti/github-workflows/commit/455e59a45cf609abcf60a9ae9745dfad16350190))
* correct command for type checking in CI workflow ([07a7fc5](https://github.com/KevinDeBenedetti/github-workflows/commit/07a7fc5d6528fc26fd85c2e4e9409eef1cced234))
* disable BATS testing in CI shell workflow ([4b07dc3](https://github.com/KevinDeBenedetti/github-workflows/commit/4b07dc39f0f396cc8a2e12aae262af2745ca02e2))
* enhance maintenance workflow integration in purge-all-repos job ([5f08abf](https://github.com/KevinDeBenedetti/github-workflows/commit/5f08abfa2491dea1df810f3312606fbb807a41ad))
* enhance purge summary reporting with detailed execution parameters and results ([44bd283](https://github.com/KevinDeBenedetti/github-workflows/commit/44bd2833f09f23a0e603f596a88579bc07a24d09))
* ensure consistent formatting and newline handling across workflow files ([b509efd](https://github.com/KevinDeBenedetti/github-workflows/commit/b509efd0397ae222185b31ac56af401b7f4ec480))
* ensure consistent usage and inheritance of secrets in CI/CD workflows ([0b3c8c0](https://github.com/KevinDeBenedetti/github-workflows/commit/0b3c8c0b4476b704acf0927e10cd28fb4d58bdff))
* improve repo filtering and output format in purge-all-repos workflow ([5a8fd75](https://github.com/KevinDeBenedetti/github-workflows/commit/5a8fd7523993078856e31688f28167efb4141d92))
* improve sync mode determination logic in TODO sync workflow ([046f54f](https://github.com/KevinDeBenedetti/github-workflows/commit/046f54f94f0b059cc7aee6113c6a0e20aef12518))
* optimize repo listing and filtering in purge-all-repos workflow ([0669b81](https://github.com/KevinDeBenedetti/github-workflows/commit/0669b8196fe6b7f819d3ac729fcc5c12b158834c))
* remove deprecated renovate workflow and related documentation ([a043865](https://github.com/KevinDeBenedetti/github-workflows/commit/a0438651375587c32af1d4f706dca7cebb68d5b8))
* remove outdated reference to scripts README in todo-sync documentation ([6e63053](https://github.com/KevinDeBenedetti/github-workflows/commit/6e63053fd0aca12af04acf3bd7c82dd20be0edec))
* remove unnecessary permissions from CI/CD workflows ([fa7471d](https://github.com/KevinDeBenedetti/github-workflows/commit/fa7471d21b328b792682893b8917d10b3dbf12b7))
* replace gitleaks-action with direct binary to handle force-push rewritten history ([03cfbae](https://github.com/KevinDeBenedetti/github-workflows/commit/03cfbaeb055335568a37cfb544f2b6f0226256c2))
* trigger centralized maintenance workflow with improved parameters and logging ([0e453c4](https://github.com/KevinDeBenedetti/github-workflows/commit/0e453c440dbe90290688437ad5ada3a8744a1c97))
* update action paths in CI workflow documentation for consistency ([348149e](https://github.com/KevinDeBenedetti/github-workflows/commit/348149e41c7adf06dbd2685770ae0a55cc9c0698))
* Update action paths in workflows and README for consistency ([c7b0fe5](https://github.com/KevinDeBenedetti/github-workflows/commit/c7b0fe5ab399d861825ab567a482833ff95dd941))
* update action versions to v5 for checkout, cache, and setup actions ([2e5e34a](https://github.com/KevinDeBenedetti/github-workflows/commit/2e5e34a8ca28b083839e0c06926f1326e44fff8c))
* Update CodeQL action versions and improve SARIF report upload condition ([f9039a4](https://github.com/KevinDeBenedetti/github-workflows/commit/f9039a404a5bac36b20a1d34998f1dfa57454831))
* update command for pip-audit in Python audit job ([abd0575](https://github.com/KevinDeBenedetti/github-workflows/commit/abd05756b3a3fa64411ad0fdfcdf38b4fa024365))
* update Docker workflow to use latest action versions and improve image reference handling ([b27f6ed](https://github.com/KevinDeBenedetti/github-workflows/commit/b27f6ed3de09917514c24913ae4c2b99859a7fb0))
* update Gitleaks action version and ensure environment variable is set correctly ([d391e1a](https://github.com/KevinDeBenedetti/github-workflows/commit/d391e1a753748ab5b72ff3949a67bac1fad47869))
* update jq command for repo listing in purge-all-repos workflow ([a955b3d](https://github.com/KevinDeBenedetti/github-workflows/commit/a955b3d9763d2735937ccb05344330d7531ff651))
* update link-check-paths description and default value in CI workflows ([a53f016](https://github.com/KevinDeBenedetti/github-workflows/commit/a53f016e7baa72fd6c76bdb96475c2ac6270cfeb))
* update owner retrieval method in purge-all-repos workflow ([4e1f96d](https://github.com/KevinDeBenedetti/github-workflows/commit/4e1f96dbf70fedaf982a35058a462a8b46651f5f))
* Update permissions for secret scanning job to include pull-requests access ([360ea40](https://github.com/KevinDeBenedetti/github-workflows/commit/360ea40d7ac8c968892759bd962e59a87705b15c))
* update repo listing command to use authenticated user/org context ([80dbe1e](https://github.com/KevinDeBenedetti/github-workflows/commit/80dbe1ea3074a22fb1b5fa738ded32df766b90eb))
* update status and priority of feature branch protection workflow issue ([62b98bc](https://github.com/KevinDeBenedetti/github-workflows/commit/62b98bc83194bc4ce36b078660d5a3c0ce8fd4ab))
* update status of feature branch protection workflow to done ([dae47a3](https://github.com/KevinDeBenedetti/github-workflows/commit/dae47a32e3b50b9fadd05a1708b094c9b249ec85))
* update status of label sync workflow issue to done ([295fe40](https://github.com/KevinDeBenedetti/github-workflows/commit/295fe40353a7104445aa60813d7f681bae79fb94))
* update status of TODO item to in-progress ([b7ce60d](https://github.com/KevinDeBenedetti/github-workflows/commit/b7ce60deab39fe3f85612a54dca6fccb246baf44))
* update test command to support 'bun' package manager in CI workflow ([33a7f9a](https://github.com/KevinDeBenedetti/github-workflows/commit/33a7f9a54e431acdcc78644f0e15b984d703f8d4))
* update upload-artifact action to version 7 in CI workflow ([bfefdb5](https://github.com/KevinDeBenedetti/github-workflows/commit/bfefdb5cea417391cc0a0939d5f8e550dceb3270))
* use npm for global Vercel CLI install ([924a54e](https://github.com/KevinDeBenedetti/github-workflows/commit/924a54e3f94a19212c31fc6953cd07841b3fea4f))
