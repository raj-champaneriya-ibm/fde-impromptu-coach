# Legato practice: design

Legato runs at 06:00 with its own streak, reminders and calendar alerts. It uses the shared practice engine in
`fdecoach/practice.py`. QuickTime Player records the voice while the timed deck runs. FFmpeg combines the slides with
the saved audio into an MP4 for a private YouTube upload.

## What it trains

*Legato* is a music term that means "tied together". In legato speech each word runs into the next. The opposite is
*staccato*, where words arrive one by one. Listeners hear choppy speech as hesitant or nervous, and joined phrases with
planned breaths as calm. Three habits make legato speech:

1. **Breathe at phrase boundaries only.** One breath carries a whole phrase, and the voice does not stop inside it.
2. **Link words.** A word that ends in a consonant sound passes that sound to the next word when that word begins with a
   vowel sound. "Turn it off" becomes *tur-ni-toff*, and "an hour" becomes *a-nour*. There is no glottal stop and no
   gap.
3. **Keep a steady tone.** Chanting on one note (intoning) makes every gap audible, so the middle read uses it.

## Session (defaults, all configurable under `legato`)

| # | Slide | Seconds | What the learner does |
|---|---|---|---|
| 1 | Intro | 10 | Sees the day, the streak, the flow level and the credit for today's passage |
| 2 | Breath and hum | 30 | Exhales, takes a low breath, hums for 8 counts, opens to "mah" and glides *may-mee-my-moh-moo*, twice |
| 3 | Linking drill | 45 | Says 4 to 6 joins taken from today's passage, each one slowly and then at speed |
| 4 | Read 1, phrase map | 60 | Reads the passage with `/` breath marks, `//` at sentence ends and joins underlined |
| 5 | Read 2, intone | 60 | Chants the same marked text on one note, with no gaps |
| 6 | Read 3, speak it | 60 | Reads the clean text in a natural voice |
| 7 | Respond | 45 | Answers one prompt about the passage, such as agree or disagree, retell it, or apply it at work. "Wrap up" appears at 0:35 |
| 8 | Closing | none | Sees the full credit (author, work, year, section, translator, source link) and a closing question about the passage |

The session lasts 310 seconds. `min_audio_seconds` is 180. A shorter recording asks whether to keep it or try again.
After recording, a dialog asks "How did the flow feel?" with the buttons **Choppy**, **Mostly smooth** and **Smooth**.
Then an optional list asks "Anything about today's passage?" with the choices Too easy, Too hard, Read it recently and
Not useful. `passages.ask_feedback` turns the list off, and `fde-coach legato passage --flag` does the same later.

## Reading marks (computed, never generated)

`fdecoach/legato.py` computes every mark from the verbatim text:

* **Breath groups.** A breath comes after a semicolon, a colon or an em dash once the group has 3 or more words, and
  after a comma once it has 5 or more. `//` marks every sentence end. A group over 14 words splits at the conjunction or
  preposition nearest the middle, such as *and, but, that, which, when, because, of, to* or *with*.
* **Links.** Inside a breath group, word A links to word B when A ends in a consonant sound and B starts with a vowel
  sound. A silent final *e* counts as a consonant ending (*make, there*), and *-gh* does not (*though*). A silent *h*
  counts as a vowel start (*hour, honest*), and *one, use, uni-* and *eu-* do not. Links never cross punctuation.
* **Linking drill.** The coach scores runs of linked words by length and content and skips trivial pairs such as *is a*.
  It shows up to 6 of them in text order.
* **Flow respelling** (*tur-ni-toff*). The coach writes one only when every join is a simple consonant (b d f k l m n p
  r t v z, doubled letters, *ck*) and the shortened words stay readable (5 letters or fewer, no silent *gh*). Otherwise
  the slide says "say it as one word". These are coaching cues based on spelling, not phonetics.

A test rebuilds every library passage from its marked tokens and requires an exact match with the original text. The
marks never change the words.

## Choosing the passage and the flow level

* **One reading history** covers legato and pronunciation (`library.read_log` reads both state files).
  `library.choose` takes the first tier that has a passage:

  | Tier | Passages |
  |---|---|
  | T0 | Never read in either practice |
  | T1 | Never read here, and last read anywhere at least 30 days ago (`passages.cooldown_days`) |
  | T2 | Past the 30 days, and at least 60 sessions since the last read here (`passages.recent_sessions`) |
  | T3 | Past the 30 days |
  | T4 | The rest |

  Inside a tier, the passages this practice has served least come first. A passage flagged too easy or too hard waits
  behind the others. The authors of the last 4 reads in either practice are skipped when possible. Then the nearest flow
  level wins. "Read it recently" keeps a passage out of both practices for 120 days and "Not useful" for 365
  (`passages.exclude_days`). Sessions record `selection.tier`, which is `pinned` for `--passage`.
* **Replacing a passage.** `generate --replace` lists the old passage in the session's `replaced`, where it counts as
  served. The coach never picks it again that day.
* **Flow level.** A passage has level 1, 2 or 3 by its average sentence length: under 17 words, up to 26, or longer.
  The learner starts at `start_level` 1. *Choppy* steps the level down at once and *Smooth* steps it up. After
  `sessions_per_level` 7 sessions at one level it steps up by itself, but never while a *Choppy* is among the last 3
  taps. `fde-coach migrate` keeps an existing learner's level (`flow` in legato.json).
* **Response prompt.** `assets/legato_prompts.json` has 42 prompts, in 7 types and 3 levels. The coach picks one that has
  not appeared in the last `prompt_cooldown_sessions` 14 sessions, at the level nearest the flow level, and avoids
  yesterday's type when possible. Sessions store `response_prompt_id`.
* **Themes.** `legato.themes` narrows the choice to `speaking`, `story`, `reflection`, `india`, `nature` or a theme given
  to imported books. An unknown theme never leaves the choice empty.
* **Choosing by hand.** `legato generate --replace --passage ID` picks one passage before recording.

## Settings (`fde-coach config --set legato.KEY=VALUE`)

- `enabled`, `daily_time` (06:00), `prompt_after_pronunciation`, `themes`, `include_user_passages`, `start_level`,
  `sessions_per_level`, the seven `*_seconds`, `min_audio_seconds` and `prompt_cooldown_sessions`.
- `audio_clean_preset` is `none`, because legato audio gets no treatment.
- `passages.cooldown_days`, `passages.recent_sessions`, `passages.exclude_days` and `passages.ask_feedback` apply to both
  audio practices.
- `youtube.legato_playlist_id` adds the videos to a playlist.

Select the microphone in QuickTime Player. The practice has no setting for it.

## Files

`legato.py` has the content and the marks. `legato_deck.py` builds the deck and the 1920×1080 frames.
`legato_session.py` has the spec, the feedback and the YouTube description. State is in
`~/FDE-Impromptu/state/legato.json`, and audio and video are in `~/Movies/FDE-Impromptu/legato/`. The launchd agent is
`com.fdecoach.legato`, and calendar event ids are `fdelegatoYYYYMMDD`.
