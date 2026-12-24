---
description: "Repository instructions and skill routing for FDE Impromptu Coach"
---

# AGENTS.md: FDE Impromptu Coach

FDE Impromptu Coach runs speaking practice for a Forward Deployed Engineer on macOS. There are three daily practices
(impromptu, pronunciation, legato), a weekday practice (Case Drill), a weekend practice (Weekend Stage) and a learning
track (FDE Learn). The repo has two layers:

- **The runtime.** It is one CLI, `~/FDE-Impromptu/bin/fde-coach`, also linked as `~/.local/bin/fde-coach`.
  `fde-impromptu-coach/install.sh` installs it and launchd runs it on schedule. The learner's data lives in
  `~/FDE-Impromptu/`. If the CLI is missing, nothing is installed yet. See *Install* in
  `fde-impromptu-coach/SKILL.md`.
- **The skills.** They turn what the learner says into the right `fde-coach` command.
  `fde-impromptu-coach/link_skills.sh` links each one into `~/.copilot/skills/<name>/` and
  `~/.claude/skills/<name>/`, so they work in every GitHub Copilot and Claude Code session.

## Skills and slash commands

| Skill | Slash command | What it is for | First command |
|---|---|---|---|
| `impromptu` | `/impromptu [start\|status\|answers\|headlines\|harder\|easier\|brief <topic>\|history]` | Five surprise questions on camera, with exec slots and an optional Ennico slot, then the exec answer key | `fde-coach session --detach` |
| `pronunciation` | `/pronunciation [start\|status\|history\|words\|add <word>\|passage <id>]` | The pen method on hard words and a public-domain passage | `fde-coach pronounce session --detach` |
| `legato` | `/legato [start\|status\|history\|passage <id>\|themes <theme>]` | Smooth, connected speech, then a 45-second impromptu response | `fde-coach legato session --detach` |
| `stage` | `/stage [start\|prep\|status\|history\|segment <M:SS> <M:SS>\|talks\|upload]` | Weekend Stage. One TED talk a weekend, studied and then performed in three takes on camera | `fde-coach stage session --detach` |
| `case` | `/case [start\|prep\|score\|scorecard\|redo\|review\|phase\|growth\|classic <n>\|real <date> --outcome <advanced\|declined>\|brief <topic>\|status\|history\|export]` | Case Drill. One case story a weekday on camera, an interview classic first (Monday to Thursday), three hidden follow-ups, a blind self-score | `fde-coach case session --detach` |
| `fde-learn` | `/fde-learn [today\|hint\|check\|ship <link>\|next\|status]` | The 53-topic learning track, shipped in public | `fde-coach learn today --json` |
| `fde-impromptu-coach` | `/fde-impromptu-coach` | Install, settings, Google, the passage library, troubleshooting and anything else | `fde-coach doctor` |

A slash command with no arguments means *start*. For `fde-learn` it means *today's topic*.

## What the learner says and what to run

Match on meaning, not spelling. The learner often types "lagato", "pronounciation", "impromptue" or "impromtu".

| The learner says | Skill | Run |
|---|---|---|
| "start my practice", "record today", "impromptu", "do all three" | `impromptu` | `fde-coach session --detach`. When it ends it offers pronunciation, then legato. |
| "how should I have answered?", "model answers", "impromptu response practice", "exec answer key" | `impromptu` | `fde-coach answers --open`, only after today is recorded |
| "say it back", "my one-breath lines" | `impromptu` | `fde-coach answers --index --open` |
| "too easy" or "too hard" | `impromptu` | `fde-coach level --up` or `fde-coach level --down`, then `fde-coach generate --replace` if today is not recorded |
| "make today about healthcare", "make it for a CISO" | `impromptu` | `fde-coach generate --replace --brief "healthcare, CISO audience"` |
| "Ennico mode", "speak like Cliff Ennico", "persuade without pressure" | `impromptu` | `fde-coach config --set ennico_mode.enabled=true`, then `fde-coach generate --replace` if today is not recorded |
| "pronunciation", "pen method", "clearer speech" | `pronunciation` | `fde-coach pronounce session --detach` |
| "add the hard word *entrepreneur*" | `pronunciation` | `fde-coach pronounce words --add entrepreneur` |
| "legato", "connected speech", "linking", "less choppy", "smoother" | `legato` | `fde-coach legato session --detach` |
| "TED talk practice", "this weekend's talk", "weekend practice", "shadow a speaker" | `stage` | `fde-coach stage prep` for the study, then `fde-coach stage session --detach` |
| "the segment starts at 2:05 and ends at 5:10" | `stage` | `fde-coach stage segment --start 2:05 --end 5:10` |
| "case practice", "mock case", "system design story", "today's case" | `case` | `fde-coach case prep` for the case card, then `fde-coach case session --detach` |
| "make today's case about Databricks" | `case` | `fde-coach case generate --replace --brief "Databricks FDE, lakehouse and agents"` |
| "score my case", "how did I do?" | `case` | Ask for six blind scores, one more for the opener if there was one, and one fix. Then run `fde-coach case score --self 3,4,2,3,3,4 --opener 3 --fix "one line"`. |
| "interview classics", "practise tell me about yourself", "make today's opener why should we hire you" | `case` | `fde-coach case generate --classic 1`, with the classic's number. Numbers 1 to 5, 8 and 9 change the opener. Numbers 6 and 7 reframe Friday's story. The case stays. |
| "my positioning line is ...", "story coverage", "which questions have no story?" | `case` | `fde-coach config --set 'case.positioning=...'` for the line, `fde-coach case growth --json` for the coverage |
| "my case scorecard", "the model answer for my case" | `case` | `fde-coach case scorecard --open`, only after recording and the self-score |
| "redo my weakest case" on a Saturday | `case` | `fde-coach case redo` |
| "how was my week?" | `case` | `fde-coach case review --open` |
| "can I move up a phase?" | `case` | `fde-coach case phase` |
| "my case blind spots", "what should I work on?" | `case` | `fde-coach case growth --json`. Add `--open` to write and open the HTML report. |
| "I advanced after a real interview" | `case` | Ask for the date if it is missing, then run `fde-coach case real <YYYY-MM-DD> --outcome advanced`. |
| "I was declined after a real interview" | `case` | Ask for the date if it is missing, then run `fde-coach case real <YYYY-MM-DD> --outcome declined`. |
| "export my cases to the tracker" | `case` | `fde-coach case export --since 2026-11-01 --out ~/FDE-Impromptu/case/questions.csv`. Add `--stories` for the Stories tab. |
| "my mentor scored my video" | `case` | `fde-coach case human-score 2026-11-11 --scores 3,3,4,2,3,3 --by "Mentor"` |
| "read Walden today" | `legato` or `pronunciation` | `fde-coach library list`, then `fde-coach legato generate --replace --passage <id>` |
| "I've read this passage before", "this passage was too easy" | `legato` or `pronunciation` | `fde-coach legato passage --flag repeated` (or `too-easy`, `too-hard`, `unhelpful`), then `fde-coach legato generate --replace` if today is not recorded |
| "what's my streak?" with no practice named | each practice | `fde-coach status`, `fde-coach pronounce status`, `fde-coach legato status`, `fde-coach stage status`, `fde-coach case status`, `fde-coach learn status` |
| "today's topic", "FDE learn", "what do I do today?" | `fde-learn` | `fde-coach learn today --json` |
| "I'm stuck", "hint" | `fde-learn` | Give the next step of the hint ladder in `fde-learn/references/coaching.md`. |
| "ship it" | `fde-learn` | Check the work, run the explain-back, then run `fde-coach learn done --video <link>`. |
| "add a book" | `fde-impromptu-coach` | `fde-coach library import-gutenberg <ebook number>` |
| "remind me at 6:15" | `fde-impromptu-coach` | `fde-coach config --set daily_time=06:15` |
| "only impromptu when I need it" | `fde-impromptu-coach` | `fde-coach config --set daily_enabled=false`. `fde-coach session --detach` still works. |
| "something's broken", "/legato does nothing" | `fde-impromptu-coach` | `fde-coach doctor`, then read the *GitHub Copilot skills* and *Claude Code skills* lines. If a skill is missing, run `bash <clone>/fde-impromptu-coach/link_skills.sh`. |

When the learner names no practice ("let's practise"), start impromptu. It runs first in the morning at 05:30, and it
offers pronunciation and legato when it ends. Their own scheduled times are 05:45 and 06:00. Weekend Stage runs on
Saturday at 08:00, with Sunday at 08:00 for a missed Saturday. Case Drill runs on weekdays at 06:30, with a Saturday
redo and a Sunday review at 10:00. Each skill's `SKILL.md` has its full table. Follow it.

## Ground rules for every skill

1. **Keep the surprise and the cold read.** Today's questions and passages stay hidden until today is recorded.
   Do not use `--reveal` and do not open the deck or the JSON unless the learner asks to see them.
2. **Model answers come after the attempt.** `fde-coach answers` refuses before recording. Never pass `--reveal`, and
   never write model answers into the chat for an unrecorded day unless the learner asks.
3. **Never write or rewrite reading passages.** Pronunciation and legato text comes only from the passage library,
   which holds verbatim public-domain books. Claude writes coach notes for hard words and nothing else.
4. **Long commands run detached.** A session takes at least 5 minutes. Always use `--detach`, then check the status.
5. **The streak comes first.** If the automation fails, help the learner practise another way. Then run
   `fde-coach complete --video <path>` or `fde-coach complete --no-video`.
6. **Videos stay private.** Never change `youtube.privacy_status` unless the learner asks.
7. **FDE Learn gives one task, hints and light corrections.** Never offer a choice of topics, and never reorder or
   skip one. Give hints, not answers. Never write a TODO cell or an article paragraph for the learner. The details are
   in `fde-learn/SKILL.md`.
8. **Keep the public repo safe.** Never put API keys, employer code or real customer data in the learning repo.
9. **Stage talks are links, not text.** TED talks are CC BY-NC-ND 4.0. Never download TED video or audio, never commit
   or display a transcript, and never put TED's words, audio or video into a deck, a note or an upload.
   `assets/talks.json` holds links, segment times and delivery notes in our own words. Take C's twist stays hidden
   until the weekend is recorded.
10. **Case Drill keeps follow-ups hidden and companies fictional.** The three follow-ups, the interruption and the
    opener stay hidden until the day is recorded. In phase 3 the whole brief stays hidden too. The learner scores blind
    before seeing the coach's scores. Cases name fictional companies only. Friday story briefs and
    `case.private_names` stay in local config, never in the repo. The Mac makes the transcript, so no transcription
    service gets the audio.
11. **Draw.io diagrams use a light theme and black ink.** Every `.drawio` diagram in this repo or generated for
    practice sets `background="#FFFFFF"`, `grid="0"` and `page="0"`. Its ink is `#111111` or `#555555` on `#FFFFFF` or
    `#FAFAFA`. Look at the rendered diagram and fix spacing, text fit and edge routing before you show it to the
    learner.
12. **Unslop before presenting.** Every skill runs the pass in `fde-impromptu-coach/references/unslop.md` on text
    written for the learner before showing it. That covers deck slides, model answers, coach notes, case cards,
    scorecards, learn pages and chat replies. Scan for each numbered pattern, rewrite the violations, and keep the
    meaning and tone. Verbatim passages, the learner's own words and literal strings are exempt. The generation
    prompts embed the same rules, so never open hidden deck or state text to run the pass.

## Repo layout

```
AGENTS.md, CLAUDE.md            this file; CLAUDE.md imports it
skills/                         one-practice skills that route to the CLI
  impromptu, pronunciation, legato, stage, case
fde-impromptu-coach/            the umbrella skill and the runtime
  SKILL.md                      full intent table, daily flow, install
  install.sh, uninstall.sh      install (venv, launchd, permissions, skill links) and remove
  link_skills.sh                links all seven skills into ~/.copilot/skills and ~/.claude/skills (--check, --remove)
  scripts/fde_coach.py          the CLI (build_parser() lists every command)
  scripts/fdecoach/             modules (app, questions, deck, answers, pronounce*, legato*, stage*, case*, library, learn)
  scripts/tests/                unittest suite and features/*.feature (BDD scenarios)
  scripts/tools/                build_curriculum.py, build_passage_library.py
  assets/                       question bank, passages, TED talk catalogue, case bank, learning path, learn starters
  references/                   rubrics and design notes that the skills load when they need them
fde-learn/                      the learning-track skill (SKILL.md, references/curriculum.md, coaching.md)
spec/case/                      the plans Case Drill was built from
```

## Working on this repo

- **Tests.** From `fde-impromptu-coach/`, run `python3 -m unittest discover -s scripts/tests`. On the Mac, use
  `~/FDE-Impromptu/venv/bin/python`. Every test runs in dry-run mode (`FDE_COACH_DRYRUN=1` in an isolated home), so the
  suite is safe on any machine. Four tests render video frames with macOS fonts and fail on Linux.
- **BDD first.** A behaviour change starts as a scenario in `scripts/tests/features/*.feature`. Each scenario has
  exactly one Given / When / Then test named after it, and a sync test fails when the two differ.
- **Skills.** The frontmatter must parse as YAML. A colon followed by a space inside an unquoted `description` breaks
  it, and GitHub Copilot or Claude Code then loads the skill without a description and never triggers it. Keep each
  description under 1024 characters, with the practice's name in the first sentence. Every `fde-coach` command that a
  skill names must parse. `test_skill_routing.py` checks all of this.
- **Adding a skill.** Create `skills/<name>/SKILL.md`. Then add the skill to `SKILLS` in `link_skills.sh`, to
  `CLAUDE_SKILLS` in `scripts/fdecoach/config.py` and to the tables above. The tests fail until all four agree.
- **Curriculum.** Edit `assets/learning_path.json`, then run `python3 scripts/tools/build_curriculum.py`.
- **Talks.** `assets/talks.json` is the Weekend Stage curriculum. It holds links, segment labels and times, delivery
  notes of at most 60 words a talk, Take B prompts and Take C twists. `stage.validate_catalogue()` refuses a transcript
  field, and `test_stage.py` runs it.
- **Cases.** `assets/case_bank.json` is the offline fallback. Its companies are fictional and each case has two sets of
  follow-ups. `case.validate_bank()` refuses real company names, out-of-order seats and repeated situations, and
  `test_case.py` runs it. Claude writes the daily case from the rubric in `references/case_design.md`.
- **Interview classics.** `assets/opener_bank.json` holds ten probe cards, each with wordings, a shape, a trap and the
  assets its answer reads from. `case_classics.validate_opener_bank()` refuses a missing field, a wrong slot or text
  that fails Unslop, and `test_case_classics.py` runs it. The opener slide comes from the session, never from today's
  settings, so sessions recorded before openers existed keep their timeline.
- **Passages.** Never edit passage text by hand. Change `assets/passage_sources.json` and run
  `python3 scripts/tools/build_passage_library.py build`. The `verify` command checks every passage against its source.
- **Shipping.** Keep Python compatible with 3.9 and shell scripts compatible with bash 3.2, which are the macOS
  defaults. Add a `CHANGELOG.md` entry. launchd runs the copy in `~/FDE-Impromptu/src`, so run `install.sh` on the Mac
  again after changing runtime code.
