#!/usr/bin/env python3
"""List the with: and secrets: keys a release of a repository no longer declares.

    stale-keys.py [--needs] [--version TAG] SOURCE CALLEES FILE...

SOURCE is owner/name. CALLEES is a directory holding the reusable workflows
SOURCE declares at the release, at their own path (CALLEES/.github/workflows/
<file>); a workflow missing there is one the release no longer has. In each
FILE, every job that calls SOURCE/.github/workflows/<file> (with --version,
only the calls pinned to TAG: @TAG, or a commit SHA with a `# TAG` comment)
is checked: each key of its with: and secrets: must be an input or a secret
of the callee's on.workflow_call. A call passing an undeclared key fails at
startup, before any job runs.

One tab-separated line per finding: FILE, line of the uses:, workflow, then
`input NAME`, `secret NAME` or `workflow` with an empty name for a workflow
the release no longer has. With --needs, only the workflows the checked calls
name, once each: the files to put in CALLEES first.

Reads YAML by indentation, without a YAML library (python3 alone): block
mappings, quoted keys, a one-line flow mapping (`with: {a: 1}`, its values
holding no comma, colon or ` #`); a value on deeper lines (block scalars) is
never read as a key. What it cannot read yields no finding, never a false
one. Only key names are compared, so an expression or a matrix value changes
nothing; `secrets: inherit` passes no named secret. Exit status: 0, or 2 on
bad arguments.
"""
from __future__ import annotations

import os
import re
import sys

SOURCE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
KEY = re.compile(r"""(?P<indent>[ ]*)(?P<q>["']?)(?P<key>[^"'#\s:][^"':#]*?)(?P=q)[ \t]*:(?:[ \t]+(?P<value>.*)|[ \t]*)$""")
VERSION = r"v?\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?"


def call_pattern(source: str) -> re.Pattern:
    return re.compile(
        r"^(?P<indent>[ ]*)uses[ \t]*:[ \t]*[\"']?"
        r"(?<![A-Za-z0-9_.-])" + re.escape(source) + r"/(?P<path>\.github/workflows/[A-Za-z0-9._-]+)"
        r"@(?P<ref>[0-9A-Za-z._/-]+)[\"']?"
        r"(?:[ \t]+#[ \t]*(?P<version>" + VERSION + r")(?![0-9A-Za-z.-]))?",
        re.IGNORECASE,
    )


def lines_of(path: str) -> list[str]:
    with open(path, encoding="utf-8", errors="surrogateescape") as f:
        return f.read().splitlines()


def blank(line: str) -> bool:
    stripped = line.strip()
    return not stripped or stripped.startswith("#")


def indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def entry(lines: list[str], i: int):
    """(key, value) of line i when it is a mapping entry, else None."""
    match = KEY.match(lines[i])
    if not match:
        return None
    value = (match["value"] or "").split(" #", 1)[0].strip()
    return match["key"], value


def children(lines: list[str], i: int) -> dict[str, tuple[int, str]]:
    """The keys of the mapping under the key of line i: name -> (line, value)."""
    found: dict[str, tuple[int, str]] = {}
    key_value = entry(lines, i)
    value = key_value[1] if key_value else ""
    if value.startswith("{") and value.endswith("}"):
        # A one-line flow mapping: its keys, a value holding no comma or colon.
        for part in value[1:-1].split(","):
            name = part.split(":", 1)[0].strip().strip("\"'")
            if name:
                found[name] = (i, "")
        return found
    own = indent(lines[i])
    child = None
    for j in range(i + 1, len(lines)):
        if blank(lines[j]):
            continue
        depth = indent(lines[j])
        if depth <= own:
            break
        if child is None:
            child = depth
        if depth == child:
            kv = entry(lines, j)
            if kv:
                found[kv[0]] = (j, kv[1])
    return found


def declared(path: str):
    """(inputs, secrets) of the workflow at path; None when it does not exist."""
    if not os.path.isfile(path):
        return None
    lines = lines_of(path)
    for i, line in enumerate(lines):
        kv = None if blank(line) or indent(line) else entry(lines, i)
        # YAML 1.1 reads a bare `on` key as true.
        if kv and kv[0] in ("on", "true"):
            events = children(lines, i)
            if "workflow_call" not in events:
                return set(), set()
            call = children(lines, events["workflow_call"][0])
            inputs = set(children(lines, call["inputs"][0])) if "inputs" in call else set()
            secrets = set(children(lines, call["secrets"][0])) if "secrets" in call else set()
            return inputs, secrets
    return set(), set()


def job_keys(lines: list[str], i: int) -> dict[str, int]:
    """The line of each sibling key of the uses: at line i (its job's keys)."""
    own = indent(lines[i])
    start = i
    while start > 0 and (blank(lines[start - 1]) or indent(lines[start - 1]) >= own):
        start -= 1
    keys: dict[str, int] = {}
    for j in range(start, len(lines)):
        if blank(lines[j]):
            continue
        if indent(lines[j]) < own:
            if j > i:
                break
            continue
        if indent(lines[j]) == own:
            kv = entry(lines, j)
            if kv:
                keys[kv[0]] = j
    return keys


def calls(source: str, tag: str | None, files: list[str]):
    """Each checked call: (file, lines, line index, workflow path)."""
    pattern = call_pattern(source)
    for path in files:
        lines = lines_of(path)
        for i, line in enumerate(lines):
            match = pattern.match(line)
            if not match:
                continue
            if tag is not None and tag.lstrip("v") not in (
                (match["version"] or "").lstrip("v"),
                match["ref"].lstrip("v"),
            ):
                continue
            yield path, lines, i, match["path"]


def main(argv: list[str]) -> int:
    needs = False
    tag = None
    while argv and argv[0].startswith("--"):
        option = argv.pop(0)
        if option == "--needs":
            needs = True
        elif option == "--version" and argv:
            tag = argv.pop(0)
        else:
            print(__doc__, file=sys.stderr)
            return 2
    if len(argv) < 3:
        print(__doc__, file=sys.stderr)
        return 2
    source, callees, *files = argv
    if not SOURCE.fullmatch(source):
        print(f"error: SOURCE must be owner/name, not '{source}'", file=sys.stderr)
        return 2
    if tag is not None and not re.fullmatch(VERSION, tag):
        print(f"error: TAG must be a release vX.Y.Z, not '{tag}'", file=sys.stderr)
        return 2
    seen: set[str] = set()
    for path, lines, i, workflow in calls(source, tag, files):
        if needs:
            if workflow not in seen:
                seen.add(workflow)
                print(workflow)
            continue
        callee = declared(os.path.join(callees, workflow))
        if callee is None:
            print(f"{path}\t{i + 1}\t{workflow}\tworkflow\t")
            continue
        keys = job_keys(lines, i)
        for kind, section, known in (("input", "with", callee[0]), ("secret", "secrets", callee[1])):
            if section not in keys:
                continue
            given = children(lines, keys[section])
            if section == "secrets" and not given:
                continue  # secrets: inherit
            for name in given:
                if name not in known:
                    print(f"{path}\t{i + 1}\t{workflow}\t{kind}\t{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
