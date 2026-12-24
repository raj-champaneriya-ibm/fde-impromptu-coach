"""Behaviour tests for fitting the practices into the learner's week: the impromptu run on
demand, and a daily practice that names its weekdays (the days filter in practice.py).

The scenarios are in tests/features/capacity.feature. Each scenario has exactly one test
here, named after it and written Given / When / Then. test_every_scenario_has_one_test_and_back
fails if a scenario has no test or a test has no scenario. Every test is a dry run. Run from the
skill folder:

    python3 -m unittest discover -s scripts/tests -p "test_capacity.py" -v
"""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from test_coach import Home  # noqa: E402  (also puts scripts/ on sys.path)

TESTS = Path(__file__).resolve().parent
FEATURE = TESTS / "features" / "capacity.feature"
LEGATO_DAYS = 'legato.days=["Mon","Wed","Fri"]'


def scenarios() -> list:
    return re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


class CapacityFeature(unittest.TestCase):
    def setUp(self):
        self.h = Home(claude=False)

    def tearDown(self):
        self.h.cleanup()

    def state(self, name: str) -> dict:
        path = self.h.dir / "home" / "state" / name
        return json.loads(path.read_text()) if path.exists() else {}

    def alerts(self, prefix: str) -> list:
        store = self.state("dryrun_calendar.json")
        return sorted(k for k, v in store.items() if k.startswith(prefix) and v.get("status") == "confirmed")

    def test_impromptu_runs_on_demand_when_its_daily_run_is_off(self):
        # Given daily_enabled is false
        self.h.run("config", "--set", "daily_enabled=false", now="2026-11-10T05:00:00")
        # When the 05:30 run and the reminder ticks fire
        daily = json.loads(self.h.run("daily", now="2026-11-10T05:30:00").stdout)
        ticks = [self.h.run("remind", now=f"2026-11-10T{t}:05").stdout.strip() for t in ("07:30", "12:30", "22:00")]
        # Then no deck is built and nothing asks to start
        self.assertEqual(daily, {"ok": True, "disabled": True})
        self.assertEqual(self.h.history()["sessions"], {})
        self.assertEqual(ticks, ["on-demand"] * 3)
        # And no missed-practice alert is created
        self.assertEqual(self.alerts("fdecoach2026"), [])
        st = json.loads(self.h.run("status", "--json", now="2026-11-10T12:40:00").stdout)
        self.assertIsNone(st["next_reminder"])
        # And fde-coach session still records today on demand
        self.h.run("session", now="2026-11-10T13:00:00")
        self.assertTrue(self.h.history()["sessions"]["2026-11-10"]["recorded"])

    def test_a_practice_with_days_skips_its_off_days(self):
        # Given legato runs on Monday, Wednesday and Friday
        self.h.run("config", "--set", LEGATO_DAYS, now="2026-11-09T05:00:00")
        # When the legato run fires on a Tuesday
        out = json.loads(self.h.run("legato", "daily", now="2026-11-10T06:00:00", answers="Start now").stdout)
        # Then it builds nothing and asks nothing
        self.assertEqual(out, {"ok": True, "off_day": True})
        self.assertEqual(self.state("legato.json").get("sessions", {}), {})
        # And the calendar alerts cover only legato days
        self.h.run("calendar-sync", now="2026-11-09T09:00:00")
        self.assertEqual(self.alerts("fdelegato"), ["fdelegato20261109", "fdelegato20261111"])

    def test_off_days_never_break_a_practice_day_streak(self):
        # Given legato was recorded on the last four of its days
        self.h.run("config", "--set", LEGATO_DAYS, now="2026-11-01T05:00:00")
        for day in ("2026-11-02", "2026-11-04", "2026-11-06", "2026-11-09"):
            self.h.run("legato", "session", now=f"{day}T06:00:00")
        # When legato status runs on an off day
        st = json.loads(self.h.run("legato", "status", "--json", now="2026-11-10T09:00:00").stdout)
        # Then the current streak is 4 days and nothing is broken
        self.assertEqual((st["streak"]["current"], st["streak"]["best"]), (4, 4))
        self.assertFalse(st["streak"]["broken"])
        self.assertFalse(st["practice_day"])
        # And a missed practice day breaks it
        st = json.loads(self.h.run("legato", "status", "--json", now="2026-11-12T09:00:00").stdout)
        self.assertEqual(st["streak"]["current"], 0)
        self.assertTrue(st["streak"]["broken"])

    def test_every_scenario_has_one_test_and_back(self):
        wanted = {scenario_test_name(s) for s in scenarios()} | {"test_every_scenario_has_one_test_and_back"}
        have = {n for n in dir(self) if n.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
