"""QuickTime audio recording scenarios in tests/features/recording.feature.

All tests use an isolated dry-run home and never open the microphone.
"""
from __future__ import annotations

import json
import logging
import os
import re
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from test_coach import Home  # noqa: E402  (also puts scripts/ on sys.path)

from fdecoach import app, macos, practice, recorder  # noqa: E402
from fdecoach.config import Paths, load_config  # noqa: E402

TESTS = Path(__file__).resolve().parent
FEATURE = TESTS / "features" / "recording.feature"


def scenarios() -> list:
    return re.findall(r"^\s*Scenario: (.+?)\s*$", FEATURE.read_text(encoding="utf-8"), re.MULTILINE)


def scenario_test_name(scenario: str) -> str:
    slug = re.sub(r"['’]", "", scenario.lower())
    return "test_" + re.sub(r"[^a-z0-9]+", "_", slug).strip("_")


class RecordingFeature(unittest.TestCase):
    def setUp(self) -> None:
        self.home = Home(claude=False)
        self.addCleanup(self.home.cleanup)
        self.now = "2026-11-10T06:00:00"
        env = dict(self.home.env, FDE_COACH_NOW=self.now)
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.paths = Paths()

    def _record(self, key: str) -> dict:
        session = {"date": "2026-11-10", "day_number": 42,
                   "deck_path": "/tmp/deck.pptx", "show_path": "/tmp/deck.pptx"}
        return practice._record_once(session, load_config(self.paths), self.paths, practice.spec_for(key))

    def test_both_audio_practices_record_without_ffmpeg(self):
        # Given the default settings and no FFmpeg tools on the path
        with mock.patch.object(practice.audio.shutil, "which", return_value=None), \
                mock.patch.object(macos, "quicktime_start_audio_recording",
                                  wraps=macos.quicktime_start_audio_recording) as start:
            for key in ("pronunciation", "legato"):
                with self.subTest(practice=key):
                    start.reset_mock()
                    # When pronunciation and legato record their audio
                    result = self._record(key)
                    # Then QuickTime saves an M4A file for each practice
                    start.assert_called_once()
                    self.assertTrue(result["ok"], result.get("error"))
                    self.assertEqual(result["method"], "quicktime:dry-run")
                    recorded = Path(result["audio"])
                    self.assertEqual(recorded.suffix, ".m4a")
                    self.assertEqual(recorded.parent.name, key)
                    self.assertGreater(recorded.stat().st_size, 0)

    def test_old_recorder_settings_cannot_restore_ffmpeg_capture(self):
        # Given a config file with the old recorder and microphone settings
        cfg = json.loads(self.paths.config.read_text(encoding="utf-8"))
        cfg["recording"]["audio_recorder"] = "ffmpeg"
        cfg["pronunciation"]["audio_device"] = "Old microphone"
        cfg["legato"]["audio_device"] = "Old microphone"
        self.paths.config.write_text(json.dumps(cfg), encoding="utf-8")
        # When legato records and an unrelated setting is saved
        result = self._record("legato")
        self.home.run("config", "--set", "legato.start_level=2", now=self.now)
        # Then QuickTime records and the saved config no longer lists the old settings
        self.assertTrue(result["ok"], result.get("error"))
        self.assertEqual(result["method"], "quicktime:dry-run")
        saved = json.loads(self.paths.config.read_text(encoding="utf-8"))
        self.assertEqual(saved["legato"]["start_level"], 2)
        self.assertNotIn("audio_recorder", saved["recording"])
        self.assertNotIn("audio_device", saved["pronunciation"])
        self.assertNotIn("audio_device", saved["legato"])

    def test_the_recorder_option_cannot_be_set_again(self):
        # Given QuickTime is the only supported recorder
        # When the learner tries to set the old recorder option
        proc = self.home.run("config", "--set", "recording.audio_recorder=ffmpeg", now=self.now, check=False)
        # Then the CLI rejects it and explains where to select the microphone
        self.assertEqual(proc.returncode, 2, proc.stdout)
        self.assertIn("Select the microphone in QuickTime Player", proc.stdout)

    def test_a_failed_quicktime_start_leaves_the_practice_unrecorded(self):
        ctx = SimpleNamespace(paths=self.paths, cfg=load_config(self.paths))
        spec = practice.spec_for("pronunciation")
        # Given QuickTime cannot start an audio recording
        with mock.patch.object(macos, "quicktime_start_audio_recording", return_value=False), \
                mock.patch.object(practice, "_run_show", return_value=0.0) as show, \
                mock.patch.object(macos, "quicktime_stop_audio_save") as save, \
                mock.patch.object(macos, "dialog", return_value="Later") as dialog:
            # When the learner starts a pronunciation session and declines to retry
            result = practice.run_session(ctx, spec, offer_next=False)
        # Then the coach reports the QuickTime error without playing the deck or marking the practice recorded
        self.assertFalse(result["ok"])
        self.assertIsNone(result["audio"])
        show.assert_not_called()
        save.assert_not_called()
        self.assertIn("QuickTime Player could not start", dialog.call_args.args[0])
        self.assertIn("fde-coach doctor", dialog.call_args.args[0])
        session = practice.history(self.paths, spec, ctx.cfg).get(practice.period(spec))
        self.assertFalse(session["recorded"])

    def test_a_failed_quicktime_save_leaves_the_app_open(self):
        # Given QuickTime starts recording but cannot save the take
        with mock.patch.object(macos, "quicktime_stop_audio_save", return_value=(False, "save-failed")), \
                mock.patch.object(macos, "quit_app") as quit_app:
            # When a pronunciation session ends
            result = self._record("pronunciation")
        # Then the coach reports the save failure and leaves QuickTime open so the learner can save the take
        self.assertFalse(result["ok"])
        self.assertIsNone(result["audio"])
        self.assertIn("QuickTime Player could not save", result["error"])
        quit_app.assert_not_called()

    def test_the_last_failed_take_does_not_offer_try_again(self):
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)
        ctx = app.Ctx()
        # Given QuickTime cannot start a recording
        failed = {"ok": False, "error": "no video file was saved", "video": None}
        with mock.patch.object(recorder, "record", return_value=failed) as take, \
                mock.patch.object(macos, "quicktime_start_audio_recording", return_value=False) as audio_take, \
                mock.patch.object(macos, "dialog", return_value="Try again") as dialog:
            sessions = {"impromptu": (lambda: app.run_session(ctx), take),
                        "pronunciation": (lambda: practice.run_session(ctx, practice.spec_for("pronunciation"),
                                                                       offer_next=False), audio_take)}
            for name, (run, takes) in sessions.items():
                with self.subTest(practice=name):
                    dialog.reset_mock()
                    # When the learner picks Try again after a failed impromptu or audio session
                    result = run()
                    self.assertFalse(result["ok"])
                    self.assertEqual(takes.call_count, 2)
                    first, last = (call.args[2] for call in dialog.call_args_list)
                    # Then the first message offers Try again
                    self.assertEqual(first, ["Later", "Try again"])
                    # And the message after the second take offers only what the coach will do
                    self.assertEqual(last, ["Later"])
                    self.assertEqual(dialog.call_args.args[3], "Later")

    def test_every_scenario_has_one_test_and_back(self):
        wanted = {scenario_test_name(s) for s in scenarios()} | {"test_every_scenario_has_one_test_and_back"}
        have = {n for n in dir(self) if n.startswith("test_")}
        self.assertEqual(wanted - have, set(), "scenarios without a test")
        self.assertEqual(have - wanted, set(), "tests without a scenario")


if __name__ == "__main__":
    unittest.main()
