"""The scenarios in features/state_files.feature, one test each."""
from __future__ import annotations

import datetime as dt
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from test_coach import Home

from fdecoach import jsonfile, library
from fdecoach.config import Paths
from fdecoach.state import History

FEATURE = Path(__file__).resolve().parent / "features" / "state_files.feature"
DAY = dt.date(2026, 10, 1)
SYNC_TEST = "test_every_scenario_has_one_test_and_back"


def book(author: str, title: str) -> str:
    return (f"{title} by {author} is a short book for this test. The first morning was cold, and the road to the "
            "village ran beside the river for a mile. Two boats lay on the bank, and a man was painting the larger "
            "one with great care. He looked up as we passed and said that the ferry would leave at noon. We thanked "
            "him and walked on under the trees until the church tower came into view.\n\n")


class StateFilesFeature(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="fdecoach-state-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.paths = Paths(self.tmp)
        self.paths.ensure()

    # ------------------------------------------------------------------ helpers

    def _recorded_history(self) -> bytes:
        history = History(self.paths)
        history.put({"date": DAY.isoformat(), "recorded": True, "questions": []})
        history.save()
        return self.paths.history.read_bytes()

    def _set_aside(self, root: Path = None):
        return sorted(((root or self.tmp) / "state").glob("*.corrupt*"))

    def _home(self) -> Home:
        home = Home()
        self.addCleanup(home.cleanup)
        return home

    # ------------------------------------------------------------------ scenarios

    def test_a_read_that_fails_once_is_tried_again(self):
        # Given a history with a recorded day, and a disk that fails the first read
        before = self._recorded_history()
        real, calls = Path.read_bytes, []

        def flaky(path):
            calls.append(path)
            if len(calls) == 1:
                raise OSError(5, "Input/output error")
            return real(path)

        # When the coach opens the history
        with mock.patch.object(Path, "read_bytes", flaky), mock.patch.object(jsonfile.time, "sleep"):
            history = History(self.paths)
        # Then the recorded day is there
        self.assertEqual(history.recorded_dates(), [DAY])
        # And the file has not changed
        self.assertEqual(self.paths.history.read_bytes(), before)
        self.assertEqual(self._set_aside(), [])

    def test_a_half_written_file_is_read_again(self):
        # Given a history that another program has half written
        whole = self._recorded_history()
        self.paths.history.write_bytes(whole[:len(whole) // 2])
        # When the coach opens the history and the rest arrives after the first read
        with mock.patch.object(jsonfile.time, "sleep", lambda _: self.paths.history.write_bytes(whole)):
            history = History(self.paths)
        # Then the recorded day is there
        self.assertEqual(history.recorded_dates(), [DAY])
        # And no file was set aside
        self.assertEqual(self._set_aside(), [])

    def test_a_file_that_keeps_changing_is_not_called_damaged(self):
        # Given a history that another program is still writing after the last read
        self.paths.history.write_text('{"sessions": {')

        def write_more(_):
            with self.paths.history.open("a") as fh:
                fh.write('"2026-10-01": {')

        # When the coach opens the history
        # Then the coach stops and says that it could not read the file
        with mock.patch.object(jsonfile.time, "sleep", write_more):
            with self.assertRaisesRegex(jsonfile.Unreadable, "history.json"):
                History(self.paths)
        # And no file was set aside
        self.assertEqual(self._set_aside(), [])

    def test_an_unreadable_file_stops_the_command_and_stays_where_it_is(self):
        # Given a history that the coach cannot read (a folder has its name, which fails for root too)
        home = self._home()
        path = home.dir / "home" / "state" / "history.json"
        path.mkdir()
        # When a command needs it
        proc = home.run("generate", now="2026-10-01T05:30:00", check=False)
        # Then the command fails and names the file and the reason
        self.assertEqual(proc.returncode, 1)
        self.assertRegex(proc.stderr, r"error: Could not read \S+/state/history\.json: Is a directory")
        # And the learner gets a notification
        self.assertRegex(proc.stderr, r"notify: .*history\.json")
        # And nothing was renamed or created in its place
        self.assertTrue(path.is_dir())
        self.assertEqual(self._set_aside(home.dir / "home"), [])

    def test_a_damaged_file_is_set_aside_and_the_learner_is_told(self):
        # Given a history that is not valid JSON
        home = self._home()
        path = home.dir / "home" / "state" / "history.json"
        broken = b'{"version": 1, "sessions": {"2026-10-01": {"recorded": true}'
        path.write_bytes(broken)
        # When a command opens it
        proc = home.run("generate", now="2026-10-02T05:30:00")
        # Then the damaged file is kept, byte for byte, under a new name with the time
        kept = self._set_aside(home.dir / "home")
        self.assertEqual(len(kept), 1)
        self.assertRegex(kept[0].name, r"^history\.json\.corrupt-\d{8}-\d{6}$")
        self.assertEqual(kept[0].read_bytes(), broken)
        # And the learner gets a notification with that name
        self.assertRegex(proc.stderr, rf"notify: .*{re.escape(kept[0].name)}")
        # And the command goes on with a new history
        self.assertEqual(list(home.history()["sessions"]), ["2026-10-02"])

    def test_a_second_damaged_file_does_not_replace_the_first(self):
        # Given two damaged histories in the same second
        with mock.patch.object(jsonfile.time, "strftime", lambda _: "20261001-053000"), \
                mock.patch.object(jsonfile.time, "sleep"):
            for text in ("first, broken", "second, broken"):
                self.paths.history.write_text(text)
                # When the coach opens the history each time
                self.assertEqual(History(self.paths).sessions, {})
        # Then both damaged files are kept
        self.assertEqual([p.read_text() for p in self._set_aside()], ["first, broken", "second, broken"])

    def test_doctor_lists_the_state_files_that_need_attention(self):
        # Given a damaged history that was set aside, and a legato history that the coach cannot read
        home = self._home()
        state = home.dir / "home" / "state"
        (state / "history.json").write_text("broken")
        home.run("generate", now="2026-10-01T05:30:00")
        (state / "legato.json").mkdir()
        # When fde-coach doctor runs
        out = home.run("doctor", now="2026-10-01T06:00:00", check=False).stdout
        # Then it names both files
        line = next(ln for ln in out.splitlines() if "State files" in ln)
        self.assertTrue(line.startswith("[!!]"), line)
        self.assertIn(self._set_aside(home.dir / "home")[0].name, line)
        self.assertIn("legato.json", line)

    def test_an_unreadable_passage_library_is_never_overwritten(self):
        # Given imported passages in a file that is not valid JSON
        home = self._home()
        path = home.dir / "home" / "library" / "passages.json"
        path.parent.mkdir(parents=True)
        path.write_text('{"passages": [{"id": "mine-001"}')
        source = home.dir / "book.txt"
        source.write_text(book("A. Writer", "The Ferry"))
        # When the learner imports another book
        proc = home.run("library", "import-file", str(source), "--author", "A. Writer", "--title", "The Ferry",
                        now="2026-10-01T09:00:00", check=False)
        # Then the command fails and the file has not changed
        self.assertEqual(proc.returncode, 1)
        self.assertRegex(proc.stderr, r"error: \S+/library/passages\.json is not valid JSON")
        self.assertEqual(path.read_text(), '{"passages": [{"id": "mine-001"}')
        # And the practices still have the built-in passages
        with mock.patch.object(jsonfile.time, "sleep"):
            self.assertEqual(len(library.all_passages(Paths(home.dir / "home"))), len(library.builtin()))

    def test_a_typing_mistake_in_the_settings_names_the_line(self):
        # Given a config.json with a missing comma
        home = self._home()
        path = home.dir / "home" / "config.json"
        typo = '{\n  "daily_time": "05:30"\n  "start_level": 3\n}\n'
        path.write_text(typo)
        # When the learner changes a setting
        proc = home.run("config", "--set", "daily_time=06:15", now="2026-10-01T09:00:00", check=False)
        # Then the command names the file and the line
        self.assertEqual(proc.returncode, 1)
        self.assertRegex(proc.stderr, r"error: \S+/config\.json is not valid JSON: .*line 3")
        # And the file has not changed
        self.assertEqual(path.read_text(), typo)

    def test_learning_progress_with_merge_markers_stays_in_the_repo(self):
        # Given a progress.json with Git merge markers
        home = self._home()
        learn = home.dir / "continuous-learning" / "fde-first-principles" / ".learn"
        learn.mkdir(parents=True)
        marked = '{\n<<<<<<< HEAD\n  "current": null,\n=======\n  "current": 2,\n>>>>>>> origin/main\n  "log": []\n}\n'
        (learn / "progress.json").write_text(marked)
        home.run("config", "--set", f"learn.repo_path={home.dir / 'continuous-learning'}", now="2026-10-01T09:00:00")
        # When fde-coach learn status runs
        proc = home.run("learn", "status", now="2026-10-01T09:00:00", check=False)
        # Then the command names the file and the line
        self.assertEqual(proc.returncode, 1)
        self.assertRegex(proc.stderr, r"error: \S+/progress\.json is not valid JSON: .*line 2")
        # And the file has not changed
        self.assertEqual((learn / "progress.json").read_text(), marked)
        self.assertEqual([p.name for p in learn.iterdir()], ["progress.json"])

    def test_every_scenario_has_one_test_and_back(self):
        names = re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)
        slugs = {re.sub(r"[^a-z0-9]+", "_", re.sub(r"['’]", "", n.lower())).strip("_") for n in names}
        have = {n for n in dir(self) if n.startswith("test_")} - {SYNC_TEST}
        self.assertEqual(have, {f"test_{s}" for s in slugs})


if __name__ == "__main__":
    unittest.main()
