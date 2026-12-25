#!/usr/bin/env python3
"""Check a version, print its release notes and build the bundle that a release publishes.

    python3 scripts/tools/release.py check                  # the code and the changelog give the same version
    python3 scripts/tools/release.py check --tag v10.0.0    # and that tag may publish it
    python3 scripts/tools/release.py notes                  # the changelog from this version down to the one before
    python3 scripts/tools/release.py build --out dist       # fde-impromptu-coach-<version>.tar.gz and SHA256SUMS

.github/workflows/release.yml runs all three. `build` packs the last commit, so changes that are not committed and
files that git ignores never reach a bundle. It needs git and nothing else.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

REPO = Path(__file__).resolve().parents[3]
VERSION_FILE = "fde-impromptu-coach/scripts/fdecoach/__init__.py"
CHANGELOG = REPO / "CHANGELOG.md"
TAG = re.compile(r"v\d+\.\d+\.\d+")
# "## v10.0.0, 2026-12-24: title", and "## v9, 2026-11-04: title" from before there were releases
VERSION_HEADING = re.compile(r"^## v(\d+(?:\.\d+\.\d+)?),.*$", re.MULTILINE)


def _git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=REPO, check=True, stdout=subprocess.PIPE).stdout


def _parse_version(source: str) -> str:
    found = re.search(r'^__version__ = "([^"]+)"$', source, re.MULTILINE)
    if not found:
        raise ValueError(f"{VERSION_FILE} has no __version__")
    return found.group(1)


def code_version() -> str:
    return _parse_version((REPO / VERSION_FILE).read_text(encoding="utf-8"))


def check(version: str, changelog: str, tag: Optional[str] = None) -> List[str]:
    """The reasons not to release this version. With no tag, it only compares the code with the changelog."""
    problems = []
    newest = VERSION_HEADING.search(changelog)
    if not newest or newest.group(1) != version:
        problems.append(f"the code is at {version}, but the newest version in CHANGELOG.md is "
                        f"{newest.group(1) if newest else 'missing'}")
    if tag is None:
        return problems
    if not TAG.fullmatch(tag):
        problems.append(f"{tag} is not a version tag such as v{version}")
    elif tag != f"v{version}":
        problems.append(f"the tag is {tag}, but the code is at {version}")
    first = re.search(r"^## (.+)$", changelog, re.MULTILINE)
    if newest and first and first.start() != newest.start():
        problems.append(f"\"{first.group(1)}\" is above the v{newest.group(1)} heading in CHANGELOG.md, "
                        "so the release notes would leave it out")
    return problems


def notes(version: str, changelog: str) -> str:
    """The changelog from this version's heading down to the next version heading."""
    headings = list(VERSION_HEADING.finditer(changelog))
    for i, heading in enumerate(headings):
        if heading.group(1) == version:
            end = headings[i + 1].start() if i + 1 < len(headings) else len(changelog)
            return changelog[heading.start():end].strip() + "\n"
    raise ValueError(f"CHANGELOG.md has no heading for v{version}")


def build(out: Path) -> Path:
    """Pack the last commit into out/fde-impromptu-coach-<version>.tar.gz and write out/SHA256SUMS."""
    version = _parse_version(_git("show", f"HEAD:{VERSION_FILE}").decode("utf-8"))
    name = f"fde-impromptu-coach-{version}"
    out.mkdir(parents=True, exist_ok=True)
    bundle = out / f"{name}.tar.gz"
    bundle.write_bytes(gzip.compress(_git("archive", "--format=tar", f"--prefix={name}/", "HEAD"), mtime=0))
    digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
    (out / "SHA256SUMS").write_text(f"{digest}  {bundle.name}\n", encoding="utf-8")
    return bundle


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="exit 1 if this version must not be released").add_argument("--tag")
    sub.add_parser("notes", help="print the release notes for the version in the code")
    sub.add_parser("build", help="build the bundle and SHA256SUMS").add_argument(
        "--out", type=Path, default=REPO / "dist")
    args = ap.parse_args(argv)
    if args.command == "build":
        print(build(args.out))
        return 0
    version, changelog = code_version(), CHANGELOG.read_text(encoding="utf-8")
    if args.command == "notes":
        print(notes(version, changelog), end="")
        return 0
    problems = check(version, changelog, args.tag)
    for problem in problems:
        print(f"release: {problem}", file=sys.stderr)
    if not problems:
        print(version)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
