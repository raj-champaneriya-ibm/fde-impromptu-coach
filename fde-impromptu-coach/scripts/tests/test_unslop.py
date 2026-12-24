"""Behaviour tests for the Unslop pass: text written for the learner is reviewed and
fixed before it is presented.

The scenarios are in tests/features/unslop.feature. Each scenario has exactly one
test here, named after it and written Given / When / Then.
test_every_scenario_has_one_test_and_back fails if a scenario has no test or a
test has no scenario.

Every test is a dry run: call_claude runs tests/fake_claude.py, never the real CLI. The skill-file test reads the repo around the skill, so it runs
from a clone and skips in the copy install.sh deploys to ~/FDE-Impromptu/src.
Run from the skill folder:

    python3 -m unittest discover -s scripts/tests -v
"""
from __future__ import annotations

import os
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import test_coach  # noqa: F401,E402  (also puts scripts/ on sys.path)

from fdecoach import questions as Q  # noqa: E402
from fdecoach.config import REFERENCES_DIR, Paths  # noqa: E402

TESTS = Path(__file__).resolve().parent
FEATURE = TESTS / "features" / "unslop.feature"
REPO = TESTS.parents[1].parent        # the clone's root
IN_CLONE = (REPO / "AGENTS.md").is_file()
UNSLOP = REFERENCES_DIR / "unslop.md"
SKILL_FILES = [REPO / "AGENTS.md", REPO / "fde-impromptu-coach" / "SKILL.md",
               REPO / "fde-learn" / "SKILL.md",
               *(REPO / "skills" / p / "SKILL.md" for p in
                 ("impromptu", "pronunciation", "legato", "stage", "case"))]


def scenarios() -> list:
    return re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


class UnslopFeature(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="fdecoach-unslop-"))
        saved = {k: os.environ.get(k) for k in ("FAKE_CLAUDE_PROMPT_LOG", "FDE_COACH_NO_CLAUDE_DISCOVERY")}

        def _restore(env: dict) -> None:
            for k, v in env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

        self.addCleanup(_restore, saved)
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_the_unslop_rules_live_in_one_file_with_stable_numbered_ids(self):
        # Given the pass file references/unslop.md
        text = UNSLOP.read_text(encoding="utf-8")
        # When a skill or a generation prompt cites it
        numbers = [int(n) for n in re.findall(r"^(\d+)\. ", text, re.MULTILINE)]
        # Then every id is used once, the ids only go up, and a gap marks a removed rule
        self.assertEqual(numbers, sorted(set(numbers)))
        self.assertGreaterEqual(len(numbers), 28)
        self.assertIn("A removed rule leaves a gap", text)
        # And the ids that skills cite still name the same rules
        for rule in ("7. No AI vocabulary", "13. No em dashes", "19. Straight quotes",
                     "26. No abstract metaphor nouns", "32. No metaphor"):
            self.assertRegex(text, rf"(?m)^{re.escape(rule)}")

    def test_every_prompt_that_writes_text_for_the_learner_includes_the_unslop_rules(self):
        # Given a prompt that asks Claude for questions, model answers, a case, a diagram,
        # scorecard feedback or word notes
        log = self.tmp / "prompt.log"
        os.environ["FAKE_CLAUDE_PROMPT_LOG"] = str(log)
        os.environ["FDE_COACH_NO_CLAUDE_DISCOVERY"] = "1"
        cfg = {"claude_path": str(TESTS / "fake_claude.py")}
        base = "You are generating today's impromptu speaking questions. Reply with the JSON object only."
        # When it is sent through call_claude
        Q.call_claude(base, cfg, Paths(root=self.tmp / "home"))
        # Then the prompt has the Unslop rules after the rubric that asked for the text
        sent = log.read_text(encoding="utf-8")
        self.assertIn(base, sent)
        self.assertLess(sent.index(base), sent.index("# Unslop pass"))
        self.assertIn("No AI vocabulary", sent)
        self.assertIn("A removed rule leaves a gap", sent)

    @unittest.skipUnless(IN_CLONE, "needs a clone of the repo (the deployed copy has no skills/ or AGENTS.md)")
    def test_every_skill_runs_the_pass_before_presenting_text(self):
        # Given the seven skills in this repo and the repo's ground rules
        self.assertEqual(len(SKILL_FILES), 8)
        for f in SKILL_FILES:
            # When a skill writes text for the learner
            text = f.read_text(encoding="utf-8")
            # Then its rules say to run the Unslop pass first and cite references/unslop.md
            self.assertIn("**Unslop before presenting.**", text, f)
            self.assertIn("unslop.md", text, f)

    def test_every_scenario_has_one_test_and_back(self):
        wanted = {scenario_test_name(s) for s in scenarios()} | {"test_every_scenario_has_one_test_and_back"}
        have = {n for n in dir(self) if n.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
