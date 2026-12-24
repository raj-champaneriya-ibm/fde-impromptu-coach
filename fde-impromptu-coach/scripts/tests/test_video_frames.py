"""Behaviour tests for the passage on the pronunciation and legato video frames.

The scenarios are in tests/features/video_frames.feature. Each scenario has exactly one test here, named after it and
written Given / When / Then. A recording pen stands in for Pillow, so the tests need no fonts and run on any machine.
"""
from __future__ import annotations

import collections
import re
import unittest
from pathlib import Path
from unittest import mock

import test_coach  # noqa: F401,E402  (puts scripts/ on sys.path)

from fdecoach import legato_deck, library, pronounce_deck  # noqa: E402
from fdecoach.deck import CONTENT_W  # noqa: E402

FEATURE = Path(__file__).resolve().parent / "features" / "video_frames.feature"
Font = collections.namedtuple("Font", "name size")
Drawn = collections.namedtuple("Drawn", "x y text font right")
LEFT, TOP, WIDTH, HEIGHT = 128, 200, 1664, 730       # the box for the passage on a 1920x1080 frame
CREDIT_Y = 950
MARKS = {"‿", "↗", "↘", "/", "//"}


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


class Pen:
    """Records every piece of text. A letter is half as wide as the font size, or a little wider in bold."""

    def __init__(self):
        self.drawn = []

    def textlength(self, text, font):
        return len(text) * font.size * (0.56 if font.name == "Arial Bold" else 0.5)

    def text(self, xy, text, font, fill):
        self.drawn.append(Drawn(xy[0], xy[1], text, font, xy[0] + self.textlength(text.rstrip(), font)))

    def line(self, *args, **kwargs):
        pass

    def lines(self):
        """The drawn pieces, grouped by line from top to bottom."""
        rows = collections.defaultdict(list)
        for d in self.drawn:
            rows[d.y].append(d)
        return [sorted(rows[y], key=lambda d: d.x) for y in sorted(rows)]


def lines_on_slide(text, size):
    """The lines that the text needs on a slide. A Calibri letter is on average no wider than 0.48 of the font size."""
    per_line, lines, used = CONTENT_W * 72 / (size * 0.48), 1, 0
    for word in text.replace("\u00a0", "").split(" "):
        if used and used + 1 + len(word) > per_line:
            lines, used = lines + 1, len(word)
        else:
            used += len(word) + (1 if used else 0)
    return lines


def arial(size, bold=False):
    return Font("Arial Bold" if bold else "Arial", size)


def symbols(size):
    return Font("Apple Symbols", size)


class VideoFramesFeature(unittest.TestCase):
    def setUp(self):
        for target, stand_in in ((pronounce_deck, {"_fonts": lambda: arial, "_symbol_font": symbols}),
                                 (legato_deck, {"_symbol_font": symbols})):
            patcher = mock.patch.multiple(target, **stand_in)
            patcher.start()
            self.addCleanup(patcher.stop)

    def frames(self, p, only_phrase_map=False):
        """(name, pen) for each frame that shows the passage."""
        targets = p["pronunciation"]["target_words"]
        box = ((LEFT, TOP), (WIDTH, HEIGHT))
        out = []
        for name, notated in (("pronunciation round 1", True), ("pronunciation round 2", False)):
            pen = Pen()
            pronounce_deck._draw_paragraph(pen, p["text"], targets, *box, notated=notated)
            out.append((name, notated, pen))
        for name, marked, ties in (("legato read 1", True, True), ("legato read 2", True, False),
                                   ("legato read 3", False, False)):
            pen = Pen()
            legato_deck._draw_marked(pen, arial, p["text"], marked, *box, ties)
            out.append((name, ties, pen))
        return [(name, pen) for name, phrase_map, pen in out if phrase_map or not only_phrase_map]

    def test_every_line_of_a_passage_stays_inside_the_margins(self):
        # Given every passage in the library
        for p in library.builtin():
            # When its reading frames are drawn for pronunciation and legato
            for name, pen in self.frames(p):
                # Then no word or mark runs past the right margin
                widest = max(pen.drawn, key=lambda d: d.right)
                self.assertLessEqual(widest.right, LEFT + WIDTH, f"{p['id']}, {name}: {widest.text!r}")
                # And the last line ends above the credit
                last = pen.lines()[-1][0]
                self.assertLess(last.y + last.font.size, CREDIT_Y, f"{p['id']}, {name}")

    def test_the_tie_and_the_arrows_come_from_a_font_that_has_them(self):
        # Given Arial, which has no tie and no arrows
        p = next(p for p in library.builtin() if p["id"] == "stevenson-natural-talk")
        # When the phrase map of a passage is drawn for pronunciation and legato
        for name, pen in self.frames(p, only_phrase_map=True):
            marks = [d for d in pen.drawn if set(d.text.split()) <= MARKS]
            words = [d for d in pen.drawn if d not in marks]
            self.assertEqual({m for d in marks for m in d.text.split()}, MARKS, f"{name}: every kind of mark is drawn")
            # Then every tie, arrow and breath mark is drawn in Apple Symbols
            self.assertEqual({d.font.name for d in marks}, {"Apple Symbols"}, name)
            # And every word is drawn in Arial
            self.assertEqual({d.font.name for d in words}, {"Arial", "Arial Bold"}, name)
            self.assertEqual("".join(d.text for d in words), re.sub(r"\s", "", p["text"]), f"{name}: no word is lost")

    def test_a_marked_passage_ends_above_the_legend(self):
        from pptx import Presentation
        # Given every passage in the library
        for p in library.builtin():
            session = {"paragraph": p["text"], "target_words": p["pronunciation"]["target_words"], "source": "library",
                       "passage": p}
            # When its marked slide is built for pronunciation and legato
            for deck, build in ((pronounce_deck, lambda prs: pronounce_deck._round_slide(prs, session, {}, 60, "Round 1",
                                                                                         notated=True)),
                                (legato_deck, lambda prs: legato_deck._round_slide(prs, session, 60, "Read 1", "", True,
                                                                                   True))):
                with mock.patch.object(deck, "_text") as write:      # keeps what is written and skips the slow XML
                    build(Presentation())
                boxes = [("".join(run[0] for run in c.args[5]), c) for c in write.call_args_list]
                legend = next(c for text, c in boxes if c.kwargs.get("name") == "Legend")
                text, passage = max(boxes, key=lambda b: len(b[0]))
                size = max(style["size"] for _, style in passage.args[5])
                # Then the passage with its ties and breath marks ends above the legend
                height = lines_on_slide(text, size) * size * 1.22 * passage.kwargs["line_spacing"] / 72
                self.assertLess(passage.args[2] + height, legend.args[2], f"{p['id']}, {deck.__name__}")

    def test_a_mark_stays_with_its_word(self):
        # Given every passage in the library
        for p in library.builtin():
            # When its phrase map is drawn for pronunciation and legato
            for name, pen in self.frames(p, only_phrase_map=True):
                # Then no line starts with a tie, an arrow or a breath mark
                starts = [line[0].text for line in pen.lines()]
                self.assertEqual([s for s in starts if set(s.split()) <= MARKS], [], f"{p['id']}, {name}")
            # And on the slides a no-break space joins every breath mark to the text before it
            for runs in (pronounce_deck._paragraph_runs(p["text"], p["pronunciation"]["target_words"], 24, True),
                         legato_deck._marked_runs(p["text"], 24, True, True),
                         legato_deck._marked_runs(p["text"], 24, True, False)):
                slide = "".join(text for text, _ in runs)
                self.assertIn("\u00a0//", slide, p["id"])
                self.assertNotRegex(slide, r"(?<!\u00a0)(?<!/)/", p["id"])

    def test_every_scenario_has_one_test_and_back(self):
        scenarios = re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)
        wanted = {scenario_test_name(s) for s in scenarios} | {"test_every_scenario_has_one_test_and_back"}
        have = {n for n in dir(self) if n.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
