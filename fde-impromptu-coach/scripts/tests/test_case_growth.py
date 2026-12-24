"""Behaviour tests for the Case Drill growth report.

Each scenario in features/case_growth.feature has exactly one test named after it.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import unittest
from pathlib import Path

from test_case import CaseHome, MON, script  # noqa: E402

from fdecoach import case, case_growth, case_score  # noqa: E402

TESTS = Path(__file__).resolve().parent
FEATURE = TESTS / "features" / "case_growth.feature"
BASE = dt.date(2026, 11, 1)
TODAY = "2026-11-21"


def scenarios() -> list:
    return re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


class CaseGrowthFeature(unittest.TestCase):
    def setUp(self):
        self.h = CaseHome(claude=False)

    def tearDown(self):
        self.h.cleanup()

    def claude_home(self):
        self.h.cleanup()
        self.h = CaseHome(claude=True)
        return self.h

    @staticmethod
    def _scores(values):
        if values is None:
            return None
        if isinstance(values, dict):
            return {key: int(values.get(key, 3)) for key in case.DIM_KEYS}
        return dict(zip(case.DIM_KEYS, values))

    def _session(self, date, self_scores=None, coach_scores=None, *, moves=None, listener="CFO",
                 kind="new", fix="Name the decision before the architecture.", fix_dimension="strategy",
                 fix_check=None, human_scores=None, metrics=None, carry_fix="", redo_kind=""):
        mine = self._scores(self_scores)
        coached = self._scores(coach_scores)
        coach = {}
        if coached is not None:
            coach = {
                "scores": coached,
                "fix": fix,
                "fix_dimension": fix_dimension,
                "moves": {key: False for key in case_score.MOVE_KEYS},
            }
            if moves:
                coach["moves"].update(moves)
            if fix_check is not None:
                coach["fix_check"] = fix_check
        row = {
            "date": date,
            "recorded": True,
            "kind": kind,
            "phase": 1,
            "redo_kind": redo_kind,
            "self": {"scores": mine} if mine is not None else {},
            "coach": coach,
            "case": {
                "listener": {"role": listener, "cares": "a visible result this quarter"},
                "company_profile": "alpha beta gamma delta epsilon",
                "situation": "alpha beta gamma delta",
                "data_reality": "theta iota kappa lambda",
                "constraint": "mu nu xi omicron",
                "ask": "pi rho sigma tau",
            },
            "follow_ups": [
                {"seat": "listener", "text": "PRIVATE FOLLOW-UP TEXT listener"},
                {"seat": "skeptic", "text": "PRIVATE FOLLOW-UP TEXT skeptic"},
                {"seat": "people", "text": "PRIVATE FOLLOW-UP TEXT people"},
            ],
            "analysis": {
                "status": "done",
                "metrics": {
                    "freezes": 0,
                    "pressure_filler_delta": None,
                    "follow_up_seconds": [20, 30, 40],
                    "follow_up_ran_over": [False, False, False],
                },
            },
        }
        if carry_fix:
            row["carry_fix"] = carry_fix
        if human_scores:
            row["human_scores"] = [{"scores": self._scores(human_scores), "by": "Mentor", "at": date}]
        if metrics:
            row["analysis"]["metrics"].update(metrics)
        return row

    def _write_sessions(self, sessions, real_interviews=None):
        data = self.h.state()
        data["sessions"].update({row["date"]: row for row in sessions})
        if real_interviews is not None:
            data["real_interviews"] = real_interviews
        path = self.h.dir / "home" / "state" / "case.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data), encoding="utf-8")

    def _days(self, n: int, start=BASE):
        return [(start + dt.timedelta(days=i)).isoformat() for i in range(n)]

    def _report(self, date=TODAY, *args):
        return json.loads(self.h.run("case", "growth", *args, "--json", now=f"{date}T09:00:00").stdout)

    @staticmethod
    def _scoreboard(report, key):
        return next(row for row in report["scoreboard"] if row["key"] == key)

    def test_a_dimension_you_overrate_in_most_sessions_is_named_a_blind_spot(self):
        # Given four paired sessions where I score strategy above the coach
        days = self._days(4)
        sessions = [self._session(d, {"strategy": 5}, {"strategy": 3}) for d in days]
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then strategy is classified as a blind spot
        self.assertEqual(report["quadrants"]["strategy"]["quadrant"], "blind_spot")
        self.assertEqual(report["quadrants"]["strategy"]["mean_gap"], 2.0)

    def test_fewer_than_four_paired_sessions_say_how_many_more_are_needed(self):
        # Given only two blind-cleared paired sessions exist
        days = self._days(3)
        sessions = [self._session(days[i], {"strategy": 4}, {"strategy": 3}) for i in range(2)]
        sessions.append(self._session(days[2], None, {"strategy": 1}))
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then the strategy quadrant says two more sessions are needed
        self.assertEqual(report["quadrants"]["strategy"]["quadrant"], "insufficient_data")
        self.assertEqual(report["quadrants"]["strategy"]["sessions_needed"], 2)

    def test_human_scores_confirm_a_blind_spot_or_mark_it_coach_only(self):
        # Given two human-scored videos disagree with my strategy and domain self-scores differently
        sessions = []
        for date in self._days(4):
            row = self._session(date, {"strategy": 5, "domain": 5}, {"strategy": 3, "domain": 3})
            row["human_scores"] = [
                {"scores": self._scores({"strategy": 3, "domain": 5}), "by": "Mentor", "at": date}
            ]
            sessions.append(row)
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then strategy is confirmed and domain is marked coach only
        self.assertEqual(report["quadrants"]["strategy"]["human_confirmation"], "confirmed")
        self.assertEqual(report["quadrants"]["domain"]["human_confirmation"], "coach_only")
        # And the page says so in words, not in code names
        page = Path(self.h.run("case", "growth", "--open", now="2026-11-15T10:00:00").stdout.strip().split(": ")[-1])
        text = page.read_text(encoding="utf-8")
        self.assertIn("coach only", re.findall(r"<td>([^<]*)</td>", text))
        self.assertTrue("Human scores confirm it." in text)
        self.assertEqual(re.findall(r"coach_only|insufficient_human_data", text), [])

    def test_a_dimension_you_underrate_is_named_a_hidden_strength(self):
        # Given four paired sessions where I score storytelling below the coach
        sessions = [self._session(d, {"storytelling": 2}, {"storytelling": 4}) for d in self._days(4)]
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then storytelling is classified as a hidden strength
        self.assertEqual(report["quadrants"]["storytelling"]["quadrant"], "hidden_strength")
        self.assertEqual(report["quadrants"]["storytelling"]["mean_gap"], -2.0)

    def test_coach_data_from_a_session_not_yet_scored_blind_never_reaches_the_report(self):
        # Given a recorded session has coach scores but no blind self-score
        self._write_sessions([self._session(BASE.isoformat(), None, {"strategy": 1})])
        # When I open the growth report
        report = self._report()
        # Then its coach scores and move ratings are excluded
        self.assertIsNone(report["quadrants"]["strategy"]["coach_average"])
        self.assertIsNone(self._scoreboard(report, "strategy")["value"])
        self.assertEqual(report["moves"]["one_metric"]["applicable"], 0)

    def test_the_coach_checks_the_carried_fix_against_todays_transcript(self):
        # Given today's recorded session carries yesterday's fix
        h = self.claude_home()
        h.use_whisper()
        h.gen(MON)
        state = h.state()
        state["sessions"][MON]["carry_fix"] = "Name the metric before the architecture."
        state_path = h.dir / "home" / "state" / "case.json"
        state_path.write_text(json.dumps(state), encoding="utf-8")
        prompt_log = h.dir / "coach-prompts.log"
        # When the coach analyzes its transcript
        h.record(MON, extra=dict(h.words(script()), FAKE_CLAUDE_PROMPT_LOG=str(prompt_log)))
        # Then the coach returns a transcript-backed fix check
        coach = json.loads((h.dir / "home" / "case" / f"{MON}_coach.json").read_text(encoding="utf-8"))
        prompt = prompt_log.read_text(encoding="utf-8")
        self.assertIn("Name the metric before the architecture.", prompt)
        self.assertEqual(coach["fix_check"]["applied"], "yes")
        self.assertIn(coach["fix_check"]["quote"], " ".join(word for _, _, word in script()))
        self.assertRegex(coach["fix_check"]["at"], r"^\d+:\d\d$")

    def test_a_move_or_fix_check_whose_quote_is_not_in_the_transcript_does_not_count(self):
        # Given a coach marks a move and carried fix as applied with invented quotes
        h = self.claude_home()
        h.use_whisper()
        h.gen(MON)
        state = h.state()
        state["sessions"][MON]["carry_fix"] = "Name the metric before the architecture."
        (h.dir / "home" / "state" / "case.json").write_text(json.dumps(state), encoding="utf-8")
        moves = {"decision_first": {"hit": True, "quote": "Invented claim that is not spoken", "at": "0:20"}}
        fix_check = {"applied": "yes", "quote": "Invented claim that is not spoken", "at": "0:20"}
        # When the coach analyzes the transcript
        h.record(MON, extra=dict(
            h.words(script()),
            FAKE_CLAUDE_MOVES=json.dumps(moves),
            FAKE_CLAUDE_FIX_CHECK=json.dumps(fix_check),
        ))
        # Then those claims are downgraded without a retry
        coach = json.loads((h.dir / "home" / "case" / f"{MON}_coach.json").read_text(encoding="utf-8"))
        self.assertIsNone(coach["moves"]["decision_first"]["hit"])
        self.assertIsNone(coach["fix_check"])
        self.assertEqual(h.session(MON)["analysis"]["coach"], "ready")

    def test_move_rates_leave_out_moves_that_dont_apply(self):
        # Given six sessions include one not-applicable move
        states = (True, True, False, False, None, True)
        sessions = [
            self._session(d, [3] * 6, [3] * 6, moves={"one_metric": hit})
            for d, hit in zip(self._days(6), states)
        ]
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then the move rate uses only the five applicable sessions
        self.assertEqual(report["moves"]["one_metric"]["applicable"], 5)
        self.assertEqual(report["moves"]["one_metric"]["hits"], 3)
        self.assertEqual(report["moves"]["one_metric"]["rate"], 60.0)

    def test_the_same_fix_dimension_in_three_of_five_fixes_is_a_stuck_habit(self):
        # Given three or more of five fixes gain less than half a point
        sessions = [
            self._session(d, [3] * 6, {"strategy": 2}, fix_dimension="strategy")
            for d in self._days(6)
        ]
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then the repeated fix dimension is ranked as a stuck habit
        habit = next(row for row in report["stuck_habits"] if row["dimension"] == "strategy")
        self.assertGreaterEqual(habit["low_gain"], 3)
        self.assertEqual(habit["observations"], 5)

    def test_a_listener_family_half_a_point_below_average_is_named_a_context_dip(self):
        # Given six technical-listener sessions score half a point below the overall average
        technical = [self._session(d, [2] * 6, [2] * 6, listener="VP of Engineering")
                     for d in self._days(6)]
        executive = [self._session(d, [3] * 6, [3] * 6, listener="CFO")
                     for d in self._days(6, BASE + dt.timedelta(days=6))]
        self._write_sessions(technical + executive)
        # When I open the growth report
        report = self._report()
        # Then the technical listener family is named as a context dip
        dip = next(row for row in report["context_dips"] if row["context"] == "technical")
        self.assertGreaterEqual(dip["dip"], 0.5)
        self.assertEqual(dip["sessions"], 6)

    def test_thinking_time_subtracts_the_time_to_read_the_question(self):
        # Given follow-up answers begin after a measurable pause
        session = {
            "story_seconds": 300,
            "follow_ups": [
                {"seat": "listener", "text": "What is the expected return?"},
                {"seat": "skeptic", "text": "How does system fail?"},
                {"seat": "people", "text": "Who owns the workflow?"},
            ],
            "case": {},
        }
        words = [
            {"s": 337.0, "e": 337.3, "w": "The"},
            {"s": 415.0, "e": 415.3, "w": "First"},
        ]
        # When delivery metrics are computed
        result = case_score.metrics(words, session, {})
        # Then thinking time excludes four-words-per-second question reading time
        self.assertEqual(result["thinking_seconds"], [5.8, 9.0, None])
        self.assertEqual(result["thinking_time"], 7.4)
        self.assertEqual(result["freezes"], 2)

    def test_card_read_back_counts_the_cards_four_word_phrases_said_word_for_word(self):
        # Given the story repeats two distinct four-word phrases from the case card
        session = {
            "kind": "new",
            "story_seconds": 300,
            "follow_ups": [{"text": "A question"}, {"text": "Another question"}, {"text": "Last question"}],
            "case": {
                "company_profile": "alpha beta gamma delta epsilon",
                "situation": "alpha beta gamma delta",
                "data_reality": "theta iota kappa lambda",
                "constraint": "mu nu xi omicron",
                "ask": "pi rho sigma tau",
            },
        }
        words = [
            {"s": 20.0 + i, "e": 20.2 + i, "w": word}
            for i, word in enumerate("alpha beta gamma delta beta gamma delta epsilon".split())
        ]
        # When delivery metrics are computed
        result = case_score.metrics(words, session, {})
        # Then card read-back counts distinct phrases rather than repeated occurrences
        self.assertEqual(result["card_readback"], 40.0)

    def test_hedged_openings_count_hedges_in_the_first_30_seconds_and_the_first_ten_words_of_each_follow_up(self):
        # Given a hedge appears in the story opening and one follow-up opening
        session = {
            "story_seconds": 300,
            "follow_ups": [{"text": "Listener question"}, {"text": "Skeptic question"}, {"text": "People question"}],
            "case": {},
        }
        phrases = [
            (20.0, "Maybe"), (330.2, "I"), (330.7, "guess"),
            (405.2, "The"), (480.2, "We"),
        ]
        words = [{"s": start, "e": start + 0.2, "w": word} for start, word in phrases]
        # When delivery metrics are computed
        result = case_score.metrics(words, session, {})
        # Then two of the four openings are counted as hedged
        self.assertEqual(result["hedged_openings"], 2)

    def test_the_scoreboard_calls_a_change_steady_until_it_passes_the_noise_rule(self):
        # Given two five-session windows differ by less than half a score point
        days = self._days(10)
        sessions = [
            self._session(d, [3] * 6, {"strategy": 4 if i >= 8 else 3})
            for i, d in enumerate(days)
        ]
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then the scoreboard trend is steady
        self.assertEqual(self._scoreboard(report, "strategy")["trend"], "steady")
        for row in sessions[7:]:
            row["coach"]["scores"]["strategy"] = 4
        self._write_sessions(sessions)
        report = self._report()
        self.assertEqual(self._scoreboard(report, "strategy")["trend"], "up")

    def test_growth_areas_put_a_blind_spot_first_and_give_one_drill_and_one_metric_each(self):
        # Given strategy is a blind spot with a missed observable move
        sessions = [
            self._session(d, {"strategy": 5}, {"strategy": 3}, moves={"one_metric": False})
            for d in self._days(5)
        ]
        self._write_sessions(sessions)
        # When I open the growth report
        report = self._report()
        # Then strategy ranks first with one drill and one watch metric
        areas = report["growth_areas"]
        self.assertLessEqual(len(areas), 3)
        self.assertEqual(areas[0]["dimension"], "strategy")
        self.assertTrue(areas[0]["drill"])
        self.assertTrue(areas[0]["watch_metric"])
        self.assertTrue(areas[0]["evidence"])

    def test_the_sunday_reviews_focus_follows_the_top_growth_area(self):
        # Given this week's top growth area targets strategy
        sessions = [
            self._session(d, {"strategy": 5}, {"strategy": 3})
            for d in ("2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12")
        ]
        self._write_sessions(sessions)
        # When Sunday's review is written
        report = self._report("2026-11-15")
        review = json.loads(self.h.run("case", "review", now="2026-11-15T10:00:00").stdout)
        # Then next week's focus uses that growth area's drill
        self.assertEqual(review["focus"], report["growth_areas"][0]["drill"])
        page = Path(review["page"]).read_text(encoding="utf-8")
        self.assertIn("Blind spots by quadrant", page)
        self.assertIn("Top growth areas", page)
        self.assertIn("Scoreboard", page)

    def test_real_interview_outcomes_compare_drill_scores_against_loop_results(self):
        # Given advanced and declined interview outcomes have prior blind-cleared drills
        sessions = []
        for i, date in enumerate(self._days(19)):
            score = 4 if i < 9 else 2
            sessions.append(self._session(date, [score] * 6, [score] * 6))
        self._write_sessions(sessions)
        # When I record both outcomes and open the growth report
        self.h.run("case", "real", "2026-11-10", "--outcome", "advanced", "--stage", "hiring manager",
                   "--note", "PRIVATE interview notes", "--json", now=f"{TODAY}T09:00:00")
        self.h.run("case", "real", "2026-11-20", "--outcome", "declined", "--stage", "onsite",
                   "--note", "PRIVATE decline notes", "--json", now=f"{TODAY}T09:01:00")
        report = self._report(TODAY, "--open")
        # Then readiness shows separate trailing drill averages without private notes
        self.assertEqual(report["readiness"]["outcomes"]["advanced"]["count"], 1)
        self.assertEqual(report["readiness"]["outcomes"]["declined"]["count"], 1)
        self.assertEqual(report["readiness"]["outcomes"]["advanced"]["drill_average"], 4.0)
        self.assertAlmostEqual(report["readiness"]["outcomes"]["declined"]["drill_average"], 2.57, places=2)
        rendered = (self.h.dir / "home" / "case" / f"growth_{TODAY}.html").read_text(encoding="utf-8")
        self.assertNotIn("PRIVATE interview notes", rendered)
        self.assertNotIn("PRIVATE decline notes", rendered)
        self.assertNotIn("hiring manager", rendered)
        self.assertNotIn("onsite", rendered)

    def test_every_scenario_has_one_test_and_back(self):
        wanted = {scenario_test_name(s) for s in scenarios()} | {"test_every_scenario_has_one_test_and_back"}
        have = {name for name in dir(self) if name.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
