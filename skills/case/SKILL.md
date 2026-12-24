---
name: case
description: Case Drill practice from FDE Impromptu Coach. Run weekday analytics and applied-AI case stories on camera, open them with an interview classic (tell me about yourself, strengths and weaknesses, why here, why hire you), defend the recommendation against hidden follow-ups, and score blind beside the coach. Use for case interview practice, the ten interview classics, a positioning line, story coverage, growth reports, blind spots, real interview outcomes, the Saturday redo, Sunday review, phases, status, history or export. Runs the fde-coach CLI on macOS. Other practices have their own skills.
argument-hint: "[start | prep | score | scorecard | redo | review | phase | growth | classic <n> | real <date> --outcome {advanced|declined} | brief <topic> | status | history | export]"
compatibility: macOS with FDE Impromptu Coach installed (the fde-coach CLI) and a camera; a local transcriber (mlx-whisper or whisper.cpp) for the coach's scores.
---

# Case Drill (one case a weekday, on camera)

This practice runs Monday to Friday at 06:30. A weekend never breaks the streak. A session takes about 30 minutes: 10 to
prepare, 12 on camera and 10 on the scorecard.

1. **Prepare for about 10 minutes, off camera.** The case card opens. It shows a fictional company, one primary metric
   with 2 or 3 guardrail metrics, the situation, the state of the data, one hard constraint, the listener and the story
   spine. The spine has seven beats: Hook, Headline, Clarity, Alignment, Reality, Execution and Open loop. The middle
   four are CARE. The headline is due by 0:30. A `.drawio` problem map beside the card shows the current state and an
   empty *Your Call* area for keywords. The learner settles the business decision and one primary metric first, then
   names the 2 or 3 unknowns that could change the call, then scopes the first milestone to the deadline. Architecture
   comes after that. On Friday the case is the learner's own story, anonymized.
2. **Record for about 12 minutes.** QuickTime records while the slides run. From Monday to Thursday an interview
   classic comes first. This opener lasts 90, 75 or 60 seconds depending on the phase, and it stays hidden until its
   slide. Then comes the story, which lasts six minutes in phase 1 and has an interruption from phase 2. Three
   follow-ups of 75 seconds each appear only on their slides. The learner then asks the listener one question back. The
   recording stops and saves by itself, and the video uploads as private.
3. **Read the scorecard for about 10 minutes.** The Mac makes a local transcript, so no transcription service gets the
   audio. The scorecard shows delivery metrics. The learner enters six blind scores, and one for the opener. Only then
   do they see the coach's scores with evidence, one fix for tomorrow and a top-1% model answer. The opener is scored
   beside the case and never counts in the six dimensions. The rubric is
   `fde-impromptu-coach/references/case_rubric.md`.
4. **Use the weekend.** Saturday at 10:00 offers a redo of the week's weakest case with three new follow-ups. It is a
   bonus and never required. Sunday at 10:00 opens the review page, with no camera. The page has 8-week trends, the
   recurring weak spot, the gap between the learner's scores and the coach's, the week's best story and next week's
   focus, which then shows on every intro slide. The phases are Structure, Pressure and Boardroom. A learner moves up
   only when the gate is met.
5. **Review growth.** `fde-coach case growth --json` shows blind spots and drills. Add `--open` to write and open the
   HTML report. Log real interview outcomes with `fde-coach case real <YYYY-MM-DD> --outcome advanced` or
   `fde-coach case real <YYYY-MM-DD> --outcome declined`. Interview stages and notes stay in local state and do not
   appear in reports.
6. **Practise the interview classics.** The opener asks one of ten common interview questions. The first opener of a
   week is always "tell me about yourself". The others come back according to the learner's ratings, each time in new
   words. Friday's story answers "a challenge" or "your greatest achievement", whichever the story library covers less,
   and ends on "Do you have any questions for us?". Promoted stories fill the story coverage table. The coach checks
   answers about weaknesses and pressure against the growth data, and checks classics 1, 4, 5 and 8 against the
   positioning line in `case.positioning`. The probe cards are in `fde-impromptu-coach/assets/opener_bank.json`.

The design note is `fde-impromptu-coach/references/case_design.md`, and the offline bank is
`fde-impromptu-coach/assets/case_bank.json`.

The CLI is `~/FDE-Impromptu/bin/fde-coach`, written `fde-coach` in this file. If it does not exist, the coach is not
installed. Point the learner to *Install* in the `fde-impromptu-coach` skill and stop. Paths written as
`fde-impromptu-coach/...` are in the repo clone. The installed copy has the same files at `~/FDE-Impromptu/src/...`, so
this skill works from any workspace.

## What to run

Take the arguments from the words after the slash command, or from `$ARGUMENTS` if it was filled in. If there are none,
or the agent loaded this skill from the conversation, use the learner's own words. Run the first row that fits.

| Arguments or words | Run | Tell the learner |
|---|---|---|
| empty, `start`, "record my case", "case practice" | `fde-coach case session --detach` | It records an interview classic (Monday to Thursday), the story, three follow-ups and a question back in about 12 minutes, and saves by itself. If they have not read today's case card, offer `fde-coach case prep` first. Check `fde-coach case status` afterwards. |
| `prep`, "today's case", "what's my case?", "problem diagram" | `fde-coach case prep`. Add `--diagram` to open the `.drawio` problem map too, and `--refresh` to rebuild it. | The domain, the company, the card that opened and the problem map beside it. Never mention the follow-ups. |
| `score`, "score my case", "how did I do?" | Ask for six scores from 1 to 5 in rubric order (Storytelling, Strategy, Domain, System design, Product and business, Leadership under pushback), one for the opener if the case had one, and one fix. Then run `fde-coach case score --self <s1,s2,s3,s4,s5,s6> --opener <n> --fix "<one line>"`. Leave out `--opener` if there was no opener. | Their scores beside the coach's, and the gap. Then offer the scorecard. If they will not score, run `fde-coach case score --skip-self`. |
| `scorecard`, "show my scorecard", "the model answer" | `fde-coach case scorecard --open` | Run it only after recording and the blind self-score. |
| "the transcript missed my headline, it was at 0:18" | `fde-coach case score --headline-at 0:18` | |
| "the scorecard is empty", "transcribe it again" | `fde-coach case analyze --force` | Without a transcriber the scorecard has only the learner's own scores. `fde-coach doctor` shows how to install one. |
| `redo`, "redo my weakest case" (Saturday) | `fde-coach case redo`, then `fde-coach case session --detach` | Which day's case comes back. The three follow-ups are new and stay hidden. |
| `review`, "how was my week?", "next week's focus" | `fde-coach case review --open` | The weak spot and next week's focus. To choose the focus, run `fde-coach case review --focus "<one line>"`. |
| `growth`, "blind spots", "what should I work on?" | `fde-coach case growth --json` | Blind spots, growth areas, delivery metrics and interview readiness. Add `--open` to open the report page. |
| "I advanced after an interview", "log an advanced real interview" | `fde-coach case real <YYYY-MM-DD> --outcome advanced` | Ask for the interview date if it is missing. The stage and note stay local. |
| "I was declined after an interview", "log a declined real interview" | `fde-coach case real <YYYY-MM-DD> --outcome declined` | Ask for the interview date if it is missing. The stage and note stay local. |
| `phase`, "can I move up?", "what's missing?" | `fde-coach case phase` | What is met and what is missing. Run `fde-coach case phase --set <1-3>` only if they ask for it. |
| "keep this story", "promote 2026-11-11" | `fde-coach case promote <YYYY-MM-DD>` | The story is in the local library, never in the repo, tagged with the classics it answers. |
| `classic <n>`, "practise tell me about yourself", "make today's opener why should we hire you" | `fde-coach case generate --classic <n>`. The numbers are 1 about you, 2 strengths and weaknesses, 3 why here, 4 five years, 5 why hire you, 8 why leaving, 9 stress and pressure. On a Friday, 6 or 7 reframes the story. | The case stays and only the opener changes. Its wording stays hidden until its slide. Add `--replace` for a new case too. |
| "my positioning line is ...", "save my positioning line" | `fde-coach config --set 'case.positioning=...'` | The line is saved in local config. The scorecard prompt sends it to Claude, which checks classics 1, 4, 5 and 8 against it. |
| "story coverage", "which questions have no story?", "my weakness evidence" | `fde-coach case growth --json` | The interview classics section has the opener measures, the story coverage and the self-evidence. Briefs never appear. |
| "no openers this week", "openers on Mon and Wed only" | `fde-coach config --set case.opener.enabled=false` or `fde-coach config --set 'case.opener.days=["Mon","Wed"]'` | Friday's story framing and its question back stay. |
| `export`, "export to my tracker", "my Questions tab" | `fde-coach case export --since <YYYY-MM-DD> --out ~/FDE-Impromptu/case/questions.csv`. For the Stories tab, `fde-coach case export --since <YYYY-MM-DD> --stories --out ~/FDE-Impromptu/case/stories.csv`. | The file's path, in the tracker's columns. Do not print or read the CSV here, because Friday story briefs stay out of the chat. |
| "my mentor scored my video", "log a mock interview" | `fde-coach case human-score <YYYY-MM-DD> --scores <s1,s2,s3,s4,s5,s6> --by "<name>"`. For a mock interview, add `--hire yes` or `--hire no`. | How the three scorers agree. The Sunday review tracks it. |
| "never say my client's name", "flag my employer's name" | `fde-coach config --set 'case.private_names=["NAME"]'` | The names stay in local config. The scorecard flags them, and they are removed before the coach sees a transcript. |
| `brief <topic>`, "make today's case about Databricks" | `fde-coach case generate --replace --brief "<topic>"` before recording | The new domain and company. The follow-ups stay hidden. |
| "a case from the bank", "offline case" | `fde-coach case generate --replace --source bank` | |
| `status`, `streak`, "is my case done?" | `fde-coach case status` | |
| `history` | `fde-coach case history` | |
| "move it to 7:00", "case on Mon, Wed and Fri only" | `fde-coach config --set case.time=07:00` or `fde-coach config --set 'case.days=["Mon","Wed","Fri"]'` | The schedule is reinstalled. |
| "my Friday stories" | `fde-coach config --set 'case.stories=["STORY ONE","STORY TWO"]'` | The stories stay in local config, never in the repo. They must be anonymized, with no client names. |
| `upload`, "the upload didn't happen" | `fde-coach case upload` | |
| anything else | the table in the `fde-impromptu-coach` skill | |

## Rules

1. **Keep the follow-ups hidden.** The three follow-ups, the interruption and the opener stay hidden until the day is
   recorded. They stay off the case card, off the `.drawio` problem map and out of the chat. Do not read the deck or the
   state file to find them. In phase 3 the whole brief is hidden. It appears on its slide, and no problem map is written
   before recording.
2. **Score blind first.** Ask for the learner's six scores, and the opener score, before you show, read or describe the
   coach's. Do not open the coach JSON or the scorecard until they have scored
   (`fde-coach case score --self 3,4,2,3,3,4`) or skipped it (`fde-coach case score --skip-self`). Never write model
   answers into the chat for an unrecorded day.
3. **Prepare before the camera.** If they start without the prep, ask once whether they have read the card.
4. **Run it detached.** Always use `--detach`, then check `fde-coach case status`.
5. **Record once a day.** If today is recorded, say so. Record again only if they ask
   (`fde-coach case session --force --detach`).
6. **Use fictional companies only.** Never write a case about a real client or the learner's employer, and never put
   client names in the repo. Friday stories and `case.private_names` live in local config. When the scorecard flags a
   name, remind them to anonymize.
7. **Videos stay private.** Never change `youtube.privacy_status` unless the learner asks.
8. **Inspect every `.drawio` diagram.** Use a light theme (`background="#FFFFFF"`) with no visible grid (`grid="0"`,
   `page="0"`) and black ink (`#111111` or `#555555` on `#FFFFFF` or `#FAFAFA`). Look at the rendered diagram and fix
   spacing, text fit and connector routing before you show it to the learner.
9. **Unslop before presenting.** Run the pass in `fde-impromptu-coach/references/unslop.md` on any text you write for
   the learner before you show it. Scan for each numbered pattern, rewrite the violations, and keep the meaning and
   tone. Transcript quotes stay verbatim. Never open hidden follow-ups or the coach JSON to run the pass.
10. **Growth reports stay blind first.** Do not reveal a session's coach scores, move ratings or fix check before the
    learner scores or skips the self-score.
11. **Real interview stages and notes stay local.** Do not send them to an external model, and do not put them in chat,
    HTML reports or public files.
12. **The interview classics are about the learner's real career.** `case.positioning` is in local config, never in the
    repo, and the scorecard prompt sends it to Claude. The coach flags and removes the names in `case.private_names`, as
    it does for Friday stories. The story coverage shows the coach's labels and scores, never a brief.
