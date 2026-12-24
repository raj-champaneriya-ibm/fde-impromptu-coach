---
title: Case Drill growth layer implementation plan
description: Implementation plan for blind-spot detection, ranked growth areas, observable top-1% moves, delivery metrics, and real interview loop tracking in Case Drill
author: Raj Champaneriya
ms.date: 2026-12-05
ms.topic: overview
keywords:
  - case drill
  - blind spots
  - growth areas
  - progress metrics
  - implementation plan
estimated_reading_time: 8
---

## Summary

This plan adds the growth layer to Case Drill. The layer shipped on 5 December 2026, and
[case_design.md](../../fde-impromptu-coach/references/case_design.md) describes how it works now. The spec is
[Case_Drill_blind_spots_growth_areas_and_progress_metrics_edited.pdf](./Case_Drill_blind_spots_growth_areas_and_progress_metrics_edited.pdf).

The layer does five things:

* It names blind spots and hidden strengths for each rubric dimension.
* It checks the next transcript for the carried fix.
* It marks 15 observable top-1% moves with verbatim quotes, and computes four new delivery metrics in code.
* It logs real interview outcomes on the Mac.
* It ranks at most three growth areas, with one drill and one watch metric each.

The results show in `fde-coach case growth`, `fde-coach case real`, the daily scorecard and the Sunday review page. The time on camera, the six rubric dimensions and the 1 to 5 scale do not change.

## Confirmed design decisions

| # | Decision               | Confirmed choice                                                                                                                                      |
|---|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 | Weekly focus           | The Sunday review takes its drill from the top-ranked growth area, so a confirmed blind spot comes before the lowest-scoring dimension. `--focus` overrides it. |
| 2 | Moves checklist size   | Keep all 15 observable top-1% moves in the coach rubric. Show at most the 3 lowest-rate moves, once 5 applicable sessions exist.                      |
| 3 | Starting thresholds    | Use `0.75` for blind-spot and hidden-strength mean gap, under `20%` for card read-back, over `5.0` seconds for a freeze, and `70%` for fix follow-through until session 20. |
| 4 | Real interview loops   | Include `fde-coach case real <YYYY-MM-DD> --outcome advanced` and `--outcome declined` in this build, stored only in local state.                     |
| 5 | `concede_hold` scoring | Mark `concede_hold` as `null` when no follow-up challenged a claim.                                                                                   |
| 6 | Saturday redos         | Count `kind == "redo"` sessions toward calibration metrics and move rates, and exclude them from score trends, delivery trend windows, and context dips. |

## Architecture and data contract

Every metric reads `~/FDE-Impromptu/state/case.json` on the Mac. Older sessions do not have the new fields. They count as missing, not as misses, so [migrate.py](../../fde-impromptu-coach/scripts/fdecoach/migrate.py) needs no changes.

### Code-computed delivery metrics

Extend `metrics` in [case_score.py](../../fde-impromptu-coach/scripts/fdecoach/case_score.py) to compute four additional fields inside `session["analysis"]["metrics"]` from word timestamps and the speaking windows in [case_deck.py](../../fde-impromptu-coach/scripts/fdecoach/case_deck.py):

| Key                     | Computation                                                                                                                                     | Target            | Notes                                                                 |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-----------------------------------------------------------------------|
| `thinking_seconds`      | Per-follow-up list of `max(0.0, first_word_start - slide_start - question_words / 4.0)`                                                         | Under 5.0 seconds | Uses 4 words per second silent reading rate.                          |
| `thinking_time`         | Median of `thinking_seconds`, rounded to `0.1`, or `None` if no follow-up has spoken words                                                      | Under 5.0 seconds | Paired with `freezes`, the count of follow-ups above `5.0` seconds.   |
| `pressure_filler_delta` | Fillers per minute across interruption, follow-ups, and question back minus fillers per minute in the story, rounded to `0.1`                   | `0.0` or less     | `None` when speaking duration is zero in either group.                |
| `card_readback`         | Percentage of distinct normalized 4-word phrases from `company_profile`, `situation`, `data_reality`, `constraint`, and `ask` said in the story | Under `20%`       | `None` for Friday stories and story redos where `is_story` is true.   |
| `hedged_openings`       | Count from `0` to `4` of openings containing a match from the 10 literal hedge phrases                                                          | `0`               | Checks first 30 seconds of story and first 10 words of each follow-up.|

The 10 literal hedges are `"i think"`, `"i guess"`, `"i feel like"`, `"i suppose"`, `"maybe"`, `"probably"`, `"perhaps"`, `"hopefully"`, `"a little bit"`, and `"i'm not sure"`.

### Coach prompt and JSON schema additions

Pass `session.get("carry_fix")` into `build_coach_prompt` in [case_score.py](../../fde-impromptu-coach/scripts/fdecoach/case_score.py) whenever `carry_fix` is present and differs from `DEFAULT_CARRY_FIX`. Redact `carry_fix` with `case.redact` against `case.private_names` before building the prompt.

When a transcript exists, the coach JSON in `YYYY-MM-DD_coach.json` adds three fields validated in `validate_coach`:

* `moves` maps all 15 move keys to `{"hit": true | false | null, "quote": "...", "at": "m:ss"}`, requiring a 3 to 40 word verbatim transcript quote and valid `m:ss` timestamp whenever `hit` is `true`.
* `fix_check` holds `{"applied": "yes" | "partly" | "no", "quote": "...", "at": "m:ss"}` whenever the session carried a prior fix, requiring a verbatim quote and timestamp when `applied` is `"yes"` or `"partly"`.
* `fix_dimension` names one of the six `DIM_KEYS` targeted by the coach's new `fix`.

Store compact summaries inside `session["coach"]` in `~/FDE-Impromptu/state/case.json`, so `case_growth.py` never opens individual coach files:

```json
{
  "scores": {"storytelling": 3, "strategy": 2, "domain": 3, "system_design": 3, "product": 3, "leadership": 4},
  "fix": "Name your one primary metric and its guardrail before any architecture.",
  "fix_dimension": "strategy",
  "fix_check": {"applied": "yes", "at": "0:18"},
  "moves": {
    "listener_outcome": true,
    "decision_first": true,
    "one_metric": false,
    "unknowns": false,
    "sponsor_skeptic": true,
    "messy_data": true,
    "failure_modes": true,
    "eval_plan": false,
    "cost": null,
    "milestone": true,
    "value_math": false,
    "open_loop": true,
    "answer_first": true,
    "concede_hold": null,
    "question_back": true
  }
}
```

When the learner supplies `--fix` via `save_self`, resolve the effective fix dimension for stuck-habit detection to the dimension with the lowest coach score in that session, breaking ties in rubric order.

### Observable top-1% moves

| Beat          | Move key           | Dimension       | Criterion                                                                  | Drill line when missed                                                                |
|---------------|--------------------|-----------------|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| Headline      | `listener_outcome` | `storytelling`  | Name the outcome this listener cares about in the headline                 | Name the listener's own outcome in your opening headline before any background.       |
| Clarity       | `decision_first`   | `strategy`      | Name the business decision before any architecture                         | State the business decision the listener owns before naming any model or pipeline.    |
| Clarity       | `one_metric`       | `strategy`      | Pick one primary success metric with one or two guardrails                 | Say your one primary metric and its guardrail before any architecture.                |
| Clarity       | `unknowns`         | `strategy`      | Name two or three unknowns that could change your call                     | Name the two or three unknowns that could change your recommendation in Clarity.      |
| Alignment     | `sponsor_skeptic`  | `leadership`    | Name who wins, who resists, and the trade-off to put to them               | Name the sponsor, the resistor, and the concrete trade-off you put to them.           |
| Reality       | `messy_data`       | `domain`        | Shape the design around the messy feed, with a guardrail for it            | Tie the messiest data feed directly to the operational guardrail around it.           |
| Reality       | `failure_modes`    | `system_design` | Name the top two failure modes and their guardrails                        | Name the top two failure modes and the guardrail for each in Reality.                 |
| Reality       | `eval_plan`        | `system_design` | Say how you will know it works before it touches a real user               | State the offline evaluation and shadow check before any live rollout.                |
| Reality       | `cost`             | `system_design` | State a cost per transaction or a running cost                             | State a concrete cost per transaction or monthly run cost in Reality.                 |
| Execution     | `milestone`        | `product`       | Scope the first decision-ready milestone inside the deadline               | Scope one user, one workflow, and one metric inside the stated deadline.              |
| Execution     | `value_math`       | `product`       | Say baseline, target, and value against cost out loud, flagging gaps       | Say baseline, target, and value against cost out loud, and flag missing denominators. |
| Open loop     | `open_loop`        | `storytelling`  | End on a real choice for the listener                                      | End the story on a real trade-off choice for the listener instead of asking for questions. |
| Follow-ups    | `answer_first`     | `leadership`    | Start every follow-up answer with the answer                               | Answer every follow-up in your first sentence, then stop at next step by 60 seconds.  |
| Follow-ups    | `concede_hold`     | `leadership`    | Concede something true and hold what matters when challenged, else `null`  | Concede the fair part of a pushback in one clause, then hold the decision line.       |
| Question back | `question_back`    | `leadership`    | Ask a question that moves the decision forward                             | Use the question back to test a decision boundary or unblock the first milestone.     |

### Real interview loop state

Store real interview results under `hist.data["real_interviews"]` in `~/FDE-Impromptu/state/case.json`:

```json
[
  {
    "date": "2026-12-18",
    "outcome": "advanced",
    "stage": "hiring manager case",
    "note": "Focused on rollout guardrails",
    "at": "2026-12-18T19:10:00+05:30"
  }
]
```

Readiness counts the `advanced` and `declined` loops. It also computes the learner's average coach score over the 14 days before each `advanced` date and before each `declined` date, from sessions with a blind self-score. The free-text `stage` and `note` values stay in local JSON. They are never sent to Claude and never printed in the HTML report.

### Blind-first, quote, and privacy invariants

* Gate all coach scores, `moves`, `fix_check`, and `fix_dimension` reads on `self_done(session)` so `case growth`, `case review` and `case scorecard` never show coach judgments for a recording without a self-score.
* When a move marked `hit: true` or a `fix_check` marked `"yes"` or `"partly"` quotes text that fails `_quote_ok` against the transcript, store `None` for that move or `fix_check`. Do not fail validation and do not use a retry.
* Never include follow-up prompt text in the growth report or growth HTML page; report seats and counts only.
* Keep human scorer names and real interview notes in local state only; show aggregate counts and score averages on rendered pages.

## Growth rules and ranking

### Self-awareness quadrants

Evaluate each dimension over the last 6 paired sessions where both `self.scores` and blind-cleared `coach.scores` exist, requiring at least 4 paired sessions:

* `blind_spot`: mean of `self - coach` is `+0.75` or higher, and `self >= coach + 1` in at least half of those sessions.
* `hidden_strength`: mean of `self - coach` is `-0.75` or lower, and `self <= coach - 1` in at least half of those sessions.
* `known_weakness`: mean gap is within `0.75` and coach average is below the current phase bar of `3.0`, `3.5`, or `4.0`.
* `known_strength`: mean gap is within `0.75` and coach average meets or exceeds the phase bar.
* `insufficient_data`: fewer than 4 paired sessions exist; report `4 - n` sessions needed.

When 2 or more human-scored videos exist in the last 8 weeks, compare `self` with human scores on any `blind_spot` dimension: mark it `confirmed` when humans also rate it below `self` by the blind-spot rule or at least `0.75` on average, and mark it `coach_only` otherwise.

### Candidate priority and merging

Rank growth candidates by numeric priority, merge candidates targeting the same dimension into one entry carrying all supporting evidence lines, and keep the top 3:

| Candidate                                                           | Priority formula            | Drill selection                                                                   | Watch metric                      |
|---------------------------------------------------------------------|-----------------------------|-----------------------------------------------------------------------------------|-----------------------------------|
| Blind spot, confirmed by humans                                     | `4.0 + mean_gap`            | Lowest-rate move `< 80%` in that dimension over 5+ sessions, else `FOCUS[dim]`    | That move's rate or dim score     |
| Blind spot, coach only                                              | `3.0 + mean_gap`            | Lowest-rate move `< 80%` in that dimension over 5+ sessions, else `FOCUS[dim]`    | That move's rate or dim score     |
| Stuck habit, 3+ of last 5 fixes with coach gain `< 0.5`             | `3.0 + fix_share`           | Lowest-rate move in that dimension                                                | That move's rate, target `80%`    |
| Dimension below phase bar over 2 weeks                              | `2.0 + (phase_bar - avg)`   | Lowest-rate move `< 80%` in that dimension over 5+ sessions, else `FOCUS[dim]`    | Dimension 2-week average          |
| Context dip, `>= 0.5` below 8-week non-redo mean across 6+ sessions | `1.0 + dip_size`            | `fde-coach case generate --replace --brief "<context>"`                           | That context group's average      |
| Composure flag, 2+ freezes or filler delta `> 1.0` in last 10       | `1.0 + freezes_per_session` | Answer in the first sentence and stop at next step at 60 seconds                  | `freezes` or `follow_up_ran_over` |
| Single move below `80%` across 5+ applicable sessions in last 10    | `1.0 + (0.8 - move_rate)`   | That move's drill line                                                            | That move's rate, target `80%`    |

### Scoreboard noise rule

Compare the latest window of non-redo sessions against the immediately preceding window of the same size. Report `steady` unless both windows contain at least 5 sessions and the delta clears:

* `0.5` points or more for 1 to 5 scores and calibration error
* `20` percentage points or more for rates and percentages
* `20%` relative change or more for timing and count code metrics, with a minimum absolute change of `0.5` seconds or `1` count, so small changes near zero stay `steady`

## Step-by-step file changes

### Step 1. BDD scenarios and failing tests

Create `fde-impromptu-coach/scripts/tests/features/case_growth.feature` and `fde-impromptu-coach/scripts/tests/test_case_growth.py` with 17 one-to-one Given/When/Then scenarios plus `test_every_scenario_has_one_test_and_back`, and add 1 routing scenario to [skill_routing.feature](../../fde-impromptu-coach/scripts/tests/features/skill_routing.feature) and [test_skill_routing.py](../../fde-impromptu-coach/scripts/tests/test_skill_routing.py):

1. `A dimension you overrate in most sessions is named a blind spot`
2. `Fewer than four paired sessions say how many more are needed`
3. `Human scores confirm a blind spot or mark it coach only`
4. `A dimension you underrate is named a hidden strength`
5. `Coach data from a session not yet scored blind never reaches the report`
6. `The coach checks the carried fix against today's transcript`
7. `A move or fix check whose quote is not in the transcript does not count`
8. `Move rates leave out moves that don't apply`
9. `The same fix dimension in three of five fixes is a stuck habit`
10. `A listener family half a point below average is named a context dip`
11. `Thinking time subtracts the time to read the question`
12. `Card read-back counts the card's four-word phrases said word for word`
13. `Hedged openings count hedges in the first 30 seconds and the first ten words of each answer`
14. `The scoreboard calls a change steady until it passes the noise rule`
15. `Growth areas put a blind spot first and give one drill and one metric each`
16. `The Sunday review's focus follows the top growth area`
17. `Real interview outcomes compare drill scores against loop results`
18. Skill routing scenario in [skill_routing.feature](../../fde-impromptu-coach/scripts/tests/features/skill_routing.feature): `The case skill routes blind spots and real interview outcomes to case commands`

### Step 2. Coach rubric and test fake updates

* Update [case_rubric.md](../../fde-impromptu-coach/references/case_rubric.md) with the 15 moves table, `null` rules such as `cost` on a process story and `concede_hold` when no follow-up challenged a claim, `fix_check`, `fix_dimension`, the no-transcript omission rule, and the updated JSON output example.
* Update `case_coach` in [fake_claude.py](../../fde-impromptu-coach/scripts/tests/fake_claude.py) to return valid `moves`, `fix_dimension`, and conditional `fix_check` by default, with `FAKE_CLAUDE_MOVES`, `FAKE_CLAUDE_FIX_CHECK`, and `FAKE_CLAUDE_FIX_DIM` environment overrides for scenario tests while preserving existing behavior in [test_case.py](../../fde-impromptu-coach/scripts/tests/test_case.py).

### Step 3. Delivery metrics, coach validation, and scorecard HTML

Update [case_score.py](../../fde-impromptu-coach/scripts/fdecoach/case_score.py):

* Add `MOVES`, `MOVE_KEYS`, and `HEDGES` constants.
* Add `thinking_seconds`, `thinking_time`, `freezes`, `pressure_filler_delta`, `card_readback`, and `hedged_openings` to `metrics`, and append the four display rows to `METRIC_ROWS`.
* Pass redacted `carry_fix` in `build_coach_prompt` when a real prior fix exists.
* Validate `moves`, `fix_dimension`, and conditional `fix_check` in `validate_coach` and `required_sections`, downgrading invalid move or `fix_check` quotes to `None` without retry.
* Persist compact `moves`, `fix_check`, and `fix_dimension` inside `session["coach"]` in `_analyze_locked`, and preserve `moves`, `fix_check`, and `fix_dimension` in `have` across partial retries.
* Render the `Last fix:` line under `.fixbox`, the 15-move badge row with hover quote tooltips, and the four new metric rows in `render_scorecard`.

### Step 4. Growth module

Create `fde-impromptu-coach/scripts/fdecoach/case_growth.py` compatible with Python 3.9:

* Implement quadrant classification, human confirmation, calibration error, weak-spot match, fix follow-through, move rates, stuck habits, `listener_family` mapping, context and seat dips, the 22-metric scoreboard plus Readiness real-interview loop correlation, noise-rule trend labels, and candidate ranking/merging.
* Implement `add_real_interview(ctx, date, outcome, stage="", note="")` under `file_lock(ctx.paths, "history", blocking=True)`.
* Implement side-effect-free `growth_report(ctx, date=None, weeks=8)`, plain-text CLI formatting, and `write_growth_page(ctx, date=None, weeks=8)` writing `~/FDE-Impromptu/case/growth_YYYY-MM-DD.html`.

### Step 5. Sunday review integration

Update [case_review.py](../../fde-impromptu-coach/scripts/fdecoach/case_review.py):

* Filter out `s.get("kind") == "redo"` in `week_scores` and `week_metrics`.
* Call `case_growth.growth_report(ctx, sunday)` inside `review`.
* Use the top growth area's `drill` as next week's focus when `--focus` is empty, falling back to `FOCUS[weak]` when no growth area is active yet. Dimension growth areas with fewer than 5 move-rated sessions use `FOCUS[dim]`, so the existing tests in [test_case.py](../../fde-impromptu-coach/scripts/tests/test_case.py) still pass.
* Render the three growth sections on `review_YYYY-MM-DD.html`: blind spots by quadrant, top three growth areas, and the scoreboard with targets, trend words, and real interview correlation.

### Step 6. CLI subcommands

Update `cmd_case` and `build_parser` in [fde_coach.py](../../fde-impromptu-coach/scripts/fde_coach.py):

* Add `fde-coach case growth [--json] [--open] [--weeks N]` with a default of `--weeks 8`. It changes no state. `--open` writes and opens the HTML page.
* Add `fde-coach case real <YYYY-MM-DD> --outcome {advanced,declined} [--stage STAGE] [--note TEXT] [--json]`.

### Step 7. Skill routing and agent tables

* Update [SKILL.md](../../skills/case/SKILL.md):
  * Extend `description` at or below 1,024 characters with `Case Drill` in the first sentence, and add `growth` and `real` to `argument-hint`.
  * Add step 5 on `fde-coach case growth`, routing rows for `growth` and `real` with `--outcome advanced` and `--outcome declined` written as separate parseable backtick commands so `fde_coach_commands` in [test_skill_routing.py](../../fde-impromptu-coach/scripts/tests/test_skill_routing.py) validates every span, and rules 10 and 11.
* Update [AGENTS.md](../../AGENTS.md) and [SKILL.md](../../fde-impromptu-coach/SKILL.md) with `growth` and `real` in the `/case` command signature and learner-intent rows.

### Step 8. Design note and changelog

* Add a *Growth layer* section to [case_design.md](../../fde-impromptu-coach/references/case_design.md) documenting quadrants, the 15 moves, `fix_check`, context dips, the four code metrics, the scoreboard noise rule, growth-area ranking, and `fde-coach case real`.
* Add an Unreleased section to [CHANGELOG.md](../../CHANGELOG.md).

### Step 9. Verification and deployment

Run targeted tests from [fde-impromptu-coach](../../fde-impromptu-coach) first, then the full suite, then sync the installed copy on macOS:

```bash
cd fde-impromptu-coach
~/FDE-Impromptu/venv/bin/python -m unittest discover -s scripts/tests -p "test_case*.py" -v
~/FDE-Impromptu/venv/bin/python -m unittest discover -s scripts/tests -p "test_skill_routing.py" -v
~/FDE-Impromptu/venv/bin/python -m unittest discover -s scripts/tests
bash install.sh
```
