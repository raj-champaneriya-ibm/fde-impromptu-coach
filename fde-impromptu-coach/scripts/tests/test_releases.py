"""Behaviour tests for releases: the version, the release notes and the bundle.

The scenarios are in tests/features/releases.feature. Each scenario has exactly one
test here, named after it and written Given / When / Then.
test_every_scenario_has_one_test_and_back fails if a scenario has no test or a
test has no scenario.

These tests need CHANGELOG.md and AGENTS.md, so they skip in the copy that install.sh
deploys to ~/FDE-Impromptu/src. The bundle test also needs git history, so it skips in
an unpacked release. Run from the skill folder:

    python3 -m unittest discover -s scripts/tests -p test_releases.py -v
"""
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
FEATURE = TESTS / "features" / "releases.feature"
REPO = TESTS.parents[2]               # the clone's root
IN_CLONE = (REPO / "AGENTS.md").is_file() and (REPO / "CHANGELOG.md").is_file()

sys.path.insert(0, str(TESTS.parent / "tools"))
import release  # noqa: E402

CHANGELOG = """# Changelog

## v10.1.0, 2027-01-09: a new practice

- Newest change.

## 2027-01-05: a fix

- Second change.

## 2027-01-02: another fix

- First change.

## v10.0.0, 2026-12-24: releases

- Older release.
"""


def scenarios() -> list:
    return re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


@unittest.skipUnless(IN_CLONE, "needs a clone of the repo (the deployed copy has no CHANGELOG.md or AGENTS.md)")
class ReleasesFeature(unittest.TestCase):
    def test_the_code_and_the_changelog_give_the_same_version(self):
        # Given the version in fdecoach/__init__.py
        version = release.code_version()
        # When the newest version heading in CHANGELOG.md is read
        problems = release.check(version, release.CHANGELOG.read_text(encoding="utf-8"))
        # Then both give the same version
        self.assertEqual(problems, [])

    def test_a_tag_that_would_publish_the_wrong_release_is_refused(self):
        # Given code and a changelog at version 10.1.0
        unreleased = CHANGELOG.replace("## v10.1.0", "## 2027-01-10: not in the notes\n\n- Late.\n\n## v10.1.0")
        for tag, changelog, reason in (
                # When a tag has another version or format, or a change is above the version heading
                ("v10.2.0", CHANGELOG, "the code is at 10.1.0"),
                ("10.1.0", CHANGELOG, "not a version tag"),
                ("v10.1", CHANGELOG, "not a version tag"),
                ("v10.1.0-rc.1", CHANGELOG, "not a version tag"),
                ("v10.1.0", unreleased, "2027-01-10: not in the notes")):
            with self.subTest(tag=tag, reason=reason):
                # Then the check fails and says why
                self.assertIn(reason, "\n".join(release.check("10.1.0", changelog, tag)))
        # And the tag v10.1.0 passes
        self.assertEqual(release.check("10.1.0", CHANGELOG, "v10.1.0"), [])

    def test_release_notes_hold_every_change_since_the_last_version(self):
        # Given a changelog with a version heading, two dated changes and an older version
        # When the notes for the version are read
        notes = release.notes("10.1.0", CHANGELOG)
        # Then they start at its heading and include both dated changes
        self.assertTrue(notes.startswith("## v10.1.0, 2027-01-09: a new practice\n"), notes)
        for change in ("Newest change.", "Second change.", "First change."):
            self.assertIn(change, notes)
        # And they stop before the older version
        self.assertNotIn("v10.0.0", notes)

    @unittest.skipUnless((REPO / ".git").exists(), "needs git history (an unpacked release has none)")
    def test_the_skills_link_from_an_unpacked_bundle(self):
        with tempfile.TemporaryDirectory(prefix="fdecoach-release-") as tmp:
            box = Path(tmp).resolve()
            # Given a bundle built from the last commit
            bundle = release.build(box / "dist")
            # When it is checked against SHA256SUMS, unpacked and linked with its own link_skills.sh
            digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
            self.assertEqual((box / "dist" / "SHA256SUMS").read_text(encoding="utf-8"),
                             f"{digest}  {bundle.name}\n")
            with tarfile.open(bundle) as tar:
                tar.extractall(box)
            unpacked = box / bundle.name[:-len(".tar.gz")]
            env = dict(os.environ, CLAUDE_SKILLS_DIR=str(box / "claude"), COPILOT_SKILLS_DIR=str(box / "copilot"))
            link = subprocess.run(["bash", str(unpacked / "fde-impromptu-coach" / "link_skills.sh")],
                                  env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            self.assertEqual(link.returncode, 0, link.stdout)
            # Then every skill points into the unpacked folder
            skills = {p.parent.resolve() for p in unpacked.glob("skills/*/SKILL.md")}
            skills |= {unpacked / "fde-impromptu-coach", unpacked / "fde-learn"}
            for folder in ("claude", "copilot"):
                self.assertEqual({p.resolve() for p in (box / folder).iterdir()}, skills)

    def test_every_scenario_has_one_test_and_back(self):
        wanted = {scenario_test_name(s) for s in scenarios()} | {"test_every_scenario_has_one_test_and_back"}
        have = {n for n in dir(self) if n.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
