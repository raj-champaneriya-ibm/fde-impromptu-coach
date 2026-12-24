# FDE Impromptu Coach: design plan

This is the design history of the coach from v1 (September 2026) to v7 (October 2026). It records the plan, the risks
found while checking it, and the fixes. `CHANGELOG.md` has every later change. The other files in this folder describe
how each practice works now.

## 1. Goal

The coach runs a daily practice that builds impromptu communication and leadership skills for a Forward Deployed
Engineer (FDE) role. Every morning the learner gets five questions they have never seen, one per slide and 60 seconds
each. They record a video of about 5 minutes with macOS's built-in QuickTime Player, and the video uploads to YouTube as
a private video. Reminders protect the streak.

## 2. Plan v1 (as requested)

1. A Claude Code skill generates a .pptx with a plain blue theme in Calibri.
2. It has 5 impromptu questions, one per slide, with a 1-minute timer and auto-advance.
3. A history file tracks past questions, so every day is new and harder.
4. A macOS schedule runs the skill daily at 05:30.
5. The deck opens by itself when it is ready.
6. The learner records with the default recording app, and the video uploads to YouTube as private.
7. If the recording is missed, the coach reminds the learner.
8. The skill ships as a zip for Claude Code on macOS.

## 3. Risks found in v1 and their fixes

| # | Risk in v1 | Why it matters | Fix in v2 |
|---|-----------|----------------|-----------|
| 1 | A timer in PowerPoint needs animation XML, and auto-advance can drift from it | The timer must end when the slide changes | The timer is a 60-second linear wipe of a progress bar, and the slide also advances after 60 seconds. PowerPoint waits for automatic animations, so both end together |
| 2 | Google Slides ignores the advance timing of each slide | The learner wants the deck to work in Google Slides | The deck uses only plain shapes, text and notes, which import without changes. The guide says to use **Slideshow > Auto-play > every minute** there |
| 3 | A script cannot start a screen recording (⌘⇧5) reliably, and a screen recording has no face | Body language is part of communication, and automation is a goal | QuickTime's **New Movie Recording** (camera and microphone) can be scripted. The questions and YouTube chapters go into the video description, so a viewer can follow the video |
| 4 | The Mac may be asleep or closed at 05:30 | launchd would skip the job without a message | launchd runs missed calendar jobs on wake. A 15-minute reminder agent also builds the deck if it is missing. A `pmset` wake schedule is optional |
| 5 | A headless Claude Code call can fail because the Mac is offline after waking, the login expired or a usage limit was reached | The streak would break because of a tool | Claude writes the questions first. A bank of 132 FDE questions with constraint twists takes over when it fails. The coach always builds a deck |
| 6 | macOS privacy prompts for the camera, the microphone and automation block an unattended job | The job waits when nobody is there | The installer triggers every permission prompt through launchd while the learner is present |
| 7 | While the YouTube OAuth app is in "Testing", its refresh token expires after 7 days | Uploads would stop every week without a message | The set-up guide moves the OAuth app to "In production". An auth error shows a notification that says how to sign in again. Failed uploads are queued and tried again |
| 8 | Unverified YouTube API projects can upload only private videos | It could look like a limitation | Private is the requirement, so the project needs no audit |
| 9 | Writing to ~/Documents or ~/Desktop from launchd triggers privacy blocks, and QuickTime is sandboxed | Saves would fail | Data is in `~/FDE-Impromptu` and videos are in `~/Movies/FDE-Impromptu`, where QuickTime can write |
| 10 | "Harder every day" needs a definition | Questions would stop getting harder | Levels 1 to 5 rise every N completed sessions. The five questions of a day sit at L, L, L+1, L+1 and L+2. Constraint twists start at level 3, and framework hints disappear after level 2. One tap after a session ("too easy" or "too hard") shifts the level |
| 11 | A missed recording is noticed only at night | The streak would be lost | Dialogs appear at set times with a sound. An Apple Reminders item syncs to the iPhone. The learner can snooze, and the final dialog says that it is the last reminder |
| 12 | Saving a QuickTime recording with AppleScript fails on some macOS versions | A recording could be lost | The coach tries to save, then to export at 1080p, then at 720p, and checks the file size and duration. If all fail, it tells the learner to press ⌘S and finishes when the file appears in the folder |
| 13 | A reminder and a manual start could start two sessions at once | The day would be recorded twice | File locks cover generation, prompts and sessions |

## 4. Plan v2 (implemented)

### Components

- `SKILL.md` tells Claude Code how to use the skill: generate, write fresh questions, start sessions, show the status, set
  up and troubleshoot.
- `scripts/fde_coach.py` is the CLI. It works with Python 3.9 and later, including the macOS system Python.
- `scripts/fdecoach/` has the modules: `config`, `state` (history, streak, locks), `questions` (bank, novelty, Claude
  generation), `deck` (python-pptx and animation XML), `macos` (osascript for notifications, dialogs, PowerPoint,
  QuickTime and Reminders), `recorder` (session flow), `youtube` (OAuth and resumable private upload) and `scheduler`
  (launchd agents).
- `assets/question_bank.json` has 12 FDE competencies with 11 questions each, at difficulty 1 to 5, and the constraint
  twists.
- `references/question_design.md` is the rubric that Claude uses, interactively and headless.
- `install.sh` and `uninstall.sh` handle the venv, the dependencies, the data folders, the launchd agents and the
  permission prompts.

### Daily flow

1. **05:30.** launchd runs `fde-coach daily`. It builds today's 5 questions with Claude, or from the bank if Claude
   fails, and checks them against the history. It builds the `.pptx` and a `.ppsx` play copy, opens the deck in
   PowerPoint, notifies the learner, adds a reminder that syncs to the iPhone, and asks "Start now?".
2. **Start.** The learner clicks the button, opens `Start Practice.command` or asks Claude. The QuickTime recording
   starts, then the slide show runs a 10-second intro and five 60-second questions. The recording stops and saves by
   itself, and the streak updates. The video uploads to YouTube as private with the chapters and the questions in the
   description, and a notification shows the link.
3. **Every 15 minutes.** launchd runs `fde-coach remind`. It builds a missed deck, reminds the learner until the day is
   recorded, and tries failed uploads again.

### Deck spec

The deck is 16:9 with a white background, navy text, a blue accent and Calibri throughout. The intro shows the day, the
date, the level, the streak and a 10-second countdown bar. Each of the 5 question slides shows a label, the competency,
difficulty dots, the question, an optional constraint, a hint that disappears at higher levels, a 60-second progress bar
with marks at 0:15, 0:30 and 0:45, and a "Wrap up" cue at 0:45. The speaker notes hold the coaching notes. The closing
slide lists the day's questions for review.

### Validation plan

- **Skill.** `quick_validate.py` checks the frontmatter and the naming. A walkthrough of `SKILL.md` covers each workflow.
- **Python.** The code compiles for Python 3.9 and passes pyflakes. Unit tests cover novelty, streak, level, slot
  planning, parsing of Claude's output and the bank fallback. A dry run covers `daily`, `session` and `remind` from end
  to end with a fake `claude` binary.
- **Deck.** The files pass OOXML schema validation. The slides are rendered to images and inspected. The timing XML has
  the 60-second wipe, the 45-second cue and the 60-second advance.
- **launchd and shell.** `plistlib` writes the plists and reads them back. The shell scripts pass `bash -n` and
  shellcheck.

## 5. Changes made while building v2.1

| Found during the build | Change |
|---|---|
| Opening the deck at 05:30 shows every question in PowerPoint's thumbnail pane | The deck opens in Normal view with the thumbnail pane collapsed (`viewProps.xml`). `status`, `generate` and `history` hide today's questions until they are recorded |
| A session of about 5.5 minutes is longer than a Claude Code tool call should block | `fde-coach session --detach`. Uploads always run in a detached process |
| Questions that Claude writes in a Claude Code chat are spoilers too | The default stays headless, and `generate --brief "..."` steers the topic without showing the questions. Writing by hand happens only on request |
| The learner wants questions about their own work | The `learner_context` setting and the `--brief` for a day go into the generation prompt |
| A recording made outside the automation, on a phone or in QuickTime, should count | `fde-coach complete --video PATH` and `--no-video` |
| Several reminder times pass while the Mac sleeps | Only one prompt appears per tick, and all due times are marked as fired. The coach does not ask again within 30 minutes |
| The learner has no iPhone, so Apple Reminders does not reach them away from the Mac | Google Calendar "missed practice" events use the calendar.events scope and the same OAuth client. Each unrecorded day has one, for today and the next 2 days, with 4 popup alerts and 1 email. Recording deletes the day's event, so alerts come only on missed days and arrive when the Mac is off |
| Tests on the learner's Mac must never call the real Claude CLI, launchctl, the camera or YouTube | `FDE_COACH_DRYRUN`, `FDE_COACH_NO_CLAUDE_DISCOVERY`, `FDE_COACH_AGENTS_DIR` and an isolated data folder |

## 6. v3: legato practice and human-written passages

The request was to add a legato practice (smooth, connected speech) and to use paragraphs by human writers from free
books instead of AI-generated text.

| Change | Detail |
|---|---|
| Passage library | It has 56 verbatim passages from 34 works published before 1929, whose authors and translators died before 1956. The sources are Standard Ebooks and Project Gutenberg. Each passage has a credit with a link, a theme, a level and 5 hand-written pronunciation notes (280 words in total). `scripts/tools/build_passage_library.py` builds, verifies and reviews them. Learners add books with `library import-gutenberg` and `library import-file` |
| Legato practice | It runs at 06:00 with its own streak: breath and hum, a linking drill from the passage, a phrase map with `/` breaths and underlined joins, an intoned read, a clean read and a 45-second impromptu response. The coach computes the marks from the text. The flow level from 1 to 3 follows a Choppy or Smooth tap (`references/legato_design.md`) |
| Pronunciation | `paragraph_source=library` is the default. The coach picks a passage that contains due words, and Claude annotates only the words that have no notes. The slides and the YouTube description show the credit. The Claude-written paragraph stays as `paragraph_source=claude` |
| Shared engine | `practice.py` builds, records, makes the video, uploads, and handles the calendar and status for every audio practice from a spec. `pronounce_session` keeps its public API |
| Chained sessions | Impromptu asks "Pronunciation next?" and pronunciation asks "Legato next?". Each runs in the same process after the previous session releases its lock |

The review of v2 found these bugs, and v3 fixed them:

| # | Bug | Fix |
|---|---|---|
| 1 | The "Pronunciation practice next?" prompt never appeared. It checked `lock_is_held("session")` while the same session held the lock, and a new session would have hit that lock too | The coach asks after the lock is released and runs the next session in the same process |
| 2 | `uninstall.sh` removed only two of the three agents, so `com.fdecoach.pronounce` kept running at 05:45 | It removes every agent |
| 3 | `calendar-sync --clear`, `google_calendar.enabled=false` and the uninstaller left the pronunciation alerts in Google Calendar | `calendar-sync` covers every practice, and the 15-minute tick keeps the audio practices' alerts up to date |
| 4 | Pending pronunciation uploads were never listed. `History.pending_uploads` looks for `video_path`, and audio sessions have `audio_path` | `practice.pending_uploads` reads both. The tick tries failed uploads again, up to `youtube.max_attempts` times |
| 5 | `youtube.add_to_playlist` used `build` without importing it. The NameError was swallowed, so playlists never filled | The import was added |
| 6 | `pronounce history` showed today's paragraph before recording, although the deck hides it | It is hidden until recorded, and `--reveal` shows it |
| 7 | `pronounce status` printed "Today ():", because the status had no date | The date is included |
| 8 | The footer of the warm-up slide overlapped the timer label | The footer moved above it |

## 7. v7: exec slots and the exec answer key

The request came from a senior architect's feedback. The learner answered executives and account leaders the way they
answer technical peers, with deep, well-reasoned answers. Those listeners need what has to happen, or has happened, and
an offer to go into detail. After each session the learner also wanted model answers, to learn the correct response.

| Risk found while designing | Fix |
|---|---|
| The question text only implied its listener, so the learner did not choose how to speak before answering | Every question has `audience`, `listener` and `cares`, and the slide shows `TO CFO · cares about ...` |
| "At least two exec slots" could fail offline without a message, because the bank ignored listeners | Exec slots prefer competencies with an unused bank question for that listener. The bank picker weighs the listener above the difficulty. 12 account-leader questions were added |
| Claude writes for any listener it likes | The slot names the listener. A mismatch is rejected and tried again, then filled from the bank. The other slots ask for a listener who is not an executive, so the exec count stays what the learner set |
| A 60-second window invites a technical walkthrough | Exec slides have a 25-second headline window, the exec shape on screen at every level and an "Offer, then stop" cue |
| Real conversations with executives have two turns, and the practice rehearsed only the first | A reply slide follows. "That's all I needed" trains stopping. "Biggest risk?" and "What do you need?" ask for one more level of detail |
| Slides of different lengths would break the recorder's stop time and the YouTube chapters | `deck.timeline` sets `session_seconds`, `chapters`, the prompts and the recorder |
| Model answers before recording spoil the surprise, and writing them after recording delays the page | A detached process writes them as soon as the session is marked recorded, while the learner gives feedback and does the audio practices. The page opens after the last practice, or when it is ready |
| Opening a browser between practices would take focus from the next slide show | `answers.present` runs after the last practice. A flag opens the page if the writing finishes later |
| Long, technical model answers would teach the wrong habit | The rubric and a validator require a headline of 4 to 18 words and an exec answer of 20 to 70 words, with moves that start with the headline and end with the offer. Rejected answers are tried again with the reasons |
| Offline mornings would get no answer key | The page still opens with the coach note and an empty exec shape. The 15-minute tick fills it in later, for a limited number of attempts, and notifies the learner |
| Reading a model answer is passive | "Say it back" blurs the answer, runs a 25-second bar, then shows the answer for comparison. The index page collects every one-breath line for revision |

## 8. Validation results at each version

- **v2.** The suite had 32 tests and also ran on Python 3.9. It covered novelty, bank integrity, streak and level maths,
  a 24-day run without repeats, parsing of Claude's output and every way Claude can fail. It covered the full daily flow
  from build to upload, reminders, snooze, the last reminder and quiet hours, a missed 05:30 run, replacing questions,
  building from hand-written questions, manual completion, the launchd plists and the YouTube metadata. The real
  `googleapiclient` upload request (private, resumable, retry on 503) and the Google Calendar requests (insert, 409
  restore, delete) ran offline.
- **v2 deck and scripts.** The deck passed OOXML schema validation and was rendered and inspected. The timing XML had the
  10-second intro, the 60-second wipe and advance, the 45-second cue and Use Timings on. The shell scripts passed
  `bash -n` and `shellcheck`. The code passed `py_compile` and `pyflakes`, and `vermin` reported Python 3.7 as the
  minimum version.
- **v3.** The suite had 84 tests, 26 of them new. They covered the library's integrity and sources, rebuilding every
  passage from its reading marks, the breath and link rules, legato from end to end, the flow level, rotation without
  repeats, chained offers, calendar coverage, pronunciation with and without Claude, imported passages and the length of a
  real FFmpeg video. Decks were rendered with LibreOffice and inspected, and `build_passage_library.py verify` matched
  56 of 56 passages.
- **v7.** The suite had 116 tests, 15 of them new, and passed on Python 3.13 and 3.9. Each Gherkin scenario in
  `scripts/tests/features/` has one test in `test_exec_mode.py`. Breaking the headline window, the reply slide or the
  word limit on purpose made its scenario fail. The slides were rendered with LibreOffice, and the answer key page in
  Chromium in light and dark mode.
- **What cannot be tested off a Mac.** The AppleScript calls into QuickTime, PowerPoint and Reminders, launchd loading and
  the macOS permission prompts are isolated in `macos.py` and `scheduler.py`. If one fails, the coach falls back to a
  guided manual path. `fde-coach doctor --warmup` checks them on the Mac.
