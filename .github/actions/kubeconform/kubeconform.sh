#!/usr/bin/env bash
# Validate Kubernetes manifests with kubeconform, strictly: the files under
# PATHS, plus what the listed Helm charts and kustomizations render to, so the
# schemas are checked on what is actually applied.
#
# With DEPRECATED_API_VERSION, a second pass reads the same manifests against
# that Kubernetes version's schemas: a resource of a built-in API group with
# no schema there uses an API that version no longer serves, and fails. A
# resource of any other group (a CRD) without a schema is not reported. A
# resource that version's schema refuses is reported too.
#
# Env: PATHS                    directory of manifests; may be empty when something is rendered
#      EXCLUDE                  regex of file names under PATHS to skip (-ignore-filename-pattern),
#                               may be empty; what is rendered is always validated
#      INCLUDE_CRDS_CATALOG     true also reads schemas from the Datree CRDs-catalog
#      IGNORE_MISSING_SCHEMAS   true skips resources whose schema is not found
#      KUBERNETES_VERSION       version of the schemas (1.33 or 1.33.2); empty is kubeconform's default
#      HELM_CHARTS              one chart per line: its directory, then its values files
#      KUSTOMIZATIONS           one kustomization directory per line
#      DEPRECATED_API_VERSION   target version of the removed-API pass; empty runs none
#      RUNNER_TEMP              where the rendered manifests are written
set -euo pipefail

fail() {
  echo "::error::kubeconform: $*"
  exit 1
}

# version NAME VALUE: sets VERSION to VALUE as X.Y.Z (X.Y gets .0).
version() {
  [[ "$2" =~ ^[0-9]+\.[0-9]+(\.[0-9]+)?$ ]] || fail "$1 must look like 1.33 or 1.33.2 (got '$2')"
  VERSION="$2"
  [ -n "${BASH_REMATCH[1]}" ] || VERSION="$2.0"
}

SCHEMA_VERSION=''
TARGET_VERSION=''
if [ -n "${KUBERNETES_VERSION:-}" ]; then
  version kubernetes-version "$KUBERNETES_VERSION"
  SCHEMA_VERSION="$VERSION"
fi
if [ -n "${DEPRECATED_API_VERSION:-}" ]; then
  version deprecated-api-version "$DEPRECATED_API_VERSION"
  TARGET_VERSION="$VERSION"
fi

# release_name CHART: a Helm release name (a lowercase DNS label, 53 characters
# at most) from the chart's directory name. A chart at `.` takes the name of
# the directory it is in; a name with nothing usable left becomes `chart`.
release_name() {
  local dir name
  dir="$(cd "$1" 2> /dev/null && pwd)" || dir="$1"
  name="$(basename "$dir" | tr '[:upper:]' '[:lower:]' | tr -c 'a-z0-9\n' '-' | tr -s '-')"
  name="${name#-}"
  name="${name:0:53}"
  name="${name%-}"
  echo "${name:-chart}"
}

# Render the charts and the kustomizations, one file each.
RENDERED="${RUNNER_TEMP:-/tmp}/kubeconform-rendered"
rendered=0
n=0
while IFS= read -r line; do
  read -ra parts <<< "$line"
  [ ${#parts[@]} -gt 0 ] || continue
  chart="${parts[0]%/}"
  name="$(release_name "$chart")"
  values=()
  for file in "${parts[@]:1}"; do
    values+=(-f "$file")
  done
  if [ "$rendered" -eq 0 ]; then
    rm -rf "$RENDERED"
    mkdir -p "$RENDERED"
  fi
  rendered=1
  n=$((n + 1))
  helm template "$name" "$chart" ${values[@]+"${values[@]}"} > "$RENDERED/helm-$n-$name.yaml" \
    || fail "helm template failed for $chart"
done <<< "${HELM_CHARTS:-}"
n=0
while IFS= read -r line; do
  read -ra parts <<< "$line"
  [ ${#parts[@]} -gt 0 ] || continue
  dir="${parts[0]%/}"
  if [ "$rendered" -eq 0 ]; then
    rm -rf "$RENDERED"
    mkdir -p "$RENDERED"
  fi
  rendered=1
  n=$((n + 1))
  kustomize build "$dir" > "$RENDERED/kustomize-$n-$(basename "$dir").yaml" \
    || fail "kustomize build failed for $dir"
done <<< "${KUSTOMIZATIONS:-}"
[ -n "${PATHS:-}" ] || [ "$rendered" -eq 1 ] || fail "nothing to validate: no paths, charts or kustomizations"

# Each pass reads the manifests under PATHS with the exclude pattern, then what
# was rendered in a call of its own, without it: the pattern matches the whole
# path, so it could skip a rendered file whatever its name.
FILTER=()
if [ -n "${EXCLUDE:-}" ]; then
  FILTER=(-ignore-filename-pattern "$EXCLUDE")
fi
# each_target COMMAND...: runs COMMAND on PATHS with the filter, then on what
# was rendered without it, and returns the last non-zero exit code. With
# OUTPUT_PREFIX set, call n writes its output to OUTPUT_PREFIX-n.
each_target() {
  local code=0 i=0
  run_on() {
    i=$((i + 1))
    if [ -n "${OUTPUT_PREFIX:-}" ]; then
      "$@" > "$OUTPUT_PREFIX-$i" || code=$?
    else
      "$@" || code=$?
    fi
  }
  if [ -n "${PATHS:-}" ]; then
    run_on "$@" ${FILTER[@]+"${FILTER[@]}"} "$PATHS"
  fi
  if [ "$rendered" -eq 1 ]; then
    run_on "$@" "$RENDERED"
  fi
  return "$code"
}

ARGS=()
if [ -n "$SCHEMA_VERSION" ]; then
  ARGS+=(-kubernetes-version "$SCHEMA_VERSION")
fi
ARGS+=(-strict -summary -schema-location default)
if [ "${INCLUDE_CRDS_CATALOG:-}" = "true" ]; then
  ARGS+=(-schema-location
    "https://raw.githubusercontent.com/datreeio/CRDs-catalog/main/{{.Group}}/{{.ResourceKind}}_{{.ResourceAPIVersion}}.json")
fi
if [ "${IGNORE_MISSING_SCHEMAS:-}" = "true" ]; then
  ARGS+=(-ignore-missing-schemas)
fi

each_target kubeconform "${ARGS[@]}" || exit

[ -n "$TARGET_VERSION" ] || exit 0

# The built-in schemas only: a resource they do not know is skipped, and
# listed as such with -verbose.
REPORT="${RUNNER_TEMP:-/tmp}/kubeconform-removed-apis"
rm -f "$REPORT"-*
OUTPUT_PREFIX="$REPORT" each_target kubeconform -kubernetes-version "$TARGET_VERSION" -schema-location default \
  -ignore-missing-schemas -verbose -output json || status=$?

# kubeconform exits non-zero when a resource does not validate against the
# target version: the report below names it. Without a report it could write,
# its output is all there is to show.
python3 - "$TARGET_VERSION" "${status:-0}" "$REPORT"-* << 'PY'
import json
import sys

target, status, *reports = sys.argv[1:]
resources = []
for report in reports:
    try:
        resources += json.load(open(report)).get("resources") or []
    except ValueError:
        print(open(report).read().strip())
        sys.exit(f"::error::kubeconform: the removed-API pass failed (exit {status}) without a report")
# The API groups Kubernetes itself serves: a CRD lives in any other group.
BUILT_IN = {
    "", "admissionregistration.k8s.io", "apiextensions.k8s.io", "apiregistration.k8s.io",
    "apps", "authentication.k8s.io", "authorization.k8s.io", "autoscaling", "batch",
    "certificates.k8s.io", "coordination.k8s.io", "discovery.k8s.io", "events.k8s.io",
    "extensions", "flowcontrol.apiserver.k8s.io", "networking.k8s.io", "node.k8s.io",
    "policy", "rbac.authorization.k8s.io", "resource.k8s.io", "scheduling.k8s.io",
    "storage.k8s.io",
}
removed = invalid = 0
for resource in resources:
    api = resource.get("version", "")
    if resource.get("status") in ("statusInvalid", "statusError"):
        invalid += 1
        subject = f"{resource.get('kind')} {resource.get('name')} ({api}): " if resource.get("kind") else ""
        print(
            f"::error file={resource.get('filename')},title=Invalid at Kubernetes {target}::"
            f"{subject}{resource.get('msg')}"
        )
        continue
    if resource.get("status") != "statusSkipped" or api.rpartition("/")[0] not in BUILT_IN:
        continue
    removed += 1
    print(
        f"::error file={resource.get('filename')},title=Removed API::"
        f"{resource.get('kind')} {resource.get('name')} uses {api}, which Kubernetes {target} no longer serves"
    )
problems = []
if removed:
    problems.append(f"{removed} resource(s) use an API removed in Kubernetes {target}")
if invalid:
    problems.append(f"{invalid} resource(s) do not validate against Kubernetes {target}")
if problems:
    sys.exit("❌ " + "; ".join(problems))
if status != "0":
    sys.exit(f"::error::kubeconform: the removed-API pass failed (exit {status})")
print(f"✅ No API removed in Kubernetes {target}")
PY
