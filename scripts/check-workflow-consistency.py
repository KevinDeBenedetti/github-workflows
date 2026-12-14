#!/usr/bin/env python3
"""Consistency checks for the reusable workflows of this repository.

1. A workflow references this repo's composite actions with the
   self-repository syntax (`uses: $/.github/actions/<name>`), which GitHub
   resolves to the commit the workflow itself runs from — so a caller pinned
   to a release runs that release's actions, with no pin to bump. A remote
   self-reference (`KevinDeBenedetti/github-workflows/.github/actions/…@ref`)
   is an error: it would have to be bumped in .github/workflows/ on every
   release, which the release job's GITHUB_TOKEN can never push.

2. Every reference to this repo's workflows or actions from an example or a
   usage snippet of the docs (README.md, docs/**/*.md), both copied into other
   repositories, must be pinned to the current release
   (`@v<manifest version>`), carry the `# x-release-please-version` marker, and
   live in a file listed in the release-please `extra-files` — otherwise
   release-please stops bumping it and callers copy a snippet that tracks the
   mutable `main`.

3. Catalogs (full run only): every reusable workflow (`workflow_call`) has its
   page in docs/workflows/ and a row in the workflow tables of README.md and
   docs/getting-started.md; every composite action has its page in
   docs/actions/ and a row in the actions table of docs/getting-started.md.
   Nothing else reminds a contributor of these files.

4. The `with:` keys a workflow or a composite action passes to one of this
   repo's actions (`uses: $/.github/actions/<name>` or `./.github/actions/…`)
   must be inputs that action declares. actionlint does not read `$/` yet, and
   GitHub only warns about an unknown input at run time.

5. ci-docker.yml and cd-docker.yml build an image with the same steps, written
   twice. Since this repository's CI only runs ci-docker.yml, every step of
   its build job must be in cd-docker.yml's, in the same order, with the same
   `uses`, `if` and `with` — except the keys of DOCKER_DIVERGENT, where a
   build that pushes has to differ. A change to cd-docker.yml's build wiring
   then fails here until ci-docker.yml, which CI runs, carries it too.
   `cache-from` and `cache-to` are among those keys, but the GitHub Actions
   cache scope they name must be the same in both files: ci-docker.yml reads
   the layers cd-docker.yml wrote, and a scope changed on one side only makes
   every pull request build start cold, with nothing failing.

6. A reusable workflow gets at most the permissions its caller grants, and
   GitHub refuses the run at startup when one of its jobs requests more. Each
   job of an example or of a workflow of this repo that calls one of this
   repo's workflows (remotely, or locally as `./.github/workflows/<name>`) must
   grant (in its own `permissions:`, or else the file's top-level block) every
   scope the callee's jobs request, at least at the level requested. A call
   job with no block at all fails too: the caller's repository default would
   decide.

Usage: check-workflow-consistency.py [files...]   (no args → all workflows)
Run from the repository root.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

WORKFLOWS = Path(".github/workflows")
ACTIONS = Path(".github/actions")
EXAMPLES = Path("examples")
DOCS = Path("docs")
README = Path("README.md")
GETTING_STARTED = Path("docs/getting-started.md")
LOCAL_ACTION = re.compile(r"^(?:\$|\.)/\.github/actions/(?P<name>[\w-]+)$")
RELEASE_CONFIG = Path(".github/release/release-please-config.json")
MANIFEST = Path(".github/release/.release-please-manifest.json")
ACTION_REF = re.compile(
    r"uses:\s*KevinDeBenedetti/github-workflows/\.github/actions/[\w-]+@(?P<ref>\S+)(?P<rest>.*)$"
)
# Examples and docs snippets are copied into other repos: their workflow refs
# are pinned too.
EXAMPLE_REF = re.compile(
    r"uses:\s*KevinDeBenedetti/github-workflows/\.github/(?:actions|workflows)/[\w.-]+@(?P<ref>\S+)(?P<rest>.*)$"
)

CI_DOCKER = WORKFLOWS / "ci-docker.yml"
CD_DOCKER = WORKFLOWS / "cd-docker.yml"
# (job of ci-docker.yml, job of cd-docker.yml) whose steps are compared.
DOCKER_JOBS = ("build", "docker")
# A step of ci-docker.yml named differently in cd-docker.yml.
DOCKER_STEP_NAMES = {"Build": "Build and push"}
# `with:` keys that differ on purpose, by ci-docker.yml step name: cd-docker.yml
# pushes (registry, version tags, attestations) and can keep its cache in GHCR.
DOCKER_DIVERGENT = {
    "Image tags": {"version", "tag-latest", "registry"},
    "Build for the scan": {"cache-from"},
    "Build": {"push", "provenance", "sbom", "cache-from", "cache-to"},
}
# The gha cache of a `cache-from` / `cache-to` value: written as a literal
# (`type=gha,mode=max,scope=${{ inputs.context }}`) or as the template of a
# format() call (`format('type=gha,scope={0}', inputs.context)`), its options
# in any order.
GHA_FORMAT = re.compile(r"format\('(?P<entry>type=gha[^']*)'(?P<args>(?:\s*,\s*[\w.-]+)*)\s*\)")
GHA_LITERAL = re.compile(r"type=gha(?:,(?:\$\{\{.*?\}\}|[^,'\s])*)*")
# One option of a cache entry: an expression may hold a comma.
CACHE_OPTION = re.compile(r"(?:\$\{\{.*?\}\}|[^,'\s])+")
# A job that calls one of this repo's reusable workflows: remotely (examples)
# or locally (this repo's own orchestrators, such as ci-cd.yml).
WORKFLOW_CALL = re.compile(
    r"^(?:KevinDeBenedetti/github-workflows/\.github/workflows/(?P<name>[\w.-]+)@"
    r"|\./\.github/workflows/(?P<local>[\w.-]+)$)"
)
LEVELS = {"none": 0, "read": 1, "write": 2}
LEVEL_NAMES = {v: k for k, v in LEVELS.items()}
# Stands for BuildKit's default scope, used when the entry names none.
DEFAULT_SCOPE = ""


def triggers(doc: dict) -> dict:
    # PyYAML (YAML 1.1) parses the bare key `on` as the boolean True.
    return doc.get("on", doc.get(True)) or {}


def check_action_refs(
    path: Path, version: str, extra_files: set[str], pattern: re.Pattern = ACTION_REF
) -> list[str]:
    errors = []
    for lineno, line in enumerate(path.read_text().splitlines(), 1):
        m = pattern.search(line)
        if not m:
            continue
        where = f"{path}:{lineno}"
        if m.group("ref") != f"v{version}":
            errors.append(f"{where}: internal reference pinned to @{m.group('ref')}, expected @v{version}")
        if "x-release-please-version" not in m.group("rest"):
            errors.append(f"{where}: missing '# x-release-please-version' marker")
        if path.as_posix() not in extra_files:
            errors.append(f"{where}: {path} is not listed in extra-files of {RELEASE_CONFIG}")
    return errors


def check_self_refs(path: Path) -> list[str]:
    errors = []
    for lineno, line in enumerate(path.read_text().splitlines(), 1):
        m = ACTION_REF.search(line)
        if m:
            name = line.split("/.github/actions/", 1)[1].split("@", 1)[0]
            errors.append(
                f"{path}:{lineno}: remote self-reference — use `uses: $/.github/actions/{name}`"
            )
    return errors


def is_reusable(doc: dict) -> bool:
    on = triggers(doc)
    return isinstance(on, dict) and "workflow_call" in on


def table_rows(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line for line in path.read_text().splitlines() if line.startswith("|")]


def check_catalogs(reusable: list[Path], actions: list[str]) -> list[str]:
    errors = []
    readme, started = table_rows(README), table_rows(GETTING_STARTED)
    for path in reusable:
        page = Path("docs/workflows") / f"{path.stem}.md"
        if not page.exists():
            errors.append(f"{path}: no documentation page {page}")
        for catalog, rows in ((README, readme), (GETTING_STARTED, started)):
            if not any(f"`{path.name}`" in row for row in rows):
                errors.append(f"{path}: no row for `{path.name}` in the workflow table of {catalog}")
    for name in actions:
        page = Path("docs/actions") / f"{name}.md"
        if not page.exists():
            errors.append(f"{ACTIONS / name}: no documentation page {page}")
        if not any(f"(actions/{name}.md)" in row for row in started):
            errors.append(f"{ACTIONS / name}: no row linking actions/{name}.md in the actions table of {GETTING_STARTED}")
    return errors


def action_inputs(name: str) -> set[str] | None:
    for filename in ("action.yml", "action.yaml"):
        path = ACTIONS / name / filename
        if path.exists():
            return set((yaml.safe_load(path.read_text()) or {}).get("inputs") or {})
    return None


def steps_of(doc: dict) -> list[dict]:
    """The steps of a workflow's jobs, or of a composite action."""
    steps = list((doc.get("runs") or {}).get("steps") or [])
    for job in (doc.get("jobs") or {}).values():
        steps += (job or {}).get("steps") or []
    return [s for s in steps if isinstance(s, dict)]


def check_with_keys(path: Path, doc: dict) -> list[str]:
    errors = []
    for step in steps_of(doc):
        m = LOCAL_ACTION.match(str(step.get("uses", "")))
        if not m:
            continue
        declared = action_inputs(m.group("name"))
        if declared is None:
            errors.append(f"{path}: `uses: {step['uses']}` — no such action in {ACTIONS}")
            continue
        for key in sorted(set(step.get("with") or {}) - declared):
            errors.append(f"{path}: `{key}` is not an input of the {m.group('name')} action")
    return errors


def job_steps(path: Path, job: str) -> dict[str, dict]:
    doc = yaml.safe_load(path.read_text()) or {}
    steps = ((doc.get("jobs") or {}).get(job) or {}).get("steps") or []
    return {s["name"]: s for s in steps if isinstance(s, dict) and "name" in s}


def option_scope(entry: str) -> str:
    """The value of the scope= option of one gha cache entry, DEFAULT_SCOPE without one."""
    for option in CACHE_OPTION.findall(entry):
        if option.startswith("scope="):
            return option[len("scope="):]
    return DEFAULT_SCOPE


def gha_scope(value: object) -> str | None:
    """The scope of the gha cache in a cache-from / cache-to value, with every
    expression written `{inputs.x}`; None when the value names no gha cache.
    Raises ValueError for a format() placeholder with no argument."""
    text = str(value or "")
    m = GHA_FORMAT.search(text)
    if m:
        args = [a.strip() for a in m.group("args").split(",")[1:]]

        def argument(n: re.Match) -> str:
            index = int(n.group(1))
            if index >= len(args):
                raise ValueError(f"format() has no argument for {{{index}}}")
            return "{%s}" % args[index]

        return re.sub(r"\{(\d+)\}", argument, option_scope(m.group("entry")))
    m = GHA_LITERAL.search(text)
    if m:
        return re.sub(r"\$\{\{\s*(.*?)\s*\}\}", r"{\1}", option_scope(m.group(0)))
    return None


def check_docker_steps() -> list[str]:
    errors = []
    ci, cd = job_steps(CI_DOCKER, DOCKER_JOBS[0]), job_steps(CD_DOCKER, DOCKER_JOBS[1])
    order = list(cd)
    last = -1
    for name, step in ci.items():
        cd_name = DOCKER_STEP_NAMES.get(name, name)
        if cd_name not in cd:
            errors.append(f"{CD_DOCKER}: no step '{cd_name}', which {CI_DOCKER} runs as '{name}'")
            continue
        other = cd[cd_name]
        where = f"{CD_DOCKER}: step '{cd_name}'"
        same_as = f"'{name}' in {CI_DOCKER}"
        if order.index(cd_name) < last:
            errors.append(f"{where} does not come in the same order as {same_as}")
        last = max(last, order.index(cd_name))
        for key in ("uses", "if"):
            if step.get(key) != other.get(key):
                errors.append(f"{where} has a different `{key}` from {same_as}")
        ci_with, cd_with = step.get("with") or {}, other.get("with") or {}
        for key in sorted((set(ci_with) | set(cd_with)) - DOCKER_DIVERGENT.get(name, set())):
            if ci_with.get(key) != cd_with.get(key):
                errors.append(f"{where} passes `{key}` differently from {same_as}")
        for key in ("cache-from", "cache-to"):
            try:
                ci_scope, cd_scope = gha_scope(ci_with.get(key)), gha_scope(cd_with.get(key))
            except ValueError as e:
                errors.append(f"{where} or {same_as}: cannot read the gha cache scope in `{key}`: {e}")
                continue
            if ci_scope != cd_scope:
                shown = [
                    "none" if scope is None else "the default scope" if scope == DEFAULT_SCOPE else f"'{scope}'"
                    for scope in (cd_scope, ci_scope)
                ]
                errors.append(f"{where} has the gha cache scope {shown[0]} in `{key}`, {shown[1]} in {same_as}")
    return errors


def permission_levels(block: object) -> dict[str, int] | str:
    """A permissions block as {scope: level}; 'read-all' or 'write-all' as is."""
    if isinstance(block, str):
        return block
    return {scope: LEVELS.get(str(level), 0) for scope, level in (block or {}).items()}


def granted(levels: dict[str, int] | str, scope: str) -> int:
    """The level a caller's grant gives SCOPE."""
    if levels == "write-all":
        return LEVELS["write"]
    if levels == "read-all":
        return LEVELS["read"]
    return levels.get(scope, 0) if isinstance(levels, dict) else 0


def requested_permissions(callee: dict) -> dict[str, int]:
    """The union of what the callee's jobs request: a job's own block, or the
    callee's top-level one for a job without."""
    top = callee.get("permissions")
    wanted: dict[str, int] = {}
    for job in (callee.get("jobs") or {}).values():
        block = (job or {}).get("permissions", top)
        if block is None:
            continue
        levels = permission_levels(block)
        if isinstance(levels, str):
            levels = {"*": LEVELS["write" if levels == "write-all" else "read"]}
        for scope, level in levels.items():
            wanted[scope] = max(wanted.get(scope, 0), level)
    return wanted


def check_call_permissions(path: Path, doc: dict) -> list[str]:
    errors = []
    for name, job in (doc.get("jobs") or {}).items():
        m = WORKFLOW_CALL.match(str((job or {}).get("uses", "")))
        if not m:
            continue
        callee = m.group("name") or m.group("local")
        callee_path = WORKFLOWS / callee
        if not callee_path.exists():
            errors.append(f"{path}: job '{name}' calls {callee}, no such workflow in {WORKFLOWS}")
            continue
        block = job.get("permissions", doc.get("permissions"))
        if block is None:
            errors.append(
                f"{path}: job '{name}' grants no permissions block, so the repository default caps {callee}"
            )
            continue
        grant = permission_levels(block)
        wanted = requested_permissions(yaml.safe_load(callee_path.read_text()) or {})
        for scope, level in sorted(wanted.items()):
            if level and granted(grant, scope) < level:
                shown = "every scope" if scope == "*" else scope
                errors.append(f"{path}: job '{name}' does not grant {shown}: {LEVEL_NAMES[level]}, which {callee} requests")
    return errors


# Helpers an action sources from its own folder, the same file in each folder
# that needs it: an action cannot read another action's folder.
SHARED_HELPERS = ("github-api.sh",)


def check_shared_copies() -> list[str]:
    errors = []
    for name in SHARED_HELPERS:
        copies = sorted(ACTIONS.glob(f"*/{name}"))
        for copy in copies[1:]:
            if copy.read_bytes() != copies[0].read_bytes():
                errors.append(f"{copy} differs from {copies[0]}: copy one over the other")
    return errors


def main(argv: list[str]) -> int:
    files = [Path(a) for a in argv] if argv else sorted(WORKFLOWS.glob("*.y*ml"))
    files = [f for f in files if f.parent == WORKFLOWS and f.suffix in (".yml", ".yaml")]
    examples = sorted(EXAMPLES.glob("*.y*ml")) if not argv else [
        Path(a) for a in argv if Path(a).parent == EXAMPLES and Path(a).suffix in (".yml", ".yaml")
    ]

    docs = [README, *sorted(DOCS.rglob("*.md"))] if not argv else [
        Path(a) for a in argv if Path(a).suffix == ".md" and (Path(a) == README or DOCS in Path(a).parents)
    ]
    docs = [d for d in docs if d.exists()]

    version = json.loads(MANIFEST.read_text())["."]
    config = json.loads(RELEASE_CONFIG.read_text())
    extra_files = {
        e["path"] if isinstance(e, dict) else e
        for e in config["packages"]["."].get("extra-files", [])
    }

    errors: list[str] = []
    reusable = []
    for path in files:
        doc = yaml.safe_load(path.read_text()) or {}
        errors += check_self_refs(path)
        errors += check_with_keys(path, doc)
        errors += check_call_permissions(path, doc)
        if is_reusable(doc):
            reusable.append(path)
    if not argv:
        actions = sorted(p.parent.name for p in ACTIONS.glob("*/action.y*ml"))
        for name in actions:
            action_file = next((ACTIONS / name).glob("action.y*ml"))
            errors += check_with_keys(action_file, yaml.safe_load(action_file.read_text()) or {})
        errors += check_catalogs(reusable, actions)
    if CI_DOCKER.exists() and CD_DOCKER.exists() and {CI_DOCKER, CD_DOCKER} & set(files):
        errors += check_docker_steps()
    for path in examples:
        errors += check_call_permissions(path, yaml.safe_load(path.read_text()) or {})
    for path in examples + docs:
        errors += check_action_refs(path, version, extra_files, EXAMPLE_REF)
    errors += check_shared_copies()

    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"\n{len(errors)} problem(s) found.")
        return 1
    print(f"✔ {len(files)} workflow(s) and {len(examples)} example(s) consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
