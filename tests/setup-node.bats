#!/usr/bin/env bats
# Tests for .github/actions/setup-node/resolve.sh, on throwaway project trees.

SCRIPT="$BATS_TEST_DIRNAME/../.github/actions/setup-node/resolve.sh"

setup() {
  cd "$BATS_TEST_TMPDIR"
  mkdir -p apps/web
  unset DIR INPUT_PM INPUT_PNPM_VERSION INPUT_BUN_VERSION INPUT_FRAMEWORK INPUT_TEST_ARGS
  export GITHUB_OUTPUT="$BATS_TEST_TMPDIR/out"
  : > "$GITHUB_OUTPUT"
}

# output_of KEY: the value the last run wrote for KEY.
output_of() { sed -n "s/^$1=//p" "$GITHUB_OUTPUT"; }

@test "no lockfile: pnpm, with its pinned version and commands" {
  run bash "$SCRIPT"
  [ "$status" -eq 0 ]
  [ "$(output_of pm)" = pnpm ]
  [[ "$(output_of pnpm-version)" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
  [ "$(output_of lockfile)" = pnpm-lock.yaml ]
  [ "$(output_of run-command)" = pnpm ]
  [ "$(output_of audit-command)" = "pnpm audit --audit-level=high" ]
}

@test "the lockfile picks the package manager and its commands" {
  touch bun.lock
  run bash "$SCRIPT"
  [ "$(output_of pm)" = bun ]
  [ "$(output_of lockfile)" = bun.lock ]
  [ "$(output_of run-command)" = "bun run" ]
  [ "$(output_of audit-command)" = "bun audit --audit-level=high" ]
  rm bun.lock && touch package-lock.json && : > "$GITHUB_OUTPUT"
  run bash "$SCRIPT"
  [ "$(output_of pm)" = npm ]
  [ "$(output_of run-command)" = "npm run" ]
  [ "$(output_of npm-lockfile)" = ./package-lock.json ]
  [ "$(output_of lockfile)" = package-lock.json ]
}

@test "a workspace member uses the root lockfile, its own first" {
  touch pnpm-lock.yaml
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of pm)" = pnpm ]
  [ "$(output_of lockfile)" = pnpm-lock.yaml ]
  touch apps/web/bun.lockb && : > "$GITHUB_OUTPUT"
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of pm)" = bun ]
  [ "$(output_of lockfile)" = apps/web/bun.lockb ]
}

@test "npm runs its install from the lockfile's directory" {
  touch package-lock.json
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of pm)" = npm ]
  [ "$(output_of npm-dir)" = . ]
  [ "$(output_of npm-lockfile)" = ./package-lock.json ]
}

@test "a forced package manager wins over the lockfile; npm without a lockfile fails" {
  touch bun.lock
  INPUT_PM=pnpm run bash "$SCRIPT"
  [ "$(output_of pm)" = pnpm ]
  rm bun.lock
  INPUT_PM=npm run bash "$SCRIPT"
  [ "$status" -eq 1 ]
  [[ "$output" == *"::error::package-manager npm needs a package-lock.json"* ]]
  INPUT_PM=yarn run bash "$SCRIPT"
  [ "$status" -eq 1 ]
  [[ "$output" == *"::error::unsupported package-manager 'yarn'"* ]]
}

@test "pnpm version: the input, else packageManager, else the pinned release" {
  INPUT_PNPM_VERSION=9.1.0 run bash "$SCRIPT"
  [ "$(output_of pnpm-version)" = 9.1.0 ]
  printf '{"packageManager": "pnpm@10.2.0"}\n' > apps/web/package.json
  : > "$GITHUB_OUTPUT"
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of pnpm-version)" = "" ]
  [ "$(output_of package-json)" = apps/web/package.json ]
}

@test "bun version: the input, else packageManager, else the pinned release" {
  touch bun.lock
  INPUT_BUN_VERSION=1.3.0 run bash "$SCRIPT"
  [ "$(output_of bun-version)" = 1.3.0 ]
  printf '{"packageManager": "bun@1.4.4"}\n' > package.json && : > "$GITHUB_OUTPUT"
  run bash "$SCRIPT"
  [ "$(output_of bun-version)" = 1.4.4 ]
  # The working directory's package.json first, as for pnpm.
  printf '{"packageManager": "bun@1.4.5"}\n' > apps/web/package.json && : > "$GITHUB_OUTPUT"
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of bun-version)" = 1.4.5 ]
  rm package.json apps/web/package.json && : > "$GITHUB_OUTPUT"
  run bash "$SCRIPT"
  [[ "$(output_of bun-version)" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
}

@test "framework: detected from the config files, or forced" {
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of framework)" = vite ]
  [ "$(output_of build-output)" = dist ]
  touch apps/web/next.config.mjs && : > "$GITHUB_OUTPUT"
  DIR=apps/web run bash "$SCRIPT"
  [ "$(output_of framework)" = next ]
  [ "$(output_of build-output)" = .next ]
  : > "$GITHUB_OUTPUT"
  DIR=apps/web INPUT_FRAMEWORK=nuxt run bash "$SCRIPT"
  [ "$(output_of framework)" = nuxt ]
  [ "$(output_of build-output)" = .output ]
  DIR=apps/web INPUT_FRAMEWORK=astro run bash "$SCRIPT"
  [ "$status" -eq 1 ]
  [[ "$output" == *"::error::unsupported framework 'astro'"* ]]
}

@test "framework: every extension of next.config.* and nuxt.config.* is detected" {
  for ext in js mjs cjs ts mts; do
    rm -f apps/web/next.config.* apps/web/nuxt.config.*
    touch "apps/web/next.config.$ext" && : > "$GITHUB_OUTPUT"
    DIR=apps/web run bash "$SCRIPT"
    [ "$(output_of framework)" = next ]
    rm "apps/web/next.config.$ext"
    touch "apps/web/nuxt.config.$ext" && : > "$GITHUB_OUTPUT"
    DIR=apps/web run bash "$SCRIPT"
    [ "$(output_of framework)" = nuxt ]
    [ "$(output_of build-output)" = .output ]
  done
}

@test "the test command follows the package manager; bun gets the kebab-case flag" {
  INPUT_TEST_ARGS='--passWithNoTests --run' run bash "$SCRIPT"
  [ "$status" -eq 0 ]
  [ "$(output_of test-command)" = "pnpm test --passWithNoTests --run" ]
  touch package-lock.json && : > "$GITHUB_OUTPUT"
  INPUT_TEST_ARGS='--passWithNoTests' run bash "$SCRIPT"
  [ "$(output_of test-command)" = "npm test -- --passWithNoTests" ]
  rm package-lock.json && touch bun.lock && : > "$GITHUB_OUTPUT"
  INPUT_TEST_ARGS='--passWithNoTests --coverage' run bash "$SCRIPT"
  [ "$(output_of test-command)" = "bun run test --pass-with-no-tests --coverage" ]
}

@test "no test arguments: the bare test command" {
  run bash "$SCRIPT"
  [ "$(output_of test-command)" = "pnpm test" ]
  touch package-lock.json && : > "$GITHUB_OUTPUT"
  run bash "$SCRIPT"
  [ "$(output_of test-command)" = "npm test --" ]
}

@test "test arguments are split on any whitespace, on one output line, never glob-expanded" {
  touch a.test.js b.test.js
  INPUT_TEST_ARGS=$'*.test.js\n  --ci' run bash "$SCRIPT"
  [ "$status" -eq 0 ]
  [ "$(output_of test-command)" = "pnpm test *.test.js --ci" ]
  # Every line of GITHUB_OUTPUT is a key=value line: the newline did not leak.
  [ "$(grep -c . "$GITHUB_OUTPUT")" -eq "$(grep -c '^[a-z-]*=' "$GITHUB_OUTPUT")" ]
}
