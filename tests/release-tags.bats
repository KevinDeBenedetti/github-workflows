#!/usr/bin/env bats
# move-release-aliases.sh against the release tags of
# tests/fixtures/release-tags.tsv, which tests/image-tags.bats reads too: the
# two rules read a tag their own way, and the shared tags keep them in
# agreement on which tags are releases, pre-releases or unusable.

ACTIONS="$BATS_TEST_DIRNAME/../.github/actions"
VECTORS="$BATS_TEST_DIRNAME/fixtures/release-tags.tsv"

# vectors: "TAG KIND" lines, comments left out.
vectors() { grep -v '^#' "$VECTORS"; }

setup() {
  cd "$BATS_TEST_TMPDIR"
  unset GITHUB_OUTPUT
}

@test "the vectors cover the three kinds" {
  for kind in release prerelease invalid; do
    vectors | cut -f2 | grep -qx "$kind"
  done
  # Nothing but the three kinds.
  [ -z "$(vectors | cut -f2 | grep -vxE 'release|prerelease|invalid')" ]
}

@test "move-release-aliases.sh classifies every tag" {
  local tag kind
  while IFS=$'\t' read -r tag kind; do
    : > out
    GITHUB_OUTPUT=out TAG="$tag" CLASSIFY_ONLY=true run bash "$ACTIONS/move-release-aliases/move-release-aliases.sh"
    case "$kind" in
      invalid)
        [ "$status" -eq 1 ] || { echo "accepted $tag"; return 1; }
        [[ "$output" == *"::error::unusable release tag '$tag'"* ]]
        ;;
      release)
        [ "$status" -eq 0 ] || { echo "refused $tag: $output"; return 1; }
        [ "$(cat out)" = prerelease=false ] || { echo "$tag: $(cat out)"; return 1; }
        ;;
      prerelease)
        [ "$status" -eq 0 ] || { echo "refused $tag: $output"; return 1; }
        [ "$(cat out)" = prerelease=true ] || { echo "$tag: $(cat out)"; return 1; }
        ;;
    esac
  done < <(vectors)
}
