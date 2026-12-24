# Pronunciation practice (the pen method): implementation plan

This is the original plan for the practice, which shipped in September 2026. Three things have changed since:

- **The text comes from books.** Since v3 the paragraph comes from the public-domain passage library by default
  (`pronunciation.paragraph_source=library`). The coach picks a verbatim passage that contains due words and shows
  hand-written coach notes. Claude only annotates words that have no notes
  (`references/pronunciation_annotation.md`). The Claude-written paragraph described below is still available as
  `paragraph_source=claude`.
- **The session uses the shared engine.** `fdecoach/practice.py` now runs the flow for every practice except impromptu.
- **Audio gets no clean-up.** `audio_clean_preset` is `none` by default.

Pronunciation was the second daily practice, built beside the impromptu session. It has the same architecture, the same
CLI and the same install. The impromptu flow at 05:30 did not change, except for one optional prompt when it ends.

## Goal

Every day at 05:45 the coach builds a 7-slide deck that advances by itself and trains the words the learner finds hard to
pronounce. QuickTime records **audio only** while the slides run, and the coach always keeps the .m4a. FFmpeg combines
the slides and the voice into an MP4, which uploads to YouTube as a private video.

## Session flow (all durations configurable)

| # | Slide | Seconds | What it shows |
|---|---|---|---|
| 1 | Intro | 10 | "Pronunciation practice, Day N" and the pen-method instructions |
| 2 | Warm-up words | 45 | 5 or 6 target words with a respelling, the stressed syllable in caps and a one-line tip. The learner says each one twice |
| 3 | Round 1 | 60 | The paragraph with the target words in bold blue, read without the pen |
| 4 | Round 2 | 75 | The same paragraph with the cue "Pen between teeth. Over-articulate." |
| 5 | Round 3 | 60 | The same paragraph with the cue "Pen out. Slow and clear." |
| 6 | Words again | 30 | Each word slowly, then at normal speed |
| 7 | Closing | none | The slide stays until the learner closes it |

The session lasts 280 seconds. `min_audio_seconds` is 180 by default, and a shorter recording asks whether to keep it or
try again, as the impromptu recorder does. The paragraph text is 28 to 32 pt.

## New modules

| File | What it does |
|---|---|
| `fdecoach/pronounce.py` | It keeps the word pool and schedules words like flashcards. A hard word is due tomorrow. Each easy answer doubles the gap (1, 2, 4, 8 days), and a word retires after 4 easy answers in a row. It generates the content with headless `claude -p` and `references/pronunciation_design.md` as the rubric. It checks the paragraph: 90 to 140 words, every target word at least twice, no past paragraph repeated, and an FDE or work setting. It asks once more on a failure, then uses `assets/pronunciation_bank.json`, which has about 50 paragraphs with one sound pattern and one scenario each. |
| `fdecoach/pronounce_deck.py` | It builds the 7-slide deck with the helpers in `deck.py` (`_text`, `_rect`, `_timer`, `set_transition`, `set_auto_animations`, the notes-master fix and the .ppsx play copy). It also draws each slide as a 1920×1080 PNG with Pillow for the video, in the same blue Calibri style. |
| `fdecoach/pronounce_session.py` | It runs the session under the shared `session` lock. It checks the deck, starts a QuickTime **audio** recording and runs the slide show. It stops and saves the `.m4a`, using the same macOS 26 sidecar recovery as the video. It checks the length, asks "which words felt hard?", updates the schedule and marks the day recorded. Then it cleans up the audio, builds the video, uploads it to YouTube, adds it to an optional playlist and deletes the calendar alert. |
| `fdecoach/audio.py` | It cleans up audio with FFmpeg, with the presets `light` (denoise and loudness) and `none`, and checks that FFmpeg exists. |

## Changes to existing modules

- `config.py` gets the `pronunciation` defaults (times, durations, `words`, `focus_sounds`, `min_audio_seconds`,
  `audio_clean_preset`), `youtube.pronunciation_playlist_id` and `Paths.pron_state`.
- `state.py` gives `History` an optional file argument. Pronunciation keeps its own `state/pronunciation.json`, and the
  streak logic does not change.
- `macos.py` gets `quicktime_start_audio_recording`, `quicktime_stop_audio_save` (with sidecar helpers for `Audio
  Recording.m4a`), `choose_from_list` for a multi-select dialog, and `quicktime_audio_check` for the doctor.
- `scheduler.py` gets a third agent, `com.fdecoach.pronounce`. It runs `pronounce daily` at `pronunciation.daily_time`
  (default 05:45) and is installed and removed with the others.
- `gcal.py` lets `event_id` and `build_event` take a prefix and a title. Pronunciation events use ids such as
  `fdepron20260929`, because Google allows only a to v and 0 to 9. They have their own runtime key.
- `youtube.py` gets an `add_to_playlist` helper. The scopes were already granted.
- `app.py` asks "Pronunciation practice next? (5 min)" after the impromptu session is marked recorded. `status()` reports
  both streaks. The 05:45 agent asks only when the session lock is free.
- `fde_coach.py` gets `pronounce session`, `generate`, `status`, `history`, `daily` and `words` (`--add`, `--remove`).
  The doctor checks QuickTime audio recording and FFmpeg.

## Video assembly

Pillow draws each slide as a PNG. FFmpeg's concat demuxer joins them with the slide durations, shifted by the measured
gap between the start of the audio and the start of the show. The video uses `libx264 -tune stillimage -pix_fmt yuv420p`
and AAC at 192 kbit/s, and its length equals the audio length. If FFmpeg is missing, the coach keeps the .m4a, skips the
upload and notifies once with the fix (`brew install ffmpeg`).

## YouTube

The title is "Pronunciation · Day N · DATE". The description has the paragraph, the target words with respellings and
the chapters (Warm-up, Round 1, Round 2 with pen, Round 3, Words again). The video is private. An optional playlist comes
from `youtube.pronunciation_playlist_id`.

## Failure policy

A failure in any step never breaks a streak, and the coach always keeps the .m4a. The day is marked recorded as soon as
the audio exists. The coach logs video and upload failures, and `pronounce upload` tries them again.

## Tests (all existing tests must still pass, unchanged)

- Unit tests cover paragraph validation (length, two uses of each word, novelty), word scheduling (1, 2, 4, 8 days,
  retirement after 4, the reset after a hard answer) and the event id format `[a-v0-9]+`.
- A dry-run end-to-end test generates a session, records it with a fake .m4a and a fake mp4, marks it recorded, and
  uploads it to a dry-run YouTube.
- A real FFmpeg test builds a video from synthetic audio and slides and checks that its length matches the audio. It is
  skipped when FFmpeg is missing.
- `fake_claude.py` answers pronunciation prompts when the rubric asks for one.

## Docs

SKILL.md gets a row for "pronunciation practice", "pen method" and "add a hard word". The README gets a section. The
troubleshooting guide gets entries for a missing FFmpeg, the audio save sidecar and an agent that is not loaded.
