# Weekend Stage: design

Weekend Stage is a weekly practice on camera. It runs on Saturday at 08:00, with Sunday at 08:00 for a missed Saturday,
and counts its streak in weeks. It uses the shared practice engine (`fdecoach/practice.py`) with `media="video"` and
`cadence="weekly"`. QuickTime records the camera while a timed deck runs, and the recording uploads as private without
any editing.

## What it trains

Learning a whole talk by heart trains memory. For executive meetings and interviews the learner needs delivery, so each
weekend they take one delivery move from a speaker and use it on their own material:

1. **Study for about 25 minutes, off camera.** The learner watches one segment of 2 to 4 minutes from a famous TED talk
   three times. The first time they follow the structure. The second time it is muted, and they watch stance, hands and
   eye line. The third time their eyes are closed, and they listen for pace, pauses, pitch and stress. They write a beat
   sheet of 5 to 7 keywords, with `/` for a pause and CAPS for stress. Then they speak along with the segment twice,
   wearing headphones.
2. **Record three takes in about 10 minutes.** Take A mirrors the segment. Take B uses the same move on the learner's own
   FDE material, for the listener on the slide. Take C adds a twist that stays hidden until its slide.
3. **Review for about 15 minutes, outside the tool for now.** The learner watches Take A beside the original in two
   windows and picks one fix for next weekend.

## The curriculum (`assets/talks.json`)

There are ten talks on ten subjects, ordered from easiest to hardest, in four phases:

| Phase | Weeks | Speakers |
|---|---|---|
| Find your voice | 1 to 3 | Cutts, Okamoto, Treasure |
| Structure and persuasion | 4 to 6 | Sinek, Pink, Rosling |
| Story and connection | 7 to 9 | Robinson, Brown, Adichie |
| Gravitas | 10 | Stevenson |

After week 10 the cycle starts again.

Each talk has its title, speaker, event, year, length, subject and ted.com page, TED's embed URL
(`https://embed.ted.com/talks/lang/en/<slug>`) and an optional TED YouTube link. The coaching fields are the **move to
steal**, three **watch-for** notes, the **segment** (a label, with start and end times where known), the length of Take
A, **Take B** (listener, what they care about, prompt, seconds) and **Take C** (twist, seconds).

`stage.validate_catalogue()` refuses a transcript field, a non-TED link, a missing segment, Take B or Take C, and coach
notes longer than 60 words. `test_stage.py` runs it.

## Licence (TED's usage policy)

TED talks are CC BY-NC-ND 4.0. You may share them unchanged, with credit, for non-commercial use. TED asks you to use its
embeddable player and does not allow scraping. Transcripts may be used only beside the video under the same licence. The
coach follows four rules:

* **It links and never copies.** The catalogue keeps links, times and delivery notes in our own words. It has no
  transcript and no downloaded audio or video.
* **The prep page embeds TED's player** and links to the transcript on ted.com.
* **Nothing from TED reaches an upload.** The upload is the camera recording. The learner wears headphones while
  speaking along, so TED audio stays out of the microphone. The description credits the talk (`© TED Conferences, LLC,
  licensed CC BY-NC-ND 4.0. Original: <url>`) and says that the video contains no TED audio or video.
* **Take A stays private,** because it is a performance of the speaker's words. Take B is entirely the learner's own
  content.

## Session (all lengths come from the talk except the intro and the resets)

| # | Slide | Seconds | What the learner does |
|---|---|---|---|
| 1 | Intro | 15 | Sees the week, phase, talk, the move to steal and the week streak |
| 2 | Take A · Mirror | the talk's `take_a_seconds` (120 to 240) | Performs the segment from the beat sheet. "Wrap up" appears 20 seconds before the end |
| 3 | Reset | 20 | Breathes out. Take B is next |
| 4 | Take B · Make it yours | `take_b.seconds` (150, or 300 for week 10) | Uses the same move on the prompt. The slide shows `TO <listener> · cares about ...` |
| 5 | Reset | 20 | Breathes out. Take C is next and still hidden |
| 6 | Take C · Pressure | `take_c.seconds` (45 to 120) | Answers the twist |
| 7 | Closing | none | Sees the review cue and the TED credit |

The YouTube chapters are Intro, Take A, Take B and Take C. Each reset belongs to the chapter of the take before it.
`stage.min_video_seconds` (240) is the shortest recording that the coach keeps without asking.

## Weekly cadence

The coach files a session under the Saturday of its Monday-to-Sunday week (`state.period_start`), so a Sunday or midweek
recording counts for the same weekend. `weekly_streaks` counts consecutive weekends, and the streak stays alive until
Sunday night. The calendar alert for an unrecorded weekend is on its Sunday at `google_calendar.event_time`.

## Segments

Week 1's segment is the whole talk (0:00 to 3:10). The other talks have a label. The learner finds the times on the
first watch and saves them with `fde-coach stage segment --start M:SS --end M:SS`. `state/stage.json` stores them per
talk under `segments`. The coach then rebuilds an unrecorded deck for that talk so Take A shows the times.

## Settings (`fde-coach config --set stage.KEY=VALUE`)

`enabled`, `days` (`["Sat","Sun"]`), `time` (08:00), `intro_seconds`, `reset_seconds`, `wrap_up_cue_seconds`,
`min_video_seconds` and `open_prep_when_ready`. Changing `days` or `time` reinstalls the schedule.
`youtube.stage_playlist_id` adds the videos to a playlist.

## Files

`assets/talks.json` has the curriculum. `stage.py` has the catalogue, week, segments and credit. `stage_deck.py` builds
the deck and `stage_prep.py` the prep page. `stage_session.py` has the spec, the YouTube description and the public API.
State is in `~/FDE-Impromptu/state/stage.json`, prep pages are in `~/FDE-Impromptu/stage/` and videos are in
`~/Movies/FDE-Impromptu/stage/`. The launchd agent is `com.fdecoach.stage`. Calendar event ids are `fdestageYYYYMMDD`,
with the date of the weekend's Saturday.

## Not built yet

* **Fewer notes over time.** The notes on screen shrink from 7 keywords to 5, 3 and 0. From week 7 only the first take
  counts. A six-line rubric produces one fix, which shows on next weekend's intro. Three hard words a week go into the
  pronunciation pool.
* **Feedback on the takes.** Local transcription of the learner's own takes gives words per minute, fillers and pauses
  against their week-1 numbers, on a trend page. One weekday impromptu slot repeats the week's move.
