---
description: "Design, scoring, growth rules and safety for Case Drill"
---

# Case Drill: design

Case Drill is a weekday practice on camera. It runs Monday to Friday at 06:30 and counts its streak in practice days. It
uses the shared practice engine (`fdecoach/practice.py`) with `media="video"` and the engine's days filter (`case.days`).
QuickTime records the camera while a timed deck runs, and the recording uploads as private without any editing. Saturday
brings an optional redo and Sunday a review page with no camera. Neither day can break the streak.

## What it trains

Interviews for Forward Deployed Engineer, Solution or Enterprise Architect and AI Engineer roles test how you handle
follow-up questions. Each case makes the learner use system design, product design and business judgement, told as a
story that starts a conversation. Each session ends with one fix. Tomorrow's intro slide shows it, and on Saturday the
week's weakest case comes back with new follow-ups.

1. **Case card and problem map, off camera, about 10 minutes** (`fde-coach case prep`). A local HTML card
   (`YYYY-MM-DD_Case_card.html`) shows a fictional company, the domain and its metrics, the situation, the data reality,
   one hard constraint, the listener and what they care about, the time box and the story spine. A companion draw.io map
   (`YYYY-MM-DD_Case_problem.drawio`) shows the current state. The next section describes it.
2. **On camera, about 12 minutes** (`fde-coach case session --detach`). The learner answers an interview classic (Monday
   to Thursday), tells the story, takes an interruption from phase 2, answers three hidden follow-ups and asks one
   question back.
3. **The scorecard, about 10 minutes.** The learner gets a local transcript and delivery metrics computed in code. They
   score themselves blind. Then they see the coach's scores with evidence, the one fix and a top-1% model answer.

### The problem map

The map lets the learner understand the problem in the first minute without giving away the answer. The card links to it.
`fde-coach case prep --diagram` opens it, and `fde-coach case prep --diagram --refresh` rebuilds it.

- **It has three lanes.** The first has the messy data inputs and the domain metrics. The second has the broken workflow,
  the pain metric and the hard constraint. The third has the listener, the ask and an empty *Your Call* area for
  keywords, laid out by the seven beats.
- **It uses a light theme** (`background="#FFFFFF"`, black ink, `grid="0"`).
- **Claude draws it from the rubric below** (`case.diagram_source`). For offline runs and Friday stories, a builder in
  `case_card.py` draws it. The coach checks every diagram for layout, text fit and routing before it shows it.
- **It keeps the learner's notes.** Repeated `case prep` runs keep a map that is already on disk, with any *Your Call*
  keywords, until `--refresh` or `generate --replace`.
- **It never spoils the session.** The follow-ups, the interruption and any solution architecture never appear on the
  card or the map. In phase 3, where the learner sees the case for the first time on camera, no map is written before
  recording.

## The story spine

The story has seven beats that scale to the session's story length (`story_seconds`): 6:00 in phase 1, 5:00 in phase 2,
and 3:00 or 10:00 in phase 3. Beats 3 to 6 are the learner's CARE framework.

* **Prepare in this order, before any architecture.** Name the business decision and one primary success metric. List the
  2 or 3 unknowns that could change the recommendation most. Then scope the first decision-ready milestone inside the
  case's deadline or constraint. Leave the detailed architecture until those are clear.
* **Start the headline by 0:30.** The hook and headline window closes at **0:30** from the start of the story
  (`HEADLINE_BY_SECONDS = 30`). The deck marks it on the bar, and the phase 1 gate uses it. A headline that starts by
  **0:20** is the top-1% pace (`HEADLINE_ELITE_SECONDS = 20`).
* **The beats always add up to the story length.** Every card and slide scales the seven budgets to `story_seconds`. At
  6:00 they are `20 + 25 + 65 + 55 + 85 + 85 + 25 = 360` seconds. At 5:00 they are
  `15 + 20 + 55 + 45 + 70 + 70 + 25 = 300` seconds.

| Beat | Seconds at 5:00 | Seconds at 6:00 (phase 1) | What you say |
|---|---|---|---|
| 1 Hook | 15 | 20 | A point of view or a tension that makes the listener want to hear more, short enough to leave room for the headline |
| 2 Headline | 20 | 25 | The recommendation and the outcome it buys, started by 0:30 (0:20 for a 5), before any background |
| 3 Clarity | 55 | 65 | The decision behind the problem, one primary success metric, 1 or 2 guardrails, and the 2 or 3 unknowns that could change your call |
| 4 Alignment | 45 | 55 | Who wins and who loses: the sponsor, the skeptic and the trade-off to put to them |
| 5 Reality | 70 | 85 | Data and its quality, an architecture shaped by the messy feeds, evals and the top two failure modes, build or buy, cost and latency |
| 6 Execution | 70 | 85 | The first decision-ready milestone scoped to the deadline or constraint, adoption, honest value math (baseline, target, value against cost, and which denominators are missing) and the go/no-go gate |
| 7 Open loop | 25 | 25 | A real choice or question that invites the listener in |

## Session (deck)

| # | Slide | Seconds | What the learner does |
|---|---|---|---|
| 1 | Intro | 15 | Sees the day, phase, domain, listener, the fix carried from the last scorecard and this week's focus |
| 1a | Opener (Monday to Thursday) | 90, 75 or 60 | Answers one interview classic, seen only on its slide and asked by the phase's receiver, with a headline, proof and a bridge |
| 2 | Cold brief (phase 3 only) | 120 | Reads the case for the first time and prepares in silence |
| 3 | The story | 360, 300, 180 or 600 | Tells the case. Phase 1 shows the seven beats, phase 2 shows "Hook / Headline / CARE / Open loop" and phase 3 shows nothing. The bar has a "headline by 0:30" mark, and "Wrap up" appears 30 seconds before the end |
| 3a | Interruption (from phase 2) | 30 | Answers the listener, who interrupts at a random point 90 to 150 seconds into the story ("Stop. Why should I believe that number?"). The story then continues on its own slide |
| 4 | Reset | 15 | Breathes. Three follow-ups are next |
| 5 to 7 | Follow-ups 1 to 3 | 75 each | Answers the listener's seat (money, risk, the decision), the technical skeptic (evals, failure modes, data, scale, security, cost) and people or the domain (adoption, regulation, ethics, change). "Next step, then stop" appears at 60 seconds |
| 8 | Question back | 30 | Asks the listener one question that moves the decision forward. On Fridays the interviewer asks "Do you have any questions for us?" |
| 9 | Closing | none | Sees the review cue and the three follow-ups |

A phase 1 session from Monday to Thursday lasts 12 minutes and 15 seconds. The YouTube chapters are Intro, Opener (when
there is one), Story, Follow-up 1 to 3 and Question back. The cold brief belongs to the intro or the opener chapter, and
the interruption to the story. `case_deck.slide_plan` is the single timeline. The recorder's length, the chapters and the
speaking windows that the metrics measure all come from it. `case.min_video_seconds` (300) is the shortest take the coach
keeps without asking.

## Phases

The weeks are a guide. A phase moves up only when its gate is met and at least `case.min_weeks_per_phase` (4) weeks have
passed in it. The Sunday review checks this. `fde-coach case phase` shows the gate and what is missing, and `--set N`
overrides it.

| Phase | Story | On screen | Follow-ups | Gate to leave it |
|---|---|---|---|---|
| 1 Structure (weeks 1 to 4) | 6:00 | the seven beats | friendly | The headline comes within 30 seconds in 4 of the last 5 sessions, and Storytelling and Strategy average at least 3 |
| 2 Pressure (weeks 5 to 8) | 5:00, interrupted | four cue words | skeptical | Every dimension averages at least 3.5 over two weeks, and no follow-up answer is still running when its slide ends |
| 3 Boardroom (weeks 9 to 12) | 3:00 for executives and 10:00 for a deep dive, alternating, with 2:00 to prepare on camera | nothing | a two-person panel (the listener and a Chief Architect) | Every dimension averages at least 4 over two weeks, and a human scores a mock interview "would hire" |

## Cases

* **Monday to Thursday bring a new case.** In months 1 and 2 (program weeks 1 to 4 and 5 to 8, counted from the first
  recorded case), the four days take the month's four domains in order. Month 1 has financial services, telecom,
  healthcare, and retail and supply chain. Month 2 has insurance, manufacturing, energy and utilities, and the public
  sector. Month 3 takes its cases from `case.target_roles` and rotates every domain, modernization and enterprise
  knowledge included.
* **Friday is the learner's own story.** The brief comes from `case.stories` in the local config, in rotation, and never
  from the repo. When the list is empty the brief is "a project where your first plan failed: what you saw, what you
  changed, what shipped, and the number that proved it". Its follow-ups come from the bank's story pool and ask about
  decisions and what the learner would do differently. The brief is never sent to Claude and stays off YouTube.
* **Claude writes each weekday case** from the rubric below. The coach compares it with the history
  (`questions.is_duplicate` on the situation, and no company name twice). After two attempts it uses
  `assets/case_bank.json`, which has 46 fictional cases in ten domains. Each has two sets of follow-ups (the second for
  the Saturday redo), its own interruption and metrics for the card. `case.validate_bank()` refuses a real company name,
  a missing field, a follow-up set out of seat order and a repeated situation. `test_case.py` runs it.
* **A brief targets an interview.** `fde-coach case generate --replace --brief "Databricks FDE, lakehouse and agents"`
  works before recording. Offline, the coach picks the bank case that shares the most words with the brief.

<!-- case-rubric:start -->
## Writing a case

The learner explains one analytics or applied-AI use case on camera, like a top-1% consultant, then answers three
follow-ups they have not seen. Write the case they get today.

1. **A fictional company.** Invent a name of two or three words that is not a real company, brand or product, and give its
   size in concrete numbers. Never use a real client or employer.
2. **A business problem, not a technology.** The situation is what the listener feels: lost revenue, rising risk, slow
   service, wasted stock. Write one or two sentences, 20 to 60 words, with at least one concrete number **and its explicit
   unit or denominator** (for example "32% of seasonal units", "$95 million in lost card spend a year", "14% of claims on
   first submission"). Then the learner can do honest value math without guessing what a percentage measures.
3. **Analytics mixed with applied AI.** Use forecasting, risk scoring, personalization, document AI, RAG and agents,
   anomaly detection, optimization, computer vision or modernization with AI.
4. **The data reality.** Say what data exists, where it lives and where it is messy: late feeds, patchy sensors, free
   text, two systems that disagree. Write 10 to 45 words.
5. **One hard constraint** of one kind: budget, timeline, regulation or politics. Write 8 to 30 words. When
   `constraint_kind` is `"timeline"`, name a concrete horizon and what decision or workflow must be ready by then, so the
   learner can scope a realistic first milestone inside the deadline.
6. **One senior listener** with what they care about in this moment (3 to 12 words, lower case).
7. **The ask** starts with a verb and names what to design (5 to 20 words).
8. **Case-fit metrics** (`metrics`). Give three or four metrics for **this** company and operation, 2 to 6 words each. The
   first is the primary outcome metric for the listener's decision, and the other 2 or 3 are operational or risk
   guardrails. Never add metrics from another part of the domain. For example, never put grocery `"fresh waste %"` on a
   fashion markdown case, or `"non-revenue water %"` on an electricity grid case.
9. **An interruption.** Write one line of 4 to 16 words that the listener says in the middle of the story, specific to the
   case ("Stop. Why should I believe an 18% drop in write-offs?").
10. **Two sets of three follow-ups.** Set 1 is for today and set 2 is for a Saturday redo, so set 2 asks different things.
    Each set goes in this order: `listener` (money, risk or the decision they own), `skeptic` (evals, failure modes, data
    quality, scale, security, latency, cost per transaction, build or buy), `people` (adoption, regulation, ethics,
    change, frontline trust). Each question has 10 to 35 words, ends with "?" and is specific to this case's numbers, data
    and constraint. Match the tone the day asks for: friendly in phase 1, skeptical in phase 2, a two-person panel in
    phase 3.
11. **Plain spoken English.** Use no buzzwords, no markdown, no angle brackets and no line breaks.

## Case output schema

Return exactly this JSON and nothing else. `techniques` has one to three values from the list you were given. `metrics`
has three or four metrics specific to this case, with the primary outcome first and then 2 or 3 guardrails.

```json
{
  "case": {
    "company": "Harbourline Bank",
    "company_profile": "A mid-size retail bank with 1.4 million customers and a 120-agent collections team",
    "situation": "Collections calls every overdue borrower in the same order, oldest debt first, while 90-day arrears rose from 2.1% to 3.4% of balances in a year.",
    "data_reality": "Payment history sits in the core banking system, call outcomes in a dialler log that drops a third of dispositions, and hardship notes are free text.",
    "constraint": "Fair-practice rules limit when and how often a borrower can be contacted, and there is no new headcount.",
    "constraint_kind": "regulation",
    "listener": {"role": "Chief Risk Officer", "cares": "bad-loan losses without a conduct finding"},
    "ask": "Design AI-driven prioritization and next-best action for collections.",
    "metrics": ["90-day roll rate", "cure rate", "right-party contact rate", "conduct breach count"],
    "techniques": ["risk_scoring", "optimization"],
    "interruption": "Stop. Why should I believe an 18% drop in write-offs?",
    "follow_ups": [
      [
        {"seat": "listener", "text": "If I fund this, what does it save us in write-offs in year one, and when do I see it?"},
        {"seat": "skeptic", "text": "How do you know the model works before it touches a real borrower, and what is your fallback when the dialler log is wrong?"},
        {"seat": "people", "text": "My agents have called in the same order for ten years. Why would they follow a score they do not understand?"}
      ],
      [
        {"seat": "listener", "text": "What decision do you need from me this quarter, and what happens to arrears if I say no?"},
        {"seat": "skeptic", "text": "Hardship notes are free text. How do you stop the model treating a vulnerable borrower as a likely payer?"},
        {"seat": "people", "text": "How do you show the regulator that a prioritized queue is not unfair to any group of borrowers?"}
      ]
    ]
  }
}
```
<!-- case-rubric:end -->

<!-- case-diagram-rubric:start -->
## Drawing the problem map (.drawio)

Turn today's case into a clean `.drawio` (`<mxfile>`) diagram of the problem. In 30 seconds the learner should understand
the messy data, the broken workflow, the hard constraint and the listener's decision, before they form their own
recommendation.

1. **Light theme with the grid hidden.** Set `<mxGraphModel dx="1240" dy="760" grid="0" gridSize="10"
   guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1"
   pageWidth="1240" pageHeight="760" background="#FFFFFF" math="0" shadow="0">`. A canvas of `1240 x 760` keeps all three
   lanes readable at 100% zoom on a laptop. Never show a grid (`grid="0"`), page-break lines (`page="0"`) or drop shadows
   (`shadow="0"`).
2. **Black ink and large text.** Use only these colors: `#FFFFFF` for the canvas and primary cards, `#FAFAFA` for grouping
   or callout fills, `#111111` for primary ink and strokes, `#555555` for secondary labels and dashed boundary strokes,
   and `#D4D4D4` for inner borders. Saturated hex colors (navy, blue, amber, red, green) are rejected. Use
   `fontFamily=Helvetica` and a `fontSize` of at least `12` (`13` or `14` on problem cards, `20` bold on the title). Pad
   each box (`spacingLeft=12;spacingRight=12;spacingTop=8;spacingBottom=8`) and keep the lines short.
3. **Three lanes and an empty *Your Call* area.** Keep at least `24 px` of outer margin and `16 px` between sibling cards.
   Use these exact `mxCell` IDs:
   * Lane 1, data reality and metrics: `data_1` to `data_N` (1 to 3 inputs, with messy feeds or missing labels marked
     `dashed=1;dashPattern=6 4;fillColor=#FAFAFA;`) and `metrics` (one primary outcome and 2 or 3 guardrails that fit
     the case).
   * Lane 2, current state and pain: `company` (fictional name and scale), `situation` (what is broken today with its
     number and denominator, `strokeWidth=2;strokeColor=#111111;`) and `constraint` (the hard budget, timeline,
     regulation or politics limit, dashed).
   * Lane 3, who decides and Your Call: `listener` (role and goal), `ask` (what to design) and `your_call`, which contains
     five blank keyword boxes (`call_headline`, `call_clarity`, `call_reality`, `call_execution`, `call_open_loop`). Order
     them so the learner notes the decision, one metric, the unknowns and the deadline milestone before any architecture.
   * Footer: `guardrail` (the time on camera and a reminder not to recite the diagram).
4. **Clean orthogonal edges.** Route connectors with `edgeStyle=orthogonalEdgeStyle;rounded=1;
   strokeColor=#111111;`, or dashed `#555555` for the constraint. Set explicit `exitX`, `exitY`, `entryX` and `entryY`
   anchors and `labelBackgroundColor=#FFFFFF`, so arrows never cross unrelated boxes or touch borders.
5. **No spoilers.** Never include the follow-up questions, the interruption or a proposed solution architecture.
6. **Inspect the diagram before you return it.** Trace every vertex box `(x, y, width, height)`, the height of its wrapped
   text at its font size, the lane alignment and each connector path. Fix any overlapping boxes, clipped text, crooked
   connectors or cramped labels. Say what you checked and fixed in `inspection`.

## Diagram output schema

Return exactly this JSON and nothing else. `xml` is a complete `<mxfile>` document.

```json
{
  "xml": "<mxfile host=\"fde-coach\"><diagram id=\"case-problem\" name=\"Problem Space\"><mxGraphModel dx=\"1240\" dy=\"760\" grid=\"0\" gridSize=\"10\" guides=\"1\" tooltips=\"1\" connect=\"1\" arrows=\"1\" fold=\"1\" page=\"0\" pageScale=\"1\" pageWidth=\"1240\" pageHeight=\"760\" background=\"#FFFFFF\" math=\"0\" shadow=\"0\"><root><mxCell id=\"0\"/><mxCell id=\"1\" parent=\"0\"/></root></mxGraphModel></diagram></mxfile>",
  "inspection": "Verified white background, grid=0, monochrome #111111/#555555 ink, 1240x760 laptop fit, >=14px card gaps, unclipped text heights and non-crossing orthogonal connectors."
}
```
<!-- case-diagram-rubric:end -->

## Scoring

There are six dimensions, scored 1 to 5 (`references/case_rubric.md`). A 3 is a solid senior answer, and a 5 is a top-1% answer.
The learner has already seen the problem map, so reciting its facts to the listener limits Strategy, Domain and System
design to 2 or 3. A 4 or 5 turns those facts into a sharper decision, guardrails for the messy data and explicit value
math. The learner scores blind first (`fde-coach case score --self 3,4,2,3,3,4 --fix "one line"`). The coach's scores stay
hidden until then, or until `--skip-self`.

* **Transcription runs on the Mac** (`fdecoach/transcribe.py`). It tries mlx-whisper first, then whisper.cpp
  (`transcription.engine`), and returns word timestamps. The initial prompt contains fillers, so "um" and "uh" stay in the
  transcript. No transcription service gets the audio. Without a transcriber, the learner still scores themselves, and
  `fde-coach doctor` says how to install one.
* **Code computes the delivery metrics** from the word timestamps and the deck's speaking windows: words per minute,
  fillers per minute, time to headline, longest pause and seconds per follow-up answer. The headline is the first sentence
  with a recommendation marker such as "I recommend" or "my recommendation", timed from the start of the story.
  `--headline-at M:SS` corrects a miss.
* **The coach scores through headless Claude**, the same way the questions are written. The reply is strict JSON, checked
  like the exec answer key. Each dimension has a score, one evidence quote that must be in the transcript, its timestamp
  and one sentence of feedback. The reply also has the single fix, the top-1% model answer in seven beats, and model
  answers to the follow-ups and the interruption, headline first and at most 45 words. The coach removes the names in
  `case.private_names` before the transcript leaves the Mac.
* **The fix on tomorrow's intro** is the learner's own `--fix` when they give one, and otherwise the coach's. The coach's
  fix shows only after the learner has scored blind or skipped it. The status, the review, the trends, the export, the
  redo pick and the gate also use the coach's scores only after the blind self-score.

## Weekend

* **Saturday** (`case.redo_day`). `fde-coach case redo` rebuilds the week's lowest-scoring case with its second set of
  follow-ups. The scorecard shows the change per dimension. The redo is a bonus.
* **Sunday** (`case.review_day`). `fde-coach case review --open` writes the review page. It has 8 weeks of scores per
  dimension as inline SVG charts, metric trends, the recurring weak spot, the gap between the learner's scores and the
  coach's, and the week's best story. `fde-coach case promote DATE` keeps that story in a local library. The page also
  sets next week's single focus, which shows on every intro slide.

## Calibration and safety

* `fde-coach case human-score DATE --scores 3,3,4,2,3,3 --by NAME --hire yes|no` logs a human's scores. The review shows
  how often the learner, the coach and humans agree, exactly and within 1. When the coach averages more than 0.75 above
  humans over 4 human-scored videos, the review says so, and the scoring prompt gets those videos as calibration anchors.
* `case.private_names` is in local config only and is empty by default. The scorecard flags any of these names, and any
  company-like name that the brief did not contain, and reminds the learner to anonymize.

## Export

`fde-coach case export --since DATE [--out FILE]` prints or writes CSV for the Questions tab of a job tracker. The columns
are Question, Category, My rating (1-5), Next drill, Better answer (headline first), Company, Asked on, Times asked and
Last drilled. `--stories` prints the Friday stories for the Stories tab.

## Settings (`fde-coach config --set case.KEY=VALUE`)

- **Schedule.** `enabled`, `days` (`["Mon","Tue","Wed","Thu","Fri"]`), `time` (06:30), `redo_day` (Sat), `review_day`
  (Sun) and `weekend_time` (10:00). Changing any of these reinstalls the schedule.
- **Sources.** `source` is `auto`, `claude` or `bank`. `diagram_source` is `auto`, `claude` or `template`.
- **Lengths.** `intro_seconds`, `cold_brief_seconds`, `interruption_seconds`, `reset_seconds`, `follow_up_seconds`,
  `question_back_seconds`, `wrap_up_cue_seconds` and `min_video_seconds`.
- **Pages.** `open_card_when_ready` and `open_diagram_when_ready`.
- **Progress.** `min_weeks_per_phase`.
- **The learner's own material, never in the repo.** `stories`, `target_roles`, `private_names` and `positioning` (one
  sentence).
- **Openers.** `opener.enabled` (true), `opener.days` (`["Mon","Tue","Wed","Thu"]`) and `opener.seconds` (`[90, 75, 60]`,
  one per phase).
- **Other sections.** `transcription.*` and `youtube.case_playlist_id`.

## Growth layer

`fde-coach case growth [--json] [--open] [--weeks N]` reports blind spots, observed moves, delivery measures, growth
drills and real interview readiness. The default window is eight weeks. The command reads local Case Drill history. It
writes an HTML report only with `--open`.

### Blind spots and carried fixes

The report compares the learner's and the coach's scores for each rubric dimension over the last six sessions that have
both. It needs four such pairs before it names a quadrant.

| Quadrant | Rule |
|---|---|
| Blind spot | The learner's average is at least 0.75 above the coach's, with a one-point gap in at least half the pairs |
| Hidden strength | The learner's average is at least 0.75 below the coach's, with a one-point gap in at least half the pairs |
| Known strength | The gap is within 0.75, and the coach's average meets the phase bar |
| Known weakness | The gap is within 0.75, and the coach's average is below the phase bar |
| Mixed | The gap is over 0.75, but fewer than half the pairs have a one-point gap |

Two or more human-scored videos in the last eight weeks can confirm a blind spot. The human scores must average at least
0.75 below the learner's. Otherwise the report marks the blind spot coach-only. With fewer than two such videos it says
that there is not enough human data.

When a previous fix exists, the coach checks the next transcript for it and answers `yes`, `partly` or `no`. A `yes` or
`partly` needs a verbatim quote and a timestamp. If the quote is not in the transcript, the check counts as missing. The
coach also names the rubric dimension that its fix targets. Three low-gain fixes in five observations can create a
stuck-habit growth area. Fix follow-through counts `yes` and `partly` as applied, and its target is 70% through session
20.

### Observable moves

The coach checks these 15 moves against the transcript. A hit needs a verbatim quote and a timestamp. `concede_hold` is
missing when no follow-up challenged a claim.

| Move key           | Dimension       | Observed behavior                                                    |
|--------------------|-----------------|----------------------------------------------------------------------|
| `listener_outcome` | Storytelling    | Name the listener's desired outcome in the headline                  |
| `decision_first`   | Strategy        | Name the business decision before architecture                      |
| `one_metric`       | Strategy        | Choose one primary metric and one or two guardrails                  |
| `unknowns`         | Strategy        | Name two or three unknowns that could change the recommendation      |
| `sponsor_skeptic`  | Leadership      | Name who wins, who resists and the trade-off                         |
| `messy_data`       | Domain          | Link a messy data feed to an operational guardrail                   |
| `failure_modes`    | System design   | Name two failure modes and their guardrails                          |
| `eval_plan`        | System design   | State offline evaluation and a shadow check                          |
| `cost`             | System design   | State transaction cost or running cost                               |
| `milestone`        | Product         | Scope a decision-ready milestone to the deadline                     |
| `value_math`       | Product         | State baseline, target, value and cost, with missing data flagged    |
| `open_loop`        | Storytelling    | End on a real choice for the listener                                |
| `answer_first`     | Leadership      | Start each follow-up answer with the answer                          |
| `concede_hold`     | Leadership      | Concede a fair point and hold the decision line when challenged      |
| `question_back`    | Leadership      | Ask a question that moves the decision forward                       |

### Delivery measures and trend rules

The scorecard shows four more measures:

| Measure                   | Calculation                                             | Target          |
| ------------------------- | ------------------------------------------------------- | --------------- |
| Thinking time and freezes | Median adjusted latency, and the count above 5 seconds  | Under 5 seconds |
| Pressure filler delta     | Difference in fillers per minute, rounded to 0.1        | At most 0       |
| Card read-back            | Share of distinct normalized four-word phrases repeated | Under 20%       |
| Hedged openings           | Count of literal hedges across four openings            | 0 of 4          |

- **Thinking time.** For each follow-up, the adjusted latency is the time from slide start to the first spoken word, minus
  the estimated reading time at four words per second, and never below zero. The report shows the median latency and
  counts freezes above five seconds.
- **Pressure filler delta.** It compares fillers per minute in the interruption, follow-ups and question back with the
  rate in the story. It is missing when either group has no speaking time.
- **Card read-back.** It counts the distinct normalized four-word phrases from the company profile, situation, data
  reality, constraint and ask that the learner repeats exactly in the story, as a percentage. It is missing for Friday
  stories.
- **Hedged openings.** They are counted in the first 30 seconds of the story and the first ten words of each follow-up.
  The hedge phrases are `i think`, `i guess`, `i feel like`, `i suppose`, `maybe`, `probably`, `perhaps`, `hopefully`,
  `a little bit` and `i'm not sure`.

The scoreboard has 22 rows: six rubric averages, 15 move rates and the calibration error. Trends compare the latest five
sessions, redos excluded, with the five before them. Both windows need five samples. Scores and calibration error need a
0.5-point change, and rates need 20 percentage points. Timing and count measures need a 20% relative change and an
absolute change of at least 0.5 seconds or one count. Any smaller change is `steady`.

### How growth areas are ranked

The report merges candidates for the same dimension, keeps the top three and gives each one drill and one watch metric.

| Candidate | Priority | When it applies |
|---|---|---|
| Confirmed blind spot | `4.0 + mean gap` | Human scores confirm it |
| Coach-only blind spot | `3.0 + mean gap` | Only the coach's scores show it |
| Stuck habit | `3.0 + fix share` | Three low-gain fixes in five observations |
| Dimension below the phase bar | `2.0 + phase-bar gap` | The two-week average is below the bar over at least five scored sessions |
| Context dip | `1.0 + dip` | At least six sessions, redos excluded, with an average at least 0.5 below the eight-week average |
| Composure flag | `1.0 + freezes per session` | Two or more freezes, or a filler delta over 1.0, in the latest ten sessions |
| Single move | `1.0 + (0.8 - move rate)` | A move below 80% over at least five sessions where it applies |

A drill for a blind spot or for a dimension below the bar uses the lowest-rate move under 80% in that dimension, once
five sessions exist. Before that it uses the dimension's focus line. A stuck-habit drill uses the dimension's lowest-rate
move after five sessions, even when its rate is 80% or more. A context dip uses a brief for that listener family. A
single move uses its own drill line.

Listener roles map to fixed families. Context and seat summaries show group averages, counts and overruns, never the text
of a follow-up. Saturday redos count for calibration and move rates, but not for score trends, delivery trends or context
dips.

### Real interview outcomes

Log a completed interview loop with one command:

* `fde-coach case real <YYYY-MM-DD> --outcome advanced`
* `fde-coach case real <YYYY-MM-DD> --outcome declined`

`--stage` and `--note` are optional. The command stores them in local `~/FDE-Impromptu/state/case.json`. The report shows
only the outcome counts and the average coach score from the 14 days before each loop. Stage and note values never go to
Claude and never appear in the HTML report.

## Interview classics

Ten questions come up in most interviews. Each answer reads from four assets: a positioning line, an index of stories with
numbers, evidence of how the learner grows, and a reason for the target company. People often rehearse one script per
question, and a script fails when the wording, the listener or the follow-up changes. Case Drill practises the ten inside
the case, with no practice or streak of their own, and keeps the four assets current. `assets/opener_bank.json` has the
probe cards, with wordings, the shape of a top answer, the trap and the assets each one reads from.
`case_classics.validate_opener_bank()` checks them.

| Classic | Where it is practised | Reads from |
|---|---|---|
| 1 Tell us a bit about yourself | the opener, first of every week | positioning line, evidence index |
| 2 Strengths and weaknesses | the opener | self-evidence |
| 3 Why do you want to work here? | the opener | target reason, evidence index |
| 4 Where do you see yourself in 5 years? | the opener | positioning line, self-evidence |
| 5 Why should we hire you? | the opener | evidence index, target reason |
| 6 A challenge at work and how you dealt with it | the Friday story | evidence index |
| 7 Greatest professional achievement | the Friday story | evidence index |
| 8 Why are you leaving your current job? | the opener | positioning line, target reason |
| 9 How do you handle stress and pressure? | the opener | self-evidence, evidence index |
| 10 Do you have any questions for us? | the Friday question back | target reason |

* **The opener.** From Monday to Thursday (`case.opener.days`) one classic opens the case on its own slide, after the intro
  and before the brief and the story. It stays hidden until then. The receiver gets more senior with the phase. A
  recruiter checks fit and a clear story, a hiring manager checks proof, and a VP with a Chief Architect check judgment
  and range. The time drops from 90 to 75 to 60 seconds. Phase 1 shows the shape (headline, proof, bridge), phase 2 shows
  three cue words, and phase 3 shows nothing. Classics 3, 4, 5 and 8 name the target role when one is known. It comes from
  today's brief, then the month-3 role, then the first of `case.target_roles`.
* **Rotation.** The first opener of a week is always classic 1. The other days pick from 2, 3, 4, 5, 8 and 9 by the
  earliest next-drill date in the export's spacing table (`NEXT_DRILL_DAYS`). A rating of 1 comes back in 2 days, a 5 in
  30 and an unrated one in 7. The last opener's classic never repeats straight away. Each repetition uses the next
  wording. A Saturday redo repeats that day's classic in a wording not used that week. `fde-coach case generate
  --classic N` swaps today's opener, or reframes Friday's story with 6 or 7, and keeps the case.
* **The timeline.** The opener slide comes from the session (`session["opener"]`), never from today's settings. A session
  recorded before openers existed keeps its windows, metrics and chapters.
* **Scoring.** The opener is scored beside the case and never inside the six dimensions, so trends, quadrants and gates do
  not move. The learner scores it blind (`--opener N`), with or before the six. The command refuses it once the coach's
  scores are visible. The coach returns an `opener` block with a score and a verbatim quote, four moves (answer first,
  proof with a number, fits the receiver, bridge), the trap check and a model answer of at most 60 words. A move or trap
  quote that is not in the transcript is kept as missing and never causes a second attempt. The session stores a short
  summary in `coach.opener`.
* **Code metrics.** Time to first claim runs from the opener slide to the end of the first sentence, minus reading time at
  four words a second. Its target is 10 seconds or less in 4 of 5. A hedged opening uses the same hedge list. Self
  read-back is the share of four-word phrases after the first sentence that repeat the last answer to the same classic. It
  is flagged over 40%. The first sentence is exempt, so a stable positioning line can repeat. None of these enter the
  story, filler or pressure numbers.
* **Friday.** The story is told as the answer to classic 6 or 7, whichever the story library covers less. The coach
  compares how many stories average 4 or more, then how many exist, and a tie alternates. The question back is the
  interviewer's "Do you have any questions for us?". The coach names the kind of question the learner asked (their
  problem, how they decide, the open objection, or none) and writes one good question of each kind.
* **The evidence index.** For a Friday story the coach also returns `probes`, the classics it can answer (from 1, 2, 5, 6,
  7 and 9). `fde-coach case promote` keeps them in the library. The growth report and the Sunday review show the coverage
  table. For each of those classics it has the strongest promoted story (date, the coach's `best_for` label and its
  average) or "no story yet". Briefs never appear.
* **Self-evidence.** The growth report has three facts from scored sessions. A strength with proof is the top known or
  hidden strength and a transcript quote. An honest weakness is the top growth area, its drill, its watch metric and its
  trend. Pressure evidence is thinking time, freezes and the pressure filler delta, with trends. On classics 2 and 9 the
  coach gets these as labels and numbers and checks `calibrated_self`. It is a hit when what the learner named matches the
  data, or comes with a practice and a measured trend. It is null with fewer than four paired sessions. A mismatch reads
  "You named X. Your data shows Y."
* **Positioning.** `case.positioning` (local config) is the learner's one-sentence line. On classics 1, 4, 5 and 8 the
  coach says whether the answer agrees with it.
* **Measures.** `fde-coach case growth` shows the rotation (times asked, last rating, when each comes back) and seven
  measures:

  | Measure | Target |
  |---|---|
  | Time to first claim | 10 seconds or less in 4 of 5 |
  | Trap avoided | 80% of the last 10 |
  | Opener calibration | a gap of 0.75 or less over the last 6 |
  | Calibrated self | 4 of the last 5 |
  | Positioning agreement | 4 of the last 5 |
  | Self read-back | under 40% |
  | Story coverage | classics 1, 2, 5, 6, 7 and 9 each have a story that averages 4 or more |

  Real interview readiness adds the 14-day opener average before each loop. The thresholds are starting points. Review
  them after 20 openers.
* **Export.** Each opener is one Questions row in `Motivation & fit`, merged by classic across wordings, with the coach's
  model answer headline first. The Stories tab's `Best for` adds the classics that a story answers.
* **Privacy.** Openers are about the learner's real career. The coach flags the names in `case.private_names` and removes
  them before Claude sees a transcript. The scorecard prompt also sends `case.positioning`, without those names. The
  coverage table has labels and scores only.

## Files

- `assets/case_bank.json` is the offline bank, and `assets/opener_bank.json` has the ten interview classics.
- `case.py` has the bank, spine, phases, domains and generation. `case_classics.py` has the probe cards, rotation,
  coverage and self read-back.
- `case_deck.py` has the deck, timeline, chapters and windows. `case_card.py` builds the case card and the problem map.
- `case_session.py` has the spec, the YouTube description and the public API.
- `transcribe.py`, `case_score.py`, `case_review.py`, `case_growth.py` and `case_export.py` handle everything after the
  recording.
- State is in `~/FDE-Impromptu/state/case.json`. Pages and `.drawio` maps are in `~/FDE-Impromptu/case/`, and videos are
  in `~/Movies/FDE-Impromptu/case/`. The launchd agent is `com.fdecoach.case`. Calendar event ids are `fdecaseYYYYMMDD`.
