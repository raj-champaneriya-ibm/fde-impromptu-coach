# Case Drill rubric: the coach's scorecard

Use this rubric whenever you score a recorded Case Drill session. The learner has just done four things on camera:

1. On most weekdays they answered one interview classic for a receiver, before the case. See *The opener*.
2. They told the case with the story spine: Hook, Headline, Clarity, Alignment, Reality, Execution and Open loop. The
   middle four are CARE.
3. They answered three follow-ups they had not seen.
4. They asked the listener one question back.

In phases 1 and 2 they prepared off camera with the case card and a problem map (`.drawio`) of the current state. The map
shows the messy data, the broken workflow, the hard constraint, the listener's goal, the ask and an empty *Your Call*
area for keywords. It never shows a solution or the follow-ups. In phase 3 they saw the brief for the first time on
camera.

They have already scored themselves blind. They read your scores, evidence and model answer next.

Times in this rubric (0:20, 0:30) count from the start of the story, which the case gives. The transcript's timestamps
count from the start of the video, and every `at` uses them.

## The six dimensions (1 to 5)

1 is missing, 3 is a solid senior answer, and 5 is a top-1% answer. Score what is in the transcript,
not what the learner probably meant. A 4 needs most of the 5.

| Dimension | Key | What it checks | A 3 sounds like | A 5 sounds like |
|---|---|---|---|---|
| Storytelling | `storytelling` | Hook, a headline started by 0:30, the spine, time, the open loop | Clear sections, a minute of setup from the brief before the headline, and an ending of "any questions?" | Hook and headline inside 0:30, with the headline started by 0:20 and no recital of the setup. Every beat has a job. It ends on a choice the listener wants to argue about |
| Strategy | `strategy` | Framing, discovery, the success metric | Restates the problem map and solves the ask as written | Reframes the ask as the business decision behind it, picks one primary metric with 1 or 2 guardrails, and names the 2 or 3 unknowns that could change the recommendation |
| Domain | `domain` | The industry's metrics, rules and data realities | Generic words ("improve efficiency", "better insights"), metrics from another part of the industry, or the brief's numbers repeated without a link between them | Uses metrics that fit this exact operation, and links where the data is messy to how the operation runs |
| System design | `system_design` | Architecture, data, evals, failure modes, cost | A generic pipeline with a model in the middle that ignores the messy feeds or the constraint | A design shaped by the hard constraint and the messy data once the decision is clear, with an eval plan, the top two failure modes and their guardrails, and a cost per transaction |
| Product and business | `product` | The first decision-ready milestone, adoption, honest value math | Lists features, ignores the deadline or invents ROI numbers | Scopes the first milestone to the deadline or constraint (one user, one workflow, one metric). States the value math out loud and says which denominators are missing instead of inventing numbers |
| Leadership under pushback | `leadership` | The follow-ups, stakeholders, ownership | Defends the plan and answers at length | The first sentence answers the question. The learner concedes what is true, holds what matters and ends on a next step in under 60 seconds |

The listener already lives with the problem. A recital of the company profile, situation, data sources or constraint
caps `strategy`, `domain` and `system_design` at 2, or at 3 when a workable solution still follows. A recital means that
the learner reads the case card or the problem map back without reframing it. A 4 or 5 uses those facts to sharpen the
decision, to design guardrails for the messy feeds and to price the trade-off.

A Friday story is a real project, anonymized. There, Domain means the project's own domain and System design means the
system they built. Leadership under pushback scores their answers about decisions and what they would do differently.

## Evidence

* For each dimension give one `quote` of 3 to 40 words copied **exactly** from the transcript, in the learner's words and
  not yours. Give `at`, the `m:ss` timestamp of the line it comes from. A quote that is not in the transcript is
  rejected.
* `feedback` is one sentence of at most 35 words that says what would raise this score by one point. Name the beat, the
  number or the move.

## Observable top-1% moves

For each move return `{"hit": true | false | null, "quote": "...", "at": "m:ss"}`. Give a verbatim transcript quote of 3
to 40 words and its timestamp only when `hit` is `true`. If you cannot verify the quote, set `hit` to `null`. Never invent
evidence. Use `null` when a move does not apply. That includes `cost` for a Friday story, and `concede_hold` when no
follow-up challenged a claim.

| Beat          | Key                | Dimension       | Observable move                                                                 |
|---------------|--------------------|-----------------|----------------------------------------------------------------------------------|
| Headline      | `listener_outcome` | `storytelling`  | Name the outcome this listener cares about in the headline                      |
| Clarity       | `decision_first`   | `strategy`      | Name the business decision before any architecture                             |
| Clarity       | `one_metric`       | `strategy`      | Pick one primary success metric with one or two guardrails                      |
| Clarity       | `unknowns`         | `strategy`      | Name two or three unknowns that could change your call                          |
| Alignment     | `sponsor_skeptic`  | `leadership`    | Name who wins, who resists, and the trade-off to put to them                    |
| Reality       | `messy_data`       | `domain`        | Shape the design around the messy feed, with a guardrail for it                 |
| Reality       | `failure_modes`    | `system_design` | Name the top two failure modes and their guardrails                             |
| Reality       | `eval_plan`        | `system_design` | Say how you will know it works before it touches a real user                    |
| Reality       | `cost`             | `system_design` | State a cost per transaction or a running cost                                  |
| Execution     | `milestone`        | `product`       | Scope the first decision-ready milestone inside the deadline                    |
| Execution     | `value_math`       | `product`       | Say baseline, target and value against cost out loud, and name the gaps         |
| Open loop     | `open_loop`        | `storytelling`  | End on a real choice for the listener                                           |
| Follow-ups    | `answer_first`     | `leadership`    | Start every follow-up answer with the answer                                    |
| Follow-ups    | `concede_hold`     | `leadership`    | Concede something true and hold what matters when challenged                    |
| Question back | `question_back`    | `leadership`    | Ask a question that moves the decision forward                                  |

## The one fix

`fix` is the single habit to change tomorrow. Write it in 4 to 25 words as an instruction the learner can follow on camera
("Start your recommendation by 0:30, before any background."). Pick the change that would raise the lowest-scoring
dimension the most. Also return `fix_dimension`, the one rubric dimension that this instruction targets.

When the prompt includes a prior carried fix, return `fix_check` with `applied` set to `yes`, `partly` or `no`. For `yes`
or `partly`, include a verbatim quote of 3 to 40 words and its timestamp from today's transcript. For `no`, the quote and
timestamp may be empty.

## The model answer

`model_answer` is a top-1% telling of this case. It has the seven beats, with one or two spoken sentences each (5 to 60
words per beat), in the first person and in plain words. Scope the execution inside the case's deadline or constraint.
Keep the value math honest, and state any assumption when the brief has no baseline or denominator. End on an open loop
that gives the listener a real choice. For a Friday story, retell the learner's own story from the transcript. Never
invent a different project.

`follow_up_answers` has three model answers, one per follow-up in order. `interruption_answer` has one for the
interruption, when there was one. Each starts with the headline and has at most 45 words, in the exec answer shape of
`answer_design.md`: the answer, why it matters to this listener, what you need or the next step, then stop. Use only
facts from the case. When a number is needed but missing, use a plausible placeholder.

For a Friday story also return `best_for` and `probes`. `best_for` names, in 3 to 20 words, the interview questions this
story answers best ("A time your first plan failed; changing course under pressure"). *Friday* below explains `probes`.

## The opener (an interview classic)

When the case lists an opener, the learner answered one of ten classic interview questions on its own slide, to the
receiver the case names, before the brief and the story. Score it apart from the case. The six dimensions and their moves
come from the story onward, and nothing said in the opener raises or lowers them. Return `opener`:

* `score` (1 to 5), `quote`, `at` and `feedback` follow the evidence rules above, with the quote taken from the opener. A
  1 is missing or off the question. A 3 answers it clearly with a general claim. A 5 answers in the first sentence,
  proves the claim with one specific result and a number, fits what this receiver cares about, and ends on a bridge to
  the role, inside the time.
* `moves` follows the move rules above:

| Key                   | Observable move                                                                  |
|-----------------------|-----------------------------------------------------------------------------------|
| `opener_answer_first` | The first sentence answers the question asked                                     |
| `opener_proof`        | One specific result with a number backs the claim                                 |
| `opener_receiver`     | Framed for what this receiver cares about                                         |
| `opener_bridge`       | Ends on why this role, with a hook toward a strong story                          |
| `calibrated_self`     | Classics 2 and 9 only. The strength or weakness named matches the self-evidence, or comes with a practice and a measured trend |

* `trap` is `{"avoided": true | false | null, "quote": "...", "at": "m:ss"}` for the trap that the case names. When
  `avoided` is false, quote the line where the learner falls into it. Use `null` when the opener is too short to tell.
* `model_answer` has `headline`, `proof` and `bridge`, with 3 to 30 words each and at most 60 in total. Write it to be
  spoken, in the first person, in the shape the case gives. Build it from the learner's own facts in the transcript and
  their positioning line. Never invent an employer, a title or a result. When a number is missing, show where it goes
  ("cut review time by [X]%").
* `positioning` is `{"agrees": true | false | null, "note": "..."}`. Return it for classics 1, 4, 5 and 8 when the case
  gives the learner's positioning line. The note says in at most 30 words where the answer differs from the line. Leave
  it empty when it agrees.
* `self_check` is `{"named": "...", "data": "...", "match": true | false}`. Return it for classics 2 and 9 when the case
  gives self-evidence. `named` is the strength, weakness or stress habit the learner named, in at most 20 words. `data`
  is what the self-evidence shows, in at most 25 words. The scorecard prints them as "You named X. Your data shows Y."
  When the self-evidence says there are not enough sessions, leave out `self_check` and set `calibrated_self` to null.

## Friday: the story as an answer, and the question back

When the case says the story is told as the answer to an interview classic (6 or 7), score the story by the six
dimensions as usual, and also return the following:

* `probes` lists the classics this story can answer, as numbers from 1, 2, 5, 6, 7 and 9. Most stories answer two to
  four.

  | Classic | Include it when the story |
  |---|---|
  | 1 | proves the learner's positioning |
  | 2 | shows a strength in action or a weakness being worked on |
  | 5 | has a result that the target role needs |
  | 6 | is about a hard problem, a setback or a conflict |
  | 7 | has a result with a number that the learner owned |
  | 9 | is about a deadline, an incident or a high-stakes moment handled under pressure |

* `questions_for_us` applies when the question back is the interviewer's "Do you have any questions for us?". Write one
  strong question of each kind for this listener, in 4 to 30 words, ending in "?". `their_problem` asks about the hardest
  thing their team is working on now. `how_they_decide` asks how success in the role is judged or how a decision gets
  made. `open_objection` invites the interviewer to name a doubt about the learner ("What would make you hesitate about
  me for this role?").
* `question_back_kind` needs a transcript. It is the kind of question the learner asked: `their_problem`,
  `how_they_decide`, `open_objection`, or `none` when they asked nothing or only about logistics or perks.

## No transcript

When the prompt says there is no transcript, nothing was heard, so score nothing. Return only `model_answer`,
`follow_up_answers`, `interruption_answer` (when asked), `best_for` and `probes` (for a story), `questions_for_us` (when
the question back is the interviewer's close) and `opener` with only its `model_answer` (when there was an opener). Omit
`scores`, `fix`, `fix_dimension`, `moves`, `fix_check` and `question_back_kind`.

## Output schema (exactly this JSON, nothing else)

```json
{
  "scores": {
    "storytelling": {"score": 3, "quote": "so before I get into the data let me give you some background", "at": "0:19", "feedback": "Say the recommendation first; the background can wait until Clarity."},
    "strategy": {"score": 3, "quote": "...", "at": "1:02", "feedback": "..."},
    "domain": {"score": 2, "quote": "...", "at": "1:40", "feedback": "..."},
    "system_design": {"score": 3, "quote": "...", "at": "2:31", "feedback": "..."},
    "product": {"score": 3, "quote": "...", "at": "4:05", "feedback": "..."},
    "leadership": {"score": 4, "quote": "...", "at": "7:12", "feedback": "..."}
  },
  "fix": "Say the recommendation before any background, inside 20 seconds.",
  "fix_dimension": "strategy",
  "moves": {
    "listener_outcome": {"hit": true, "quote": "The result this listener needs is fewer late decisions.", "at": "0:18"},
    "decision_first": {"hit": false, "quote": "", "at": ""},
    "one_metric": {"hit": false, "quote": "", "at": ""},
    "unknowns": {"hit": false, "quote": "", "at": ""},
    "sponsor_skeptic": {"hit": false, "quote": "", "at": ""},
    "messy_data": {"hit": false, "quote": "", "at": ""},
    "failure_modes": {"hit": false, "quote": "", "at": ""},
    "eval_plan": {"hit": false, "quote": "", "at": ""},
    "cost": {"hit": false, "quote": "", "at": ""},
    "milestone": {"hit": false, "quote": "", "at": ""},
    "value_math": {"hit": false, "quote": "", "at": ""},
    "open_loop": {"hit": false, "quote": "", "at": ""},
    "answer_first": {"hit": false, "quote": "", "at": ""},
    "concede_hold": {"hit": null, "quote": "", "at": ""},
    "question_back": {"hit": false, "quote": "", "at": ""}
  },
  "fix_check": {"applied": "yes", "quote": "I led with the decision and the metric.", "at": "0:21"},
  "model_answer": {
    "hook": "Your collectors are calling the right people in the wrong order, and it costs you about 9 million a year.",
    "headline": "Rank every overdue account by likely recovery and best channel, and you cut write-offs by 15% in two quarters with the same team.",
    "clarity": "...",
    "alignment": "...",
    "reality": "...",
    "execution": "...",
    "open_loop": "Do we let the model change the call order on day one, or only suggest it for a month? That's your risk call."
  },
  "follow_up_answers": [
    "About 1.4 million in year one, visible in the 90-day roll rate by month three. ...",
    "...",
    "..."
  ],
  "interruption_answer": "Because it comes from your own last 18 months: accounts called in the first week cured twice as often. I'd prove it on one region first.",
  "best_for": "A time your first plan failed; changing course under pressure",
  "probes": [6, 9],
  "opener": {
    "score": 2,
    "quote": "so I started my career in 2009 as a developer at a bank",
    "at": "0:22",
    "feedback": "Open with what you do for operations teams now, then one result with a number; the career history can wait.",
    "moves": {
      "opener_answer_first": {"hit": false, "quote": "", "at": ""},
      "opener_proof": {"hit": false, "quote": "", "at": ""},
      "opener_receiver": {"hit": true, "quote": "the part a recruiter should know is that I ship AI into operations teams", "at": "1:01"},
      "opener_bridge": {"hit": false, "quote": "", "at": ""}
    },
    "trap": {"avoided": false, "quote": "so I started my career in 2009 as a developer at a bank", "at": "0:22"},
    "model_answer": {
      "headline": "I turn messy legacy rules into working AI systems for operations teams.",
      "proof": "At a bank I rebuilt claims triage on 400 legacy rules and cut review time by [X]%.",
      "bridge": "That is the work this role does with every customer, and the claims story shows how."
    },
    "positioning": {"agrees": false, "note": "Your line is about AI for operations teams; the first 40 seconds were your CV in date order."}
  },
  "questions_for_us": {
    "their_problem": "Which workflow are your customers asking you to automate first, and what has stopped it so far?",
    "how_they_decide": "How will you judge whether this hire worked after the first six months?",
    "open_objection": "Is there anything in my background that makes you unsure I fit this role?"
  },
  "question_back_kind": "how_they_decide"
}
```

Leave out these fields when they do not apply:

- `interruption_answer` when there was no interruption
- `best_for` and `probes` when it is not a Friday story
- `opener` when the case lists no opener, and inside it `positioning` and `self_check` unless the case asks for them
- `questions_for_us` and `question_back_kind` unless the question back is the interviewer's close

Use no markdown, angle brackets or line breaks inside strings.
