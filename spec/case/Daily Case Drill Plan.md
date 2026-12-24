# Daily Case Drill plan

This is the plan that Case Drill was built from, dated 3 December 2026. The practice shipped the same day.
[`case_design.md`](../../fde-impromptu-coach/references/case_design.md) describes how it works now, and a few numbers in
this plan changed during the build.

Each weekday the learner tells one analytics or applied-AI case story on video in 5 minutes. They defend it against three
skeptical follow-up questions and score it on a fixed rubric. On Saturday they redo the weakest story of the week. The
coach picks the case, asks the follow-ups, scores the answer and shows the trend.

## The daily loop

```mermaid
flowchart TB
  card["Case card, off camera<br/>brief, listener, one hard constraint"]
  subgraph camera["On camera, about 10 minutes"]
    direction LR
    story["Tell the story<br/>seven beats, 5 minutes"] --> follow["Hidden follow-ups<br/>money, risk, people"] --> back["Question back<br/>30 seconds"]
  end
  subgraph after["Scorecard, about 10 minutes"]
    direction LR
    transcript["Transcript<br/>made on the Mac"] --> score["Score blind<br/>you first, then the coach"] --> model["Model answer<br/>with better follow-ups"] --> fix["One fix<br/>for the next intro slide"]
  end
  next["Next case card"]
  weekend["Saturday redo, Sunday review"]
  card --> camera --> after
  after -->|one fix| next
  after -->|lowest score of the week| weekend
  weekend -->|focus for next week| next
```

The session ends with one fix. Tomorrow's intro slide shows it, and on Saturday the learner tells the week's weakest case
again with new follow-ups.

## Story spine

Every story has seven beats and lasts about five minutes. The middle four are the CARE framework from rajc.work.

| Beat | Time | What you say | What it shows |
| --- | --- | --- | --- |
| 1 · Hook | 15 s | A point of view or a surprising tension that makes the listener want to hear more, for example "Their churn model was accurate and still lost them customers." | Storytelling |
| 2 · Headline | 20 s | Your recommendation and the outcome it buys, before any background | Strategy, executive presence |
| 3 · Clarity | 45 s | The business decision behind the problem, 2 or 3 discovery questions you would ask, your assumptions, the one success metric | Strategy, domain |
| 4 · Alignment | 40 s | Who wins and who loses: the sponsor, the skeptic, and the trade-off you would put to them | Leadership |
| 5 · Reality | 60 s | The system: data and its quality, the architecture from end to end, evals and failure modes, build or buy, cost and latency | Technical, domain |
| 6 · Execution | 60 s | The 6-week slice that users touch, how they adopt it, value math out loud (baseline, target, value against cost to serve), the go/no-go gate | Product, business |
| 7 · Open loop | 20 s | A real choice that invites the listener in, for example "Do we let the agent issue refunds, or only draft them? That's your risk call." | Conversation |

The follow-up questions aim at the beats you rushed. Expect one on money (Execution), one on risk (Reality) and one on
people (Alignment).

## Rubric

Each video gets six scores from 1 to 5. A 3 is a solid senior answer, and a 5 is a top-1% answer. You score
blind first. Then the coach scores with a quote from your transcript as evidence, and you track the gap.

| Score | What it checks | A 3 sounds like | A 5 sounds like |
| --- | --- | --- | --- |
| Storytelling | Hook, headline in the first 30 seconds, the spine, time, the open loop | Clear sections, the headline after a minute of context, an ending of "any questions?" | The headline within 20 seconds, a job for every beat, and an ending on a choice the listener wants to argue about |
| Strategy | Framing, discovery, the success metric | Solves the problem as stated | Reframes it as the decision behind it and says what would change the recommendation |
| Domain | The industry's metrics, rules and data realities | Generic words: "improve efficiency", "better insights" | Uses the domain's own metrics and constraints, and knows where its data is messy |
| System design | Architecture, data, evals, failure modes, cost | A sensible pipeline with a model in the middle | A design shaped by the constraint, with an eval plan, the top two failure modes and their guardrails, and a cost per transaction |
| Product and business | The first slice, adoption, value math | Lists features and promises ROI | One user, one workflow, one metric, value math out loud, and what not to build |
| Leadership under pushback | Follow-ups, stakeholders, ownership | Defends the plan and answers at length | The first sentence answers the question. The learner concedes what is true, holds what matters and ends on a next step in under 60 seconds |

The coach also measures words per minute, fillers per minute, time to headline, longest pause and seconds per follow-up
answer. These are not scored. Watch their trend and do not optimize a single number.

## Weekly rhythm

A week has four new cases, one real story, one redo and one review. It takes about 30 minutes on weekdays (10 to prepare,
10 on camera, 10 on the scorecard) and 15 on each weekend day.

| Day | Session | Time |
| --- | --- | --- |
| Mon | New case: financial services | 30 min |
| Tue | New case: telecom and customer operations | 30 min |
| Wed | New case: healthcare | 30 min |
| Thu | New case: retail and supply chain | 30 min |
| Fri | Your story: one real project, anonymized, retold with the spine for an interviewer | 30 min |
| Sat | Redo: the week's lowest-scoring case with three new follow-ups, after Weekend Stage | 15 min |
| Sun | Review, no camera: the trend, the recurring weak spot, next week's one focus | 15 min |

Month 2 changes to insurance, manufacturing, energy and the public sector. Month 3 takes its cases from target roles, so
the week before an interview is practice for that company.

## 12-week progression

You move up a phase only when its gate is met. The weeks are a guide.

| Phase | Weeks | Story | On screen | Follow-ups | Gate |
| --- | --- | --- | --- | --- | --- |
| Structure | 1 to 4 | 6 minutes | the beat names | friendly | The headline comes within 30 seconds on 4 of the last 5 days, and Storytelling and Strategy average at least 3 |
| Pressure | 5 to 8 | 5 minutes, interrupted | four cue words | skeptical | Every score averages at least 3.5 for two weeks, and follow-up answers stay under 75 seconds |
| Boardroom | 9 to 12 | 3 minutes for executives or a 10-minute deep dive, on cases first seen on camera | nothing | a panel, with a human mock every 2 weeks | Every score is at least 4 for two weeks, and a human says "would hire" |

`fde-coach case phase` shows what is still missing.

## First two weeks

These ten starter cases let the practice begin before the coach is upgraded. The companies are fictional. After recording
the story, ask Claude for three follow-ups that this listener would ask, then answer them on camera without preparing.

| Day | Domain | Case | Listener | Hard constraint |
| --- | --- | --- | --- | --- |
| W1 Mon | Financial services | A mid-size bank's collections team calls every overdue borrower in the same order while bad loans rise. Design AI-driven prioritization and next-best action. | Chief Risk Officer | Fair-practice rules limit how and when borrowers can be contacted, and there is no new headcount |
| W1 Tue | Telecom | A fibre broadband provider's agents spend half their day on outage tickets and copy-paste updates. Design a grounded reply-drafting agent and a repeat-caller predictor. | VP Customer Operations | The outage feed runs late, and a wrong answer has gone viral before |
| W1 Wed | Healthcare | A hospital chain loses revenue to insurer claim denials. Design a system that predicts a denial before submission and fixes the paperwork. | CFO | Clinical notes are free text in two languages, and patient data cannot leave the country |
| W1 Thu | Retail | A grocery chain throws away fresh produce in some stores while others run out. Design forecasting and replenishment that store managers will trust. | COO | Today's forecasts are spreadsheets, and store managers override everything |
| W1 Fri | Your story | Retell one real project with the spine, with the client anonymized. | Interviewer | Ends with "what would you do differently?" |
| W2 Mon | Insurance | A motor insurer settles claims slowly and suspects some are fraudulent. Design photo-based damage assessment and fraud triage. | Head of Claims | The regulator wants every decision explainable, and surveyors fear for their jobs |
| W2 Tue | Modernization | A logistics firm's pricing rules live in hundreds of Excel/VBA workbooks and a COBOL batch job. Design an AI-assisted rule-extraction and modernization program. | CIO | The people who wrote the rules have left, and a pricing error costs real money |
| W2 Wed | Manufacturing | A plant's predictive-maintenance pilot raises so many false alarms that technicians ignore it. Design the version they will trust. | VP Operations | Sensor data is patchy, and one hour of downtime costs more than the pilot did |
| W2 Thu | Enterprise knowledge | A pharma company's sales reps cannot find approved answers across SharePoint, PDFs and the CRM. Design a governed answer agent. | Chief Commercial Officer | Every answer must trace to approved content, and compliance has a veto |
| W2 Fri | Your story | A project where your first plan failed: what you saw, what you changed, what shipped. Anonymized. | Interviewer | Must include the number that proved the fix |

## Gaps between a daily video and top-1% practice

The plan closes the first four gaps. The last five need a decision from the learner.

- **Conversation.** Explaining a case alone trains the monologue, and clients and interviewers judge the answers to their
  questions. The hidden follow-ups, an interruption from week 5 and one question back train that part.
- **Discovery before design.** Good consultants ask sharp questions before they recommend anything, and a rehearsed
  monologue jumps to the solution. The Clarity beat makes the learner name their questions and assumptions. In weeks 9 to
  12 they see the brief for the first time on camera.
- **Repetition.** People improve when they redo a weak case with one fix. That is why every scorecard ends in one fix and
  Saturday is a redo.
- **Numbers said out loud.** A CFO trusts value math done live: baseline, target, value at stake, cost to serve. The
  Execution beat asks for one line of it. Also keep a one-page sheet per domain of the metrics and rough costs you meet.
- **Calibration.** An AI judge can score too high, and self-scores change with mood. Ask a mentor or a peer to score one
  video every two weeks, and check how often the three scores agree.
- **Capacity.** Impromptu, pronunciation, legato, Weekend Stage and FDE Learn already run. 30 more minutes on weekdays can
  break all five streaks at once. Decide first what moves. One option is to run the voice drills on alternate days while
  the case drill is the weekday priority.
- **Confidentiality.** Friday stories come from real work. Name no client, change any number that would identify one, and
  keep the videos private. The coach checks for names.
- **Public proof.** Once a month, turn the best case into a write-up on rajc.work, with a fictional company and no client
  data. Log each drill in the Questions and Stories tabs of the job tracker.
- **Hands-on building.** FDE interviews usually include a hands-on technical round, and this drill only talks. Keep the FDE
  Learn build days. Before a specific interview, prototype that week's case for an hour.

## The Claude Code prompt

This prompt asked Claude Code to build the practice. It names the existing patterns to reuse, asks for a plan before any
code, and splits the work into four slices, so recording could start after slice 1 while the scoring was being built.

```text
You are working in my repo fde-impromptu-coach. Add a new practice, Case Drill: every weekday I explain one analytics or applied-AI use case on camera like a top-1% consultant, defend it under follow-up questions, and improve measurably every week.

Before writing any code:
1. Read AGENTS.md, fde-impromptu-coach/SKILL.md, references/stage_design.md, references/answer_design.md, references/question_design.md, and scripts/fdecoach/practice.py, stage_session.py, answers.py and questions.py. Case Drill must reuse these patterns, not fork them.
2. Reply with a plan: files to add or change, the BDD scenarios, open questions, and how the work splits into the slices below. Wait for my OK.

Follow AGENTS.md throughout: BDD first (scenarios in scripts/tests/features/case.feature, exactly one Given/When/Then test each), Python 3.9 and bash 3.2, the four places a new skill is registered, a CHANGELOG entry, and every ground rule (the surprise stays hidden, model answers only after the attempt, sessions run detached, the streak comes first, videos stay private, no employer or client data in any repo).

WHY
The practice prepares people for Forward Deployed Engineer, Solution/Enterprise Architect and AI Engineer interviews. Each case must make me use system design, product design and business judgement, and show strategy, leadership, domain and technical aptitude, told as a story that starts a conversation instead of ending one.

NAMES AND PLACES
Skill `case`, slash command /case, CLI group `fde-coach case`, config section `case`, launchd agent com.fdecoach.case, state ~/FDE-Impromptu/state/case.json, pages ~/FDE-Impromptu/case/, videos ~/Movies/FDE-Impromptu/case/, calendar event ids fdecaseYYYYMMDD, YouTube setting youtube.case_playlist_id. Build it on the shared engine in practice.py as a Practice spec with media "video".

SCHEDULE AND STREAK
Weekdays by default: case.days = Mon-Fri, case.time = 06:30 (changing either reinstalls the schedule). A weekend never breaks the streak: add a weekday cadence or a days filter to the engine, whichever fits it better, with scenarios. Missed-day calendar alerts follow case.days.

THE DAILY FLOW
1. Case card (on_ready, off camera, about 10 minutes). A local HTML page opens with a fictional company (never a real client), the domain, the situation, the data reality, one hard constraint (budget, timeline, regulation or politics), the listener (role and what they care about), the time box, and the story spine below. The follow-ups stay hidden.
2. On camera (QuickTime records while the deck runs, about 10 minutes):
   - Intro, 15 s: day, phase, domain, listener, and the one fix carried from my last scorecard.
   - The story: 360 s in phase 1, 300 s in phase 2; phase 3 alternates 180 s (C-suite) and 600 s (deep dive with a technical panel). "Wrap up" cue 30 s before the end. On screen: the seven beat names in phase 1, "Hook / Headline / CARE / Open loop" in phase 2, nothing in phase 3.
   - From phase 2, one interruption slide at a random point 90-150 s into the story ("Stop. Why should I believe that number?"), 30 s to answer, then the story resumes.
   - Reset, 15 s.
   - Three follow-ups, 75 s each, each visible only on its own slide: one from the listener's seat (money, risk, the decision), one technical skeptic (evals, failure modes, data, scale, security, cost), one on people or the domain (adoption, regulation, ethics, change). Friendly in phase 1, skeptical in phase 2, a two-person panel in phase 3.
   - Question back, 30 s: I ask the listener one question that moves the decision forward.
   - Closing slide with the review cue. YouTube chapters: Intro, Story, Follow-up 1-3, Question back.
3. After recording (like the exec answer key, refuse before the day is recorded):
   - Transcribe locally with word timestamps, behind one function in a new transcribe.py so Weekend Stage can reuse it (stage_design.md lists local transcription as a next slice). Pick what runs best on this Mac (whisper.cpp's whisper-cli from Homebrew, or mlx-whisper), make it a config choice, and never send audio off the Mac. With no transcriber installed, everything still works with self-scoring only, and `fde-coach doctor` says how to install one.
   - Compute delivery metrics in code, not with the model: words per minute, fillers per minute, time to headline, longest pause, seconds per follow-up answer.
   - Blind self-score first: `fde-coach case score --self 3,4,2,3,3,4 --fix "one line"` (six scores in rubric order); the /case skill asks me for them in chat. The coach's scores stay hidden until mine are saved (or --skip-self).
   - Coach scores through the same headless Claude path questions.py uses, against references/case_rubric.md, as strict JSON validated like answers.py: per dimension a score, one evidence quote with its timestamp, and one sentence of feedback; the single fix for tomorrow; a top-1% model answer (the seven beats, one or two sentences each, with the numbers it would use and its open loop); and model answers to the three follow-ups and the interruption, headline first, at most 45 words, following answer_design.md.
   - `fde-coach case scorecard --open` shows it all on one page: my scores beside the coach's, the evidence, the metrics against my last four sessions, the model answer, and Say it back for its headline (reuse the answer key's).

THE STORY SPINE (references/case_design.md, and on every case card)
1 Hook, 15 s: a point of view or tension that makes the listener lean in.
2 Headline, 20 s: the recommendation and the outcome, before any background.
3 Clarity, 45 s: the decision behind the problem, 2-3 discovery questions, assumptions, one success metric.
4 Alignment, 40 s: who wins and who loses, the sponsor and the skeptic, the trade-off to put to them.
5 Reality, 60 s: data and its quality, the architecture end to end, evals and failure modes, build vs buy, cost and latency.
6 Execution, 60 s: the 6-week slice users touch, adoption, value math (baseline, target, value, cost to serve), the go/no-go gate.
7 Open loop, 20 s: end on a real choice or question that invites the listener in.
Beats 3-6 are my CARE framework (Clarity, Alignment, Reality, Execution).

THE RUBRIC (references/case_rubric.md; 1 = missing, 3 = solid senior, 5 = top-1%)
- Storytelling (hook, headline in the first 30 s, spine, time, open loop). 3: clear sections, headline after a minute of context. 5: headline in 20 s, every beat is needed, ends on a choice the listener wants to argue about.
- Strategy (framing, discovery, success metric). 3: solves the problem as stated. 5: reframes it to the decision behind it and says what would change the recommendation.
- Domain (the industry's metrics, rules and data realities). 3: generic words. 5: speaks in the domain's own metrics and constraints and knows where its data is messy.
- System design (architecture, data, evals, failure modes, cost). 3: a sensible pipeline with a model in the middle. 5: shaped by the constraint, with an eval plan, the top two failure modes and their guardrails, and a cost per transaction.
- Product and business (first slice, adoption, value math). 3: features and promised ROI. 5: one user, one workflow, one metric, value math out loud, and what not to build.
- Leadership under pushback (follow-ups, stakeholders, ownership). 3: defends the plan at length. 5: the first sentence answers, concedes what is true, holds what matters, ends on a next step in under 60 s.

CASES
- Mon-Thu: a new case. Domains rotate weekly: month 1 financial services, telecom, healthcare, retail and supply chain; month 2 insurance, manufacturing, energy and utilities, public sector; month 3 my target roles. Each mixes analytics with applied AI: forecasting, risk, personalization, document AI, RAG and agents, anomaly detection, optimization, modernization with AI.
- Fri: Your story. Briefs come from case.stories in my local config, never from the repo; when it is empty, use "a project where your first plan failed: what you saw, what you changed, what shipped, and the number that proved it". Follow-ups probe my decisions and what I would do differently.
- Claude writes each case from case_design.md, checked for novelty against history with questions.py's similarity check. assets/case_bank.json (at least 40 fictional cases, house style) is the offline fallback, so a deck is always built. Seed it with these eight, then add more in the same style:
  1. Financial services, Chief Risk Officer: a mid-size bank's collections team calls every overdue borrower in the same order while bad loans rise; design AI prioritization and next-best action. Constraint: fair-practice rules on contacting borrowers, no new headcount.
  2. Telecom, VP Customer Operations: a fibre provider's agents spend half their day on outage tickets; design a grounded reply-drafting agent and a repeat-caller predictor. Constraint: the outage feed runs late, and a wrong answer has gone viral before.
  3. Healthcare, CFO: a hospital chain loses revenue to insurer claim denials; predict denials before submission and fix the paperwork. Constraint: free-text notes in two languages, and patient data cannot leave the country.
  4. Retail, COO: a grocery chain wastes produce in some stores while others run out; design forecasting and replenishment managers will trust. Constraint: spreadsheets today, and managers override everything.
  5. Insurance, Head of Claims: a motor insurer settles slowly and suspects fraud; design photo-based damage assessment and fraud triage. Constraint: every decision must be explainable, and surveyors fear for their jobs.
  6. Modernization, CIO: a logistics firm's pricing rules live in Excel/VBA workbooks and a COBOL batch job; design AI-assisted rule extraction and modernization. Constraint: the authors have left, and a pricing error costs real money.
  7. Manufacturing, VP Operations: a predictive-maintenance pilot raises so many false alarms that technicians ignore it; design the version they trust. Constraint: patchy sensor data, and an hour of downtime costs more than the pilot.
  8. Enterprise knowledge, Chief Commercial Officer: pharma sales reps cannot find approved answers across SharePoint, PDFs and the CRM; design a governed answer agent. Constraint: every answer traces to approved content, and compliance has a veto.
- `fde-coach case generate --replace --brief "Databricks FDE, lakehouse and agents"` targets an interview before recording.
- Fictional companies only. Never real clients or employer data.

WEEKEND
- Saturday (case.redo_day): `fde-coach case redo` rebuilds the week's lowest-scoring case with three new follow-ups, and its scorecard shows the change per dimension. A bonus, never required.
- Sunday (case.review_day), no camera: `fde-coach case review --open` writes a page with an 8-week trend per dimension (inline SVG, no new dependency), metric trends, the recurring weak spot, the gap between my scores and the coach's, the week's best story (`fde-coach case promote <date>` keeps it in a local story library), and next week's single focus, which then shows on every intro slide.

PHASES (`fde-coach case phase` shows the gate and what is missing; --set N overrides)
- Phase 1, Structure, weeks 1-4. Gate: headline within 30 s in 4 of the last 5 sessions, and Storytelling and Strategy average at least 3.
- Phase 2, Pressure, weeks 5-8. Gate: every dimension averages at least 3.5 over two weeks, and no follow-up answer runs past 75 s.
- Phase 3, Boardroom, weeks 9-12, cold cases with 2 minutes of prep. Exit: every dimension at least 4 over two weeks, and a human mock scored "would hire".
Move up only when the gate is met.

CALIBRATION AND SAFETY
- `fde-coach case human-score <date> --scores 3,3,4,2,3,3 --by "<name>" [--hire yes|no]` logs a human's scores. The review page shows agreement between me, the coach and humans (exact and within 1). If the coach averages more than 0.75 above humans over 4 human-scored videos, say so, and feed those videos to the scoring prompt as calibration anchors.
- case.private_names (local config only, never committed, empty by default): the scorecard flags any of these names, or any company name the brief did not contain, in the transcript, and reminds me to anonymize.

EXPORT TO A JOB TRACKER
`fde-coach case export --since <date>` prints CSV with exactly these columns for the tracker's Questions tab: Question, Category, My rating (1-5), Next drill, Better answer (headline first), Company, Asked on, Times asked, Last drilled. Category is one of: Technical depth, System design, Customer & ambiguity, Leadership & influence, AI & agents, Motivation & fit. With --stories it prints Friday stories for the Stories tab: Story, Clarity: ambiguity you framed, Alignment: who backed which path, Reality: what you tested, Execution: what shipped, with the number, Best for.

SKILL
skills/case/SKILL.md, a thin router like skills/stage/SKILL.md: start, prep, score, scorecard, redo, review, phase, brief <topic>, status, history, export. Register it in all four places and update the README and AGENTS.md tables.

SLICES (each ships with its scenarios and a green suite)
1. Case card, deck, recording, private upload, weekday streak and alerts, generation with the bank fallback, the skill.
2. Transcription, metrics, blind self-score, coach scorecard, model answer.
3. Saturday redo, Sunday review, phase gates, next week's focus on the intro.
4. Export, the name check, human scores and calibration.

DONE WHEN
`python3 -m unittest discover -s scripts/tests` passes; `FDE_COACH_DRYRUN=1 fde-coach case generate` builds a deck offline from the bank; `fde-coach doctor` reports the case skill, its schedule and the transcriber; references/case_design.md documents the design the way stage_design.md does; the CHANGELOG is updated. Then remind me to re-run install.sh on the Mac.
```
