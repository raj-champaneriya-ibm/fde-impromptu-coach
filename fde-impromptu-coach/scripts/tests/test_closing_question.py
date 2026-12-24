"""Behaviour tests for the closing question on Pronunciation and Legato decks,
video frames and YouTube descriptions.

The scenarios are in tests/features/closing_question.feature. Each scenario has
exactly one test here, named after it and written Given / When / Then.
test_every_scenario_has_one_test_and_back fails if a scenario has no test or a
test has no scenario.
"""
from __future__ import annotations

import html
import json
import re
import unittest
import zipfile
from pathlib import Path

from test_coach import Home  # noqa: E402  (also puts scripts/ on sys.path)

from fdecoach import legato_deck, legato_session, library, pronounce, pronounce_deck, pronounce_session  # noqa: E402
from fdecoach.config import ASSETS_DIR, Paths, load_config, unslop_problems  # noqa: E402
from fdecoach.deck import CONTENT_W  # noqa: E402

TESTS = Path(__file__).resolve().parent
FEATURE = TESTS / "features" / "closing_question.feature"

DESCRIPTIVE_IDS = {
    "muir-sierra-day", "twain-saturday", "kipling-father-wolf",
    "stevenson-treasure", "baum-kansas", "woolf-flowers", "chekhov-seafront",
}


def scenarios() -> list:
    return re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


def slide_text(deck_path: str, slide_no: int) -> str:
    with zipfile.ZipFile(deck_path) as z:
        raw = z.read(f"ppt/slides/slide{slide_no}.xml").decode("utf-8")
    return html.unescape(" ".join(re.findall(r"<a:t>(.*?)</a:t>", raw)))


def slide_raw(deck_path: str, slide_no: int) -> str:
    with zipfile.ZipFile(deck_path) as z:
        return z.read(f"ppt/slides/slide{slide_no}.xml").decode("utf-8")


class ClosingQuestionFeature(unittest.TestCase):
    def setUp(self):
        self.h = Home()

    def tearDown(self):
        self.h.cleanup()

    def state(self, name: str) -> dict:
        path = self.h.dir / "home" / "state" / f"{name}.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"sessions": {}}

    def _assert_question_clean(self, q: str, label: str) -> None:
        self.assertTrue(q.endswith("?"), f"{label}: must end in '?': {q!r}")
        self.assertTrue(10 <= len(q.split()) <= 34, f"{label}: word count {len(q.split())}: {q!r}")
        self.assertEqual(unslop_problems(q), [], f"{label}: {unslop_problems(q)}")
        self.assertNotIn("(", q, f"{label}: no parentheses")
        self.assertNotIn(")", q, f"{label}: no parentheses")
        self.assertNotIn(":", q, f"{label}: no mid-sentence colons")

    def _assert_card_rendered(self, png_path: Path) -> None:
        from PIL import Image
        img = Image.open(png_path)
        self.assertEqual(img.size, (1920, 1080))
        # Soft blue card tint (#F1F6FD) in the card margin, and navy ink (#0B2545) inside the question box.
        self.assertEqual(img.getpixel((150, 650)), (0xF1, 0xF6, 0xFD))
        box = img.crop((176, 720, 1744, 965))
        navy_pixels = sum(1 for r, g, b in box.getdata() if r < 40 and g < 60 and b < 95)
        self.assertGreater(navy_pixels, 200, f"{png_path.name}: expected rendered question text inside card")

    def test_every_built_in_passage_and_bank_paragraph_has_its_own_closing_question(self):
        # Given the passage library, passage_questions.json and pronunciation_bank.json
        questions = json.loads((ASSETS_DIR / "passage_questions.json").read_text(encoding="utf-8"))
        passages = library.builtin()
        bank_entries = pronounce.bank()["paragraphs"]
        # When their closing questions are checked
        self.assertEqual([p["id"] for p in passages], list(questions.keys()))
        seen = set()
        for p in passages:
            q = p.get("closing_question", "")
            # Then every built-in passage has a unique closing question ending in a question mark
            self.assertEqual(q, questions[p["id"]], p["id"])
            self._assert_question_clean(q, p["id"])
            self.assertNotIn(q.lower(), seen, f"duplicate question on {p['id']}")
            seen.add(q.lower())
        for i, entry in enumerate(bank_entries):
            q = entry.get("closing_question", "")
            self._assert_question_clean(q, f"bank[{i}]")
            self.assertNotIn(q.lower(), seen, f"duplicate question on bank[{i}]")
            seen.add(q.lower())
        # And advice passages ask what to change, and descriptive scenes ask what the listener remembers
        self.assertRegex(questions["aps-plunge"].lower(), r"\b(step into|will you)\b")
        for pid in DESCRIPTIVE_IDS:
            self.assertRegex(questions[pid].lower(), r"\b(detail|image|object|scene|memory|mind|see|next)\b", pid)

    @unittest.skipUnless(pronounce_deck.SYMBOL_FONT.is_file(), "the frames need macOS's Apple Symbols font")
    def test_pronunciation_ends_its_session_complete_slide_video_frame_and_upload_with_the_closing_question(self):
        # Given a pronunciation session from the passage library and one from Claude mode
        self.h.run("pronounce", "generate", "--passage", "aps-plunge", now="2026-10-01T05:45:00")
        lib_session = self.state("pronunciation")["sessions"]["2026-10-01"]
        self.h.run("config", "--set", "pronunciation.paragraph_source=claude", now="2026-10-02T05:00:00")
        self.h.run("pronounce", "generate", now="2026-10-02T05:45:00")
        claude_session = self.state("pronunciation")["sessions"]["2026-10-02"]
        cfg = load_config(Paths(self.h.dir / "home"))
        # When their decks, slide PNGs and YouTube descriptions are built
        for idx, session in enumerate((lib_session, claude_session), 1):
            q = session["closing_question"]
            self._assert_question_clean(q, f"pronounce-{idx}")
            raw = slide_raw(session["deck_path"], 7)
            txt = slide_text(session["deck_path"], 7)
            # Then slide 7 stays untimed and ends with CLOSING QUESTION and the session's question
            self.assertNotIn("advTm", raw)
            self.assertIn("CLOSING QUESTION", txt)
            self.assertTrue(txt.endswith(q), txt)
            self.assertEqual(unslop_problems(txt.replace(pronounce_deck.credit(session, short=False), "")), [])
            pngs = pronounce_deck.render_slide_pngs(session, cfg, self.h.dir / f"pron_pngs_{idx}")
            # And slide7_closing.png renders the closing question card
            self.assertEqual(len(pngs), 7)
            self.assertEqual(pngs[-1].name, "slide7_closing.png")
            self._assert_card_rendered(pngs[-1])
            # And the YouTube description includes the closing question
            desc = pronounce_session.build_metadata(session, cfg, None, streak=1)["snippet"]["description"]
            self.assertIn("Closing question\n" + q, desc)

    @unittest.skipUnless(pronounce_deck.SYMBOL_FONT.is_file(), "the frames need macOS's Apple Symbols font")
    def test_legato_ends_its_session_complete_slide_video_frame_and_upload_with_the_closing_question(self):
        # Given a legato session built for a passage
        self.h.run("legato", "generate", "--passage", "washington-bucket", now="2026-10-01T06:00:00")
        session = self.state("legato")["sessions"]["2026-10-01"]
        cfg = load_config(Paths(self.h.dir / "home"))
        q = session["closing_question"]
        self.assertIn("Amazon", q)
        # When its deck, slide PNGs and YouTube description are built
        raw = slide_raw(session["deck_path"], 8)
        txt = slide_text(session["deck_path"], 8)
        # Then slide 8 stays untimed and ends with CLOSING QUESTION and that passage's question
        self.assertNotIn("advTm", raw)
        self.assertIn("CLOSING QUESTION", txt)
        self.assertTrue(txt.endswith(q), txt)
        self.assertEqual(unslop_problems(txt.replace(legato_deck.credit(session, short=False), "")), [])
        pngs = legato_deck.render_slide_pngs(session, cfg, self.h.dir / "leg_pngs")
        # And slide8_closing.png renders the closing question card
        self.assertEqual(len(pngs), 8)
        self.assertEqual(pngs[-1].name, "slide8_closing.png")
        self._assert_card_rendered(pngs[-1])
        # And the YouTube description includes the closing question
        desc = legato_session.build_metadata(session, cfg, None, streak=1)["snippet"]["description"]
        self.assertIn("Closing question\n" + q, desc)

    def test_a_long_credit_stays_on_one_line(self):
        from PIL import Image, ImageChops, ImageDraw
        from pptx import Presentation
        # Given the passages with the longest credit and the longest source link, and an imported file
        lib = library.builtin()
        speech = self.h.dir / "speech.txt"
        speech.write_text("Good evening, and thank you for coming out in the rain. I want to tell you about the year our "
                          "factory stopped for eleven days, what we tried first, and why it failed. Then I will show "
                          "you the small change that brought the machines back, and I will ask each of you to look "
                          "for the same mistake in your own team before the winter begins.", encoding="utf-8")
        self.h.run("library", "import-file", str(speech), "--author", "Ada Speaker", "--title",
                   "Notes on Speaking Without Fear to a Room of Engineers, Managers and Customers, with Examples",
                   now="2026-10-01T05:00:00")
        mine = json.loads((self.h.dir / "home" / "library" / "passages.json").read_text(encoding="utf-8"))["passages"]
        cases = ((max(lib, key=lambda p: len(library.credit_line(p)))["id"], "public domain"),
                 (max(lib, key=lambda p: len(p["source"]["url"]))["id"], "public domain"),
                 (mine[0]["id"], "provided by you"))
        for day, (pid, rights) in enumerate(cases, 1):
            for key, command, slide_no in (("pronunciation", "pronounce", 7), ("legato", "legato", 8)):
                # When the closing slide and the closing video frame are built for pronunciation and legato
                self.h.run(command, "generate", "--passage", pid, now=f"2026-10-0{day}T05:45:00")
                session = self.state(key)["sessions"][f"2026-10-0{day}"]
                self.assertEqual(session["passage_id"], pid)
                shapes = Presentation(session["deck_path"]).slides[slide_no - 1].shapes
                box = next(s for s in shapes if s.name == "Credit")
                _, full, link = [p.runs[0] for p in box.text_frame.paragraphs]
                frame = Image.new("RGB", (1920, 1080), "white")
                pronounce_deck._draw_credit(ImageDraw.Draw(frame), pronounce_deck._fonts(), session)
                _, _, right, bottom = ImageChops.invert(frame).getbbox()
                # Then the credit and the source link each fit on one line above the closing question
                for run in (full, link):  # a letter in these lines is at most 0.44 em wide on average
                    self.assertLessEqual(len(run.text) * run.font.size.pt * 0.44 / 72, CONTENT_W, run.text)
                self.assertLessEqual(right, 1920 - 128, f"{pid}: the credit runs past the margin of the frame")
                self.assertLess(bottom, 625, f"{pid}: the credit touches the closing question")
                # And the source line says public domain for a book from the library, and names the file's own
                # licence for the import
                self.assertTrue(link.text.endswith(rights), link.text)

    def test_cold_read_hides_the_closing_question_until_the_session_is_recorded(self):
        # Given unrecorded pronunciation and legato sessions for today
        self.h.run("pronounce", "generate", "--passage", "aps-plunge", now="2026-10-01T05:45:00")
        self.h.run("legato", "generate", "--passage", "washington-bucket", now="2026-10-01T06:00:00")
        # When status and history run before recording
        for cli in ("pronounce", "legato"):
            st = json.loads(self.h.run(cli, "status", "--json", now="2026-10-01T06:05:00").stdout)
            rows = json.loads(self.h.run(cli, "history", "--json", now="2026-10-01T06:05:00").stdout)
            # Then the closing question stays hidden before recording
            self.assertNotIn("closing_question", st["today"])
            self.assertNotIn("closing_question", rows[0])
        # When both sessions are recorded
        self.h.run("pronounce", "session", now="2026-10-01T06:10:00", answers="")
        self.h.run("legato", "session", now="2026-10-01T06:20:00", answers="Smooth")
        for cli, needle in (("pronounce", "swim"), ("legato", "Amazon")):
            st = json.loads(self.h.run(cli, "status", "--json", now="2026-10-01T06:30:00").stdout)
            rows = json.loads(self.h.run(cli, "history", "--json", now="2026-10-01T06:30:00").stdout)
            # Then the closing question appears once recorded
            self.assertIn(needle, st["today"]["closing_question"])
            self.assertIn(needle, rows[0]["closing_question"])

    def test_imported_passages_get_their_own_closing_question_offline(self):
        # Given a user-imported book with an advice passage and a descriptive story passage
        paths = Paths(self.h.dir / "home")
        paths.ensure()
        advice = ("You must prepare your thoughts before you enter the hall, and you should practise each "
                  "opening sentence aloud until your breath stays steady. Never hurry the first line, and "
                  "always pause after the central claim so the listener has time to weigh what you said.")
        story = ("The lantern hung beside the narrow wooden pier while three fishing boats drifted quietly "
                 "in the grey harbour mist. Far across the water a bell rang twice from the headland chapel, "
                 "and an old gull settled on the wet rope coil at the stern without making a sound.")
        advice_entry = library.make_entries([advice], "Clara Stone", "Notes on Eloquence", 1905,
                                            {"name": "Local", "url": "", "license": "Public domain"},
                                            "speaking", "user-advice")[0]
        advice_entry["pronunciation"] = {
            "target_words": [{"word": w, "respelling": w.upper(), "stress": w.upper(), "tip": "Slow."}
                             for w in ("prepare", "practise", "opening", "sentence", "central")],
            "focus_sounds": ["st"],
        }
        entries = ([advice_entry]
                   + library.make_entries([story], "Clara Stone", "Harbour Sketches", 1905,
                                          {"name": "Local", "url": "", "license": "Public domain"},
                                          "story", "user-story"))
        library.add_user(paths, entries)
        self.h.run("config", "--set", "claude_path=/nonexistent/claude", now="2026-10-01T05:00:00")
        # When legato and pronunciation sessions are built without Claude
        self.h.run("pronounce", "generate", "--passage", "user-advice-001", now="2026-10-01T05:45:00")
        self.h.run("legato", "generate", "--passage", "user-advice-001", now="2026-10-01T06:00:00")
        self.h.run("legato", "generate", "--passage", "user-story-001", now="2026-10-02T06:00:00")
        q_pron = self.state("pronunciation")["sessions"]["2026-10-01"]["closing_question"]
        q_advice = self.state("legato")["sessions"]["2026-10-01"]["closing_question"]
        q_story = self.state("legato")["sessions"]["2026-10-02"]["closing_question"]
        self.assertEqual(q_pron, q_advice)
        # Then each session gets a closing question that passes the Unslop checks and names the author and the work
        for q, work in ((q_advice, "Notes on Eloquence"), (q_story, "Harbour Sketches")):
            self._assert_question_clean(q, work)
            self.assertIn("Clara Stone", q)
            self.assertIn(work, q)
        # And the advice passage asks what to do differently, and the story passage asks which detail stayed clearest
        self.assertIn("do differently", q_advice)
        self.assertIn("detail", q_story)

    def test_every_scenario_has_one_test_and_back(self):
        wanted = {scenario_test_name(s) for s in scenarios()} | {"test_every_scenario_has_one_test_and_back"}
        have = {n for n in dir(self) if n.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
