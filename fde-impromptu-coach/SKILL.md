---
name: fde-impromptu-coach
description: FDE Impromptu Coach for macOS is the umbrella skill for the daily speaking practices impromptu (05:30, five surprise on-camera questions with exec slots and an exec answer key), pronunciation (05:45, the pen method) and legato (06:00, connected speech). Pronunciation and legato read verbatim public-domain passages. It also covers the weekly Weekend Stage (a famous TED talk, three takes on camera) and the weekday Case Drill (a case story on camera, then follow-ups). Use for installing, configuring, scheduling or troubleshooting the routine; streaks, missed practice, reminders, calendar alerts and YouTube uploads; the passage library and adding a book; exec mode and answer key settings; making practice harder or easier; or any FDE communication or speaking-practice request, even if the user does not name the skill. The impromptu, pronunciation, legato, stage and case skills are shorter entry points to one practice each, and fde-learn is the learning track.
compatibility: macOS 12+ with Microsoft PowerPoint, QuickTime Player, Python 3.9+, GitHub Copilot or Claude Code, and optional Claude Code CLI for fresh question generation. YouTube upload needs a Google Cloud OAuth desktop client.
---

# FDE Impromptu Coach

The impromptu practice is a daily five-minute speaking session on camera. It trains the communication and leadership
moments of a Forward Deployed Engineer (FDE): executive updates, bad news, pushback, discovery, trade-offs, ethics and
influence. Every question names its **listener**. Exec slots, where the listener is an executive or an account leader,
train the headline-first answer. After recording, an **exec answer key** shows a model answer for every question (see
*Exec mode and the answer key*).

Two five-minute audio practices follow it. Both read **verbatim paragraphs from free public-domain books** by authors
such as Thoreau, Twain, Tagore, Franklin, Gibran and Marcus Aurelius (`assets/passages.json`).

* **Pronunciation, 05:45.** The learner says their due hard words and the passage's own hard words, then reads the
  passage three times. In Round 2 they hold a pen between their teeth. The Session Complete slide asks a closing
  question about the passage.
* **Legato, 06:00.** The learner breathes and hums, then practises a linking drill from the passage ("turn it off"
  becomes "tur-ni-toff"). They read the passage three times: with breath marks and underlined joins, on one note, and
  in a natural voice. Then they answer the author for 45 seconds. The Session Complete slide asks a closing question
  about the passage.

One CLI runs everything. After installation it is at `~/FDE-Impromptu/bin/fde-coach`, also linked as
`~/.local/bin/fde-coach`. In this file, `fde-coach` means that path. If it does not exist, the skill is not installed
yet. See **Install** below.

**One skill per practice.** The installer links every skill in the repo into `~/.copilot/skills/` and
`~/.claude/skills/`. They are this umbrella skill, the one-practice skills `impromptu`, `pronunciation`, `legato`,
`stage` and `case`, and the learning track `fde-learn`. The learner can type `/impromptu`, `/pronunciation`, `/legato`,
`/stage`, `/case` or `/fde-learn`, with an argument such as `status`, `history`, `growth` or `real`. Starting or
checking one practice belongs to its own skill. Install, settings, Google, the library and troubleshooting stay here.
`AGENTS.md` at the repo root has the full intent map, the code map and the list of prompts that Claude gets.

## Ground rules

1. **Keep the surprise.** Never print or read out today's questions before today is recorded, unless the learner asks
   to see them. `status`, `generate` and `history` hide them on purpose. Do not get around that with `--reveal` or by
   opening the JSON or the deck.
2. **The streak comes first.** If the automation fails, help the learner record some other way today, then mark the
   day with `fde-coach complete`. A day counts once it is marked recorded.
3. **Long commands run detached.** A session takes about 5.5 minutes plus saving, which is longer than a tool call
   should block. Always start it with `fde-coach session --detach`, then check `fde-coach status`.
4. **Videos stay private.** Never change `youtube.privacy_status` unless the learner asks.
5. **Replace questions only before recording.** Today's questions cannot change after today is recorded.
6. **Never write or rewrite reading passages.** Pronunciation and legato text comes only from the passage library. A
   passage is either built in and verified against its source edition, or imported by the learner from a free book.
   Claude writes coach notes for hard words and nothing else. Do not paraphrase, shorten or "improve" a passage. Do not
   offer AI-written paragraphs unless the learner asks for the legacy mode
   (`pronunciation.paragraph_source=claude`).
7. **Keep the cold read.** Today's passage stays hidden until it is recorded. `generate` and `history` hide it. Show it
   with `--reveal` only when the learner asks.
8. **Model answers come after the attempt.** `fde-coach answers` refuses before today is recorded. Never pass
   `--reveal` unless the learner asks to see model answers first. Never write model answers into the chat for an
   unrecorded day.
9. **Stage talks are links, not text.** Weekend Stage uses TED talks, which are CC BY-NC-ND 4.0. Never download TED
   video or audio, never paste or summarise a transcript, and never put TED's words into a deck or an upload. Take C's
   twist stays hidden until the weekend is recorded.
10. **Case Drill hides follow-ups, scores blind and uses fictional companies.** The follow-ups stay hidden until the
    day is recorded. The learner scores themselves before seeing the coach's scores. Cases name fictional companies
    only. Friday briefs and `case.private_names` stay in local config.
11. **Unslop before presenting.** Run the pass in `references/unslop.md` on any text written for the learner before
    they see it. That covers deck slides, model answers, coach notes, case cards, scorecards, learn pages and chat
    replies. Scan for each numbered pattern, rewrite the violations, and keep the meaning and tone. Verbatim passages,
    the learner's own words and literal strings are exempt. The headless generation prompts embed the same rules, so
    never open hidden deck or state text to run the pass.
12. **Use QuickTime Player for audio recording.** Pronunciation and legato use the microphone selected in QuickTime
    Player. If the automation fails, use **File > New Audio Recording** in QuickTime Player. Never capture the
    microphone with FFmpeg. FFmpeg only handles saved files.

## What the learner says and what to run

| The learner says | Command |
|---|---|
| "Start my practice", "record today" | `fde-coach session --detach`. Tell them that QuickTime starts, the slides run a 10-second intro and five 60-second questions, and everything stops and saves by itself. |
| "Did I practise today?", "what's my streak?" | `fde-coach status` |
| "Show past sessions", "show past questions" | `fde-coach history`. Add `--limit N` for more. |
| "New questions for today", "make today about healthcare", "make it for a CISO" | `fde-coach generate --replace --brief "healthcare, CISO audience"`. The questions stay hidden, so report the categories and difficulty only. |
| "Open today's deck" | `fde-coach open` |
| "Too easy", "too hard" | `fde-coach level --up` or `fde-coach level --down`, then `fde-coach generate --replace` if today is not recorded yet |
| "How should I have answered?", "model answers", "exec answer key" | `fde-coach answers --open` for today. Add `--date YYYY-MM-DD` for another day. Report the status. `pending` and `partial` fill in by themselves when Claude is reachable. |
| "All my one-breath lines", "revise my headlines" | `fde-coach answers --index --open` |
| "Better model answers", "redo the answer key" | `fde-coach answers --regenerate --open` |
| "More exec practice", "fewer exec slides" | `fde-coach config --set exec_mode.focus_slots=3` (0 to 5), then `fde-coach generate --replace` if today is not recorded yet |
| "Only executives, no account leaders" | `fde-coach config --set 'exec_mode.focus_audiences=["exec"]'` |
| "Longer headline window", "shorter headline window" | `fde-coach config --set exec_mode.headline_seconds=30` |
| "Turn exec mode off" | `fde-coach config --set exec_mode.enabled=false` |
| "No answer key" | `fde-coach config --set answer_key.enabled=false` |
| "Ennico mode", "speak like Cliff Ennico", "persuade without pressure" | `fde-coach config --set ennico_mode.enabled=true` for one Ennico slot a day, then `fde-coach generate --replace` if today is not recorded yet. Set `ennico_mode.focus_slots=2` for two slots and `ennico_mode.enabled=false` to stop. |
| "Remind me at another time", "run at 6:15" | `fde-coach config --set daily_time=06:15`, which reinstalls the schedule. For the reminders, use `fde-coach config --set 'reminders.times=["07:00","12:00","20:00"]'`. |
| "Only impromptu when I need it", "stop the daily impromptu" | `fde-coach config --set daily_enabled=false`. This stops the 05:30 run, its reminders and its calendar alerts. `fde-coach session --detach` still records a session. `daily_enabled=true` brings the routine back. |
| "I recorded it myself", "I recorded it on my phone" | `fde-coach complete --video /path/to/file`, or `fde-coach complete --no-video` if there is no usable file |
| "Pronunciation practice", "pen method", "start pronunciation" | `fde-coach pronounce session --detach`. It is audio only and takes about 5 minutes: warm-up words, three rounds with the pen in Round 2, then the words again. It stops and saves by itself. |
| "Add a hard word" (pronunciation) | `fde-coach pronounce words --add WORD`, once per word. `fde-coach pronounce words --remove WORD` removes one. `fde-coach pronounce words` lists the pool and what is due. |
| "Pronunciation streak", "status", "history" | `fde-coach pronounce status` or `fde-coach pronounce history` |
| "Legato practice", "connected speech", "linking practice", "start legato" | `fde-coach legato session --detach`. It is audio only and takes about 5 minutes: breath and hum, a linking drill, three reads and a 45-second response. It stops and saves by itself. |
| "Legato streak", "status", "history" | `fde-coach legato status` or `fde-coach legato history`. Add `--reveal` to show today's passage before recording. |
| "Use a specific passage", "read Walden today" | `fde-coach library list`, then `fde-coach legato generate --replace --passage ID` or `fde-coach pronounce generate --replace --passage ID` before recording. Filter the list with `--theme speaking`, `story`, `reflection`, `india` or `nature`, or with `--level` 1 to 3. |
| "Only speeches", "only Indian authors" | `fde-coach config --set 'legato.themes=["speaking"]'`. The same key exists under `pronunciation`. |
| "Add a book", "use passages from <free book>" | For Project Gutenberg, `fde-coach library import-gutenberg <ebook number>`, with the number from gutenberg.org/ebooks/N and options such as `--max 20 --theme speaking --year 1903`. For any text the learner has the right to use, `fde-coach library import-file PATH --author A --title T`, with an optional `--url U`. |
| "Show a passage", "where is it from?" | `fde-coach library show ID` prints the credit, the source link, the text and the target words. |
| "Flow felt choppy", "flow was too easy" (legato) | Nothing to run. The tap after the session moves the flow level. Level 1 has short sentences and level 3 has long, winding ones. |
| "I've read this passage before", "same passage again" (legato or pronunciation) | `fde-coach legato passage --flag repeated` or `fde-coach pronounce passage --flag repeated`, then `generate --replace` for that practice if today is not recorded. The passage stays away from both practices for 120 days. |
| "This passage was too easy", "too hard", "useless" | `fde-coach legato passage --flag too-easy` (or `too-hard`, `unhelpful`). For pronunciation, use `fde-coach pronounce passage --flag too-easy`. A too easy or too hard passage goes to the back of the queue. An unhelpful one stays away for a year. `fde-coach level` is different. It sets impromptu's difficulty. |
| "Upgrade my data" after an update | `fde-coach migrate`. `install.sh` runs it too. It is safe to repeat and backs up to `state.backup-*`. |
| "TED talk practice", "this weekend's talk", "weekend practice" | Use the **stage** skill. `fde-coach stage prep` opens the study page with TED's player. `fde-coach stage session --detach` records three takes in about 10 minutes. |
| "Weekend streak", "which talks are coming?" | `fde-coach stage status` or `fde-coach stage talks` |
| "Case practice", "mock case", "system design story", "today's case" | Use the **case** skill. `fde-coach case prep` opens the case card. `fde-coach case session --detach` records for about 12 minutes: an interview classic from Monday to Thursday, the story, three follow-ups and a question back. |
| "Interview classics", "practise tell me about yourself", "story coverage" | Use the **case** skill. `fde-coach case generate --classic 1` takes the classic's number and keeps the case. `fde-coach case growth --json` shows the opener measures, story coverage and self-evidence. |
| "Case blind spots", "growth report", "what should I work on?" | Use the **case** skill. `fde-coach case growth --json`. Add `--open` to write and open the report page. |
| "I advanced after a real interview" | Use the **case** skill. Ask for the date if it is missing, then run `fde-coach case real <YYYY-MM-DD> --outcome advanced`. |
| "I was declined after a real interview" | Use the **case** skill. Ask for the date if it is missing, then run `fde-coach case real <YYYY-MM-DD> --outcome declined`. |
| "Move Case Drill", "stop Case Drill" | `fde-coach config --set case.time=07:00` or `fde-coach config --set 'case.days=["Mon","Wed","Fri"]'`, which reinstall the schedule, or `fde-coach config --set case.enabled=false` |
| "Move Weekend Stage", "stop Weekend Stage" | `fde-coach config --set stage.time=09:00` or `fde-coach config --set 'stage.days=["Sun"]'`, which reinstall the schedule, or `fde-coach config --set stage.enabled=false` |
| "Turn legato off", "move legato" | `fde-coach config --set legato.enabled=false` or `fde-coach config --set legato.daily_time=06:15` |
| "Legato only some days", "pronunciation on alternate days" | `fde-coach config --set 'legato.days=["Mon","Wed","Fri"]'`. The same key exists under `pronunciation`. The run skips the other days, and they never break the streak or raise an alert. |
| "No camera on this Mac", "practise without video" | `fde-coach config --set recording.mode=none`. A session then runs the slides only. It still counts for the streak and uses no QuickTime or YouTube. |
| "Upload didn't happen" | `fde-coach upload` |
| "Connect YouTube" | Walk them through *Google set-up* in README.md, then run `fde-coach youtube-auth`. |
| "Upload legato", "upload pronunciation" | `fde-coach legato upload` or `fde-coach pronounce upload` |
| "Connect Google Calendar", "alert me if I miss" | Follow *Google set-up* in README.md to enable the Google Calendar API, then run `fde-coach calendar-auth`. |
| "Change the calendar alerts", "stop the calendar alerts" | `fde-coach config --set 'google_calendar.popup_times=["08:00","20:00"]'` or `fde-coach config --set google_calendar.enabled=false`, then `fde-coach calendar-sync` |
| "Something's broken" | `fde-coach doctor`, then `references/troubleshooting.md` |
| "/legato does nothing", "Copilot or Claude doesn't know my practices" | `fde-coach doctor`, and read the lines *GitHub Copilot skills* and *Claude Code skills*. Then run `bash <clone>/fde-impromptu-coach/link_skills.sh` and reload the window or start a new session. |
| "Today's learning topic", "ship today's topic", learning streak | Use the **fde-learn** skill, which runs the `learn` commands. |
| "Tell the coach about me" | `fde-coach config --set 'learner_context=Backend engineer moving into FDE roles'`. The coach uses the background, target companies and weak spots for every future set. |

Settings live in `~/FDE-Impromptu/config.json`, and `fde-coach config` prints them.

## How today's questions are made

- **Automatic mode is the default and keeps the surprise.** At 05:30 the scheduler runs `claude -p` headless. The
  prompt holds the rubric in `references/question_design.md`, the day's plan and the question history. The plan has
  five competencies with the least practised first, a difficulty for each, and a listener for each exec slot. The
  coach checks every candidate against all past questions and the built-in bank, and checks that it fits the slot's
  listener. It asks Claude once more for the rejected ones. It then fills any empty slot from the 253-question bank
  (`assets/question_bank.json`), where every question names its listener. A deck is always built, even offline.
- **Difficulty has levels 1 to 5.** It starts at 2 and rises one level every 6 recorded sessions. The five questions
  of a day sit at L, L, L+1, L+1 and L+2, where L is the current level. Constraint twists start at level 3, and
  framework hints disappear after level 2. The "Too easy" and "Too hard" buttons after a session and `fde-coach level`
  shift the level.
- **Write questions by hand only when the learner wants to write or see them.**
  1. `fde-coach plan` prints JSON with today's slots, the level, the rubric path, recent past questions and the file
     path to write.
  2. Read `references/question_design.md`. Then write
     `{"questions": [{slot, category, difficulty, format, text, constraint, coach_note}, ...]}` to `write_json_to`,
     matching every slot's category and difficulty.
  3. Run the `then_run` command (`fde-coach build --questions FILE --replace`). It prints any rejected items, such as a
     question too close to a past one or of the wrong length, and fills those slots from the bank. Rewrite and rebuild
     if the learner wants their own text in every slot.

## Exec mode and the answer key

Exec mode trains pitching a message for the person who receives it. Technical peers value deep, well-reasoned answers.
Executives and account leaders want **what has to happen, or has happened, and an offer to go into detail**.

- **The slide names the listener.** It reads `TO CFO · cares about return on the money spent`.
- **Exec slots** (`exec_mode`). `focus_slots` (default 2) of the five slots get a listener from `focus_audiences`
  (`exec`, `account_leader`). Any question whose listener is in `exec_mode.audiences` becomes an exec slide. It has a
  25-second **headline window** (`headline_seconds`), the shape *Headline, So what, What I need, Offer detail* at every
  level, and an "Offer, then stop" cue at 20 seconds.
- **The reply slide.** After the headline window the listener replies with one of three lines, weighted by
  `reply_weights`. "Thanks, that's all I needed." lasts 10 seconds and trains stopping. "What's the biggest risk?"
  lasts 20 seconds. "What do you need from me?" lasts 15 seconds. The recorder, the chapters and the prompts all read
  the real timeline from `deck.timeline`.
- **Exec answer key** (`answer_key`, `fdecoach/answers.py`). When a session is marked recorded, a background
  `claude -p` call writes a model answer for every question from `references/answer_design.md`. Each one has a
  one-breath headline, an exec answer of 20 to 70 words tagged by move, the detail to hold back and offer, and the
  trap, which is what a technical-peer answer gets wrong for this listener. Exec replies also get their next 20
  seconds. The coach checks word limits and move order and asks once more for the rejected ones.
- **When the page opens.** The page (`~/FDE-Impromptu/answers/DATE_Exec-Answer-Key.html`) opens when the last practice
  of the morning ends, so it never interrupts a slide show. Each card has a **Say it back** drill that blurs the answer,
  runs a 25-second bar and then shows the answer again. Offline, the page still opens with the coach note and an empty
  exec shape to fill in, and the 15-minute tick adds the model answers later. `answers/index.html` collects every day's
  one-breath lines.

## Ennico mode

Ennico mode is off by default (`ennico_mode.enabled`). It trains persuasion without pressure in Cliff Ennico's order:
*Ask, Fear or passion, Fix, After, Verdict*. Its listeners can say no but are not executives or account leaders. They
are frontline leads, managers, procurement, legal, the learner's own team, a peer team's tech lead or an interviewer.
The rubric and design are in `references/ennico_design.md`.

- **Ennico slots.** `focus_slots` (default 1) of the five slots ask for the format `ennico`, and never a slot that
  holds an exec listener. Claude writes them from the *Ennico slots* section of `references/question_design.md`. A
  question in another format is rejected, and the coach fills the slot from the 13 Ennico questions in the bank. Every
  competency except executive communication has at least one.
- **On the slide.** The Ennico shape shows at every level (`show_shape_hint`), a "Land the verdict" cue appears at 0:45
  (`wrap_up_cue`), and the speaker notes list the six checks.
- **In the answer key.** The exec answer stays. The card adds the Ennico answer, which has 5 or 6 tagged sentences and
  45 to 130 words. It opens with a question and ends on a verdict of 12 words at most. The card also lists the six
  checks for scoring the take, 0 to 2 each.

## How the reading passages are chosen

- **The library** (`fdecoach/library.py`) has 224 built-in passages of 50 to 130 words. They come from works published
  before 1929 whose authors and translators died before 1956. Each has an author, work, year, section, source link
  (Standard Ebooks or Project Gutenberg), theme, level and five pronunciation notes. The notes also name the focus
  sounds, the intonation and a level for long words, and `library show ID` prints them. Eleven of them are for
  pronunciation only (`practices`), because their words link too rarely for legato. Learners add more with
  `library import-gutenberg` and `library import-file`, which store them in `~/FDE-Impromptu/library/`.
  `scripts/tools/build_passage_library.py verify` downloads the source editions again and checks that every built-in
  passage is verbatim.
- **Both practices share one reading history** (`library.choose`). A passage read in pronunciation counts as read in
  legato, and the other way round. Passages the learner has never read come first. After that, a passage waits 30 days
  from its last read in either practice and 60 sessions of the same practice, as long as another passage is left. Two
  reads a day bring the first repeat on day 113. A learner who sets a small theme meets repeats sooner. Each practice
  serves every passage equally often, and a replaced passage never comes straight back. The list after a session, or
  `passage --flag`, flags a passage. *Read it recently* keeps it away for 120 days and *Not useful* for a year. *Too
  easy* and *Too hard* send it to the back of the queue. Each session records its `selection.tier`.
- **Legato** picks the passage nearest the learner's flow level. The level starts at 1. *Choppy* steps it down and
  *Smooth* steps it up. It also rises after 7 sessions at a level, and never rises while a *Choppy* is among the last
  3 taps. The 45-second response prompt comes from 42 in `assets/legato_prompts.json`, and none repeats within 14
  sessions. `fdecoach/legato.py` computes breath marks and linking chains from the text. Legato and pronunciation audio
  gets no clean-up.
- **Pronunciation** (default `paragraph_source=library`) prefers a passage that contains the learner's due words. Up to
  3 due words lead the warm-up list, then the passage's own hard words fill it to 6. The coach notes come from the
  library. The coach calls Claude only to mark up words that have no notes
  (`references/pronunciation_annotation.md`). Offline, the practice still works and shows plain words.

## The daily flow, for explaining it to the learner

1. **05:30.** launchd runs `fde-coach daily`. It builds the deck
   (`~/FDE-Impromptu/decks/YYYY-MM-DD_FDE-Impromptu.pptx`) and opens it in PowerPoint with the thumbnail pane collapsed,
   so the questions stay hidden. It posts a notification and adds an Apple Reminders item. It checks that the Google
   Calendar missed-practice events exist for today and the next two days. Then it asks **Start now**, **Snooze** or
   **Later**.
2. **Start.** The learner clicks the button, double-clicks `~/FDE-Impromptu/Start Practice.command`, or asks GitHub
   Copilot or Claude Code. QuickTime starts a camera recording and the slide show starts. Each slide's bar runs for 60
   seconds and advances by itself. An exec slide runs for 25 seconds and is followed by its reply slide. The recording
   stops and saves to `~/Movies/FDE-Impromptu/`. The streak updates, the Reminders item is completed, and today's
   Google Calendar event is deleted so its alerts never fire. The exec answer key starts writing in the background, and
   the video uploads to YouTube as private with the questions and chapter marks in the description.
3. **05:45 and 06:00.** The pronunciation and legato agents build their decks and ask to start. Impromptu offers
   pronunciation when it ends, and pronunciation offers legato, so one **Start now** can run all three. The exec answer
   key opens in the browser after the last one.
4. **Every 15 minutes.** The reminder agent catches up a 05:30 run that the Mac slept through. It shows reminders at the
   configured times until the day is recorded, with a last reminder at 22:00 and none after 22:45. It keeps every
   practice's calendar events up to date, retries failed uploads and fills in answer keys that Claude could not write
   earlier. Google Calendar alerts at 07:30, 12:30, 18:00 and 21:30, plus one email, reach the phone, the browser or
   the inbox on unrecorded days only, even when the Mac is closed.

## Install

Clone the whole repo outside `~/.copilot/skills`, `~/.claude/skills`, Documents, Desktop and Downloads. macOS blocks
background jobs in the last three.

```bash
git clone https://github.com/rajchampaneriya/fde-impromptu-coach ~/Code/fde-impromptu-coach
bash ~/Code/fde-impromptu-coach/fde-impromptu-coach/install.sh
```

The installer creates a Python virtual environment in `~/FDE-Impromptu/venv`, installs `requirements.txt`, writes the
launcher and installs the launchd agents. It links every skill into `~/.copilot/skills/` and `~/.claude/skills/`
with `link_skills.sh`. Both agents look only at `<skills-dir>/<name>/SKILL.md`, so they cannot see a clone inside either
folder. It also triggers every macOS permission prompt: Automation for QuickTime, PowerPoint and Reminders, camera and
microphone for QuickTime, and notifications. Tell the learner to click **OK** or **Allow** on each. After that,
`fde-coach doctor` should print `[ok]` on every line except YouTube until YouTube is connected. README.md has the full
guide, including the YouTube set-up and an optional `pmset` wake schedule.

## Files

- `../AGENTS.md` has the intent map for every skill and the repo's working rules. `../CLAUDE.md` imports it.
- `../skills/{impromptu,pronunciation,legato,stage,case}/SKILL.md` are the one-practice entry points. `link_skills.sh`
  links them, this skill and `fde-learn` into `~/.copilot/skills` and `~/.claude/skills` (`--check`, `--remove`).
- `scripts/fde_coach.py` is the CLI. `--help` lists all commands.
- `scripts/fdecoach/` has the modules:
  - `app` (flows), `questions` (plan, listeners, exec mode), `deck` (exec and reply slides, `timeline`), `answers`
    (exec answer key), `recorder`, `macos` (AppleScript), `youtube`, `gcal` (missed-practice alerts), `scheduler`
    (launchd), `state` and `config`.
  - `practice` (build, record, video, upload and calendar for every practice except impromptu) and `audio` (saved
    files).
  - `pronounce` (words and passage), `pronounce_deck` and `pronounce_session`.
  - `legato` (breath groups, links, choice), `legato_deck` and `legato_session`.
  - `library` (public-domain passages, imports).
  - `stage*` for Weekend Stage, `case*` and `transcribe` for Case Drill, and `learn*` for FDE Learn.
- `scripts/tools/build_passage_library.py` builds and verifies `assets/passages.json` from
  `assets/passage_sources.json` and `assets/passage_annotations.json`.
- `scripts/tests/` has the unit tests. Run them with
  `~/FDE-Impromptu/venv/bin/python -m unittest discover -s scripts/tests`. They run in dry-run mode on any machine and
  need the venv because the CLI imports `pptx`.
- `scripts/tests/features/*.feature` has the Gherkin scenarios. Each one has a Given/When/Then test named after it, and
  a sync test fails if the two differ.
- `references/unslop.md` has the numbered rules every skill runs on text before the learner sees it.
- `references/question_design.md` has the question rubric and JSON schema, including listeners and exec slots.
- `references/answer_design.md` has the exec answer key rubric and JSON schema, including the Ennico answer.
- `references/ennico_design.md` has the Ennico shape, the six-check rubric and where Ennico slots go.
- `references/pronunciation_design.md` has the rubric and JSON schema for the legacy AI-written paragraph.
- `references/pronunciation_annotation.md` has the coach-note rubric for library mode, where Claude marks up words only.
- `references/legato_design.md` has the legato drills, marks, levels and settings.
- `references/passage_sources.md` has the passage policy, sources, licences, and how to verify and import.
- `references/pronunciation_plan.md` has the original plan for the pronunciation practice.
- `references/stage_design.md` has the Weekend Stage design and TED's licence rules.
- `references/case_design.md` has the Case Drill design and the case-writing rubric. `references/case_rubric.md` has the
  scoring rubric.
- `references/troubleshooting.md` lists symptoms and fixes.
- `references/plan.md` has the original design plan, the risks found and their fixes.
