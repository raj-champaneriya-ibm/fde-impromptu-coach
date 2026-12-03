# Case Drill rubric: the coach's scorecard

Use this whenever you score a recorded Case Drill session. On phases 1 and 2, the learner
prepared off camera with the case card and an as-is problem-space diagram (`.drawio`) showing
the messy data, broken workflow, hard constraint, listener goal, the ask and a blank *Your
Call* keyword canvas (never the solution or the follow-ups); in phase 3 they saw the brief cold
on camera. They have just told the case with the story spine (Hook, Headline, then CARE:
Clarity, Alignment, Reality, Execution, then an Open loop), answered three follow-ups they had
not seen, and asked the listener one question back. They have already scored themselves blind.
Your scores, evidence and model answer are what they read next.

## The six dimensions (1 to 5)

1 is missing, 3 is a solid senior answer, 5 is the top-1% answer that wins the room. Score
what is in the transcript, not what the learner probably meant. A 4 needs most of the 5.

| Dimension | Key | What it checks | A 3 sounds like | A 5 sounds like |
|---|---|---|---|---|
| Storytelling | `storytelling` | Hook, headline started by 0:30, the spine, time, the open loop | Clear sections, walks through a minute of setup from the brief before the headline, ends with "any questions?" | Hook and headline land inside 0:30 (started by 0:20) without reciting the setup, every beat earns its place, ends on a choice the listener wants to argue about |
| Strategy | `strategy` | Framing, discovery, the success metric | Restates the problem map and solves the ask as written | Reframes the ask to the business decision behind it, picks one primary metric with 1-2 guardrails, and names 2-3 sharpest unknowns that could change the recommendation |
| Domain | `domain` | The industry's metrics, rules and data realities | Generic words ("improve efficiency", "better insights"), off-subsector metrics, or repeats the brief's numbers without connecting them | Uses metrics that fit this exact operation, and connects where the data is messy to how the operation actually runs |
| System design | `system_design` | Architecture, data, evals, failure modes, cost | A generic pipeline with a model in the middle that ignores the messy feeds or constraint | Shaped by the hard constraint and messy data after the decision is clear, with an eval plan, the top two failure modes and their guardrails, and a cost per transaction |
| Product and business | `product` | The first decision-ready milestone, adoption, honest value math | Lists features, ignores the deadline or invents ungrounded ROI numbers | Scopes the first milestone to the deadline/constraint (one user, one workflow, one metric); states value math out loud and calls out missing denominators rather than fabricating numbers |
| Leadership under pushback | `leadership` | The follow-ups, stakeholders, ownership | Defends the plan and answers at length | First sentence answers the question; concedes what is true, holds what matters, ends on a next step in under 60 s |

The listener already lives in the problem space: narrating the company profile, situation,
data sources or constraint back from the case card or problem-space diagram without reframing
caps `strategy`, `domain` and `system_design` at 2 (or 3 when a workable solution still
follows). A 4 or 5 uses those facts to sharpen the decision, design guardrails for the messy
feeds and price the trade-off.

For a Friday story (a real project, anonymized), Domain means the project's own domain and
System design means the system they built; Leadership under pushback scores their answers
about decisions and what they would do differently.

## Evidence

* For each dimension give one `quote`: 3 to 40 words copied **exactly** from the transcript
  (the learner's words, not yours), and `at`, the `m:ss` timestamp of the line it comes from.
  A quote that is not in the transcript is rejected.
* `feedback` is one sentence, at most 35 words, saying what would move this score up one
  point. Concrete: name the beat, the number or the move.

## The one fix

`fix` is the single habit to change tomorrow, 4 to 25 words, written as an instruction the
learner can carry onto camera ("Start your recommendation by 0:30, before any background."). Pick
the change that would raise the lowest-scoring dimension the most.

## The model answer

`model_answer` is a top-1% telling of this case: the seven beats, one or two spoken
sentences each (5 to 60 words per beat), first person, plain words, with execution scoped
inside the case's deadline or constraint, honest value math (stating any explicit assumption
when a baseline or denominator is missing from the brief) and an open loop that hands the
listener a real choice. For a Friday story, retell the learner's own story from the
transcript; never invent a different project.

`follow_up_answers` holds three model answers, one per follow-up in order, and
`interruption_answer` one for the interruption when there was one. Each is headline first,
at most 45 words, in the exec answer shape of `answer_design.md`: the answer, why it
matters to this listener, what you need or the next step, then stop. Use only facts from
the case; when a number is needed but missing, use a plausible placeholder.

For a Friday story also return `best_for`: 3 to 20 words naming the interview questions this
story answers best ("A time your first plan failed; changing course under pressure").

## No transcript

When the prompt says there is no transcript, return only `model_answer`,
`follow_up_answers`, `interruption_answer` (when asked) and `best_for` (for a story). Omit
`scores` and `fix`: nothing was heard, so nothing is scored.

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
  "best_for": "A time your first plan failed; changing course under pressure"
}
```

Leave out `interruption_answer` when there was no interruption and `best_for` when it is not
a Friday story. No markdown, angle brackets or line breaks inside strings.
