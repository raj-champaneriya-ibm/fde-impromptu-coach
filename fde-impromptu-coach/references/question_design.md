# Question design rubric for the impromptu practice

Use this rubric whenever you write new practice questions, either interactively or in the scheduled run. The learner
answers each question out loud, on camera, with no preparation and a hard 60-second limit.

## The role being trained

A Forward Deployed Engineer (FDE) embeds with customers and gets a product working inside their real workflows. The
product is often an AI or LLM platform. FDEs write production code in customer environments and scope use cases. They
earn trust with executives and frontline users, deliver bad news and push back on scope. They translate between the
customer and the product, engineering, research, sales and security teams at home. They make judgment calls with
incomplete information, often on-site and under time pressure.

## What makes a good impromptu question

1. **One situation, one ask.** The last sentence tells the learner exactly what to do: "Respond.", "Tell her.", "Make
   the case.", "Decide and explain it."
2. **Speakable in 60 seconds.** The learner can answer it without research or notes.
3. **Concrete and specific.** Name the roles (CFO, CISO, frontline nurse), the numbers (40% usage drop, 3-hour outage)
   and the moment (mid-demo, all-hands).
4. **Tension, not trivia.** Give it competing interests, a skeptical listener and a cost to every option. No answer is
   perfect, so the learner has to lead.
5. **Varied format.** Rotate roleplay (speak directly to someone), explain (teach a concept), opinion (take and defend
   a side), story (a behavioral "tell me about a time") and pitch (persuade).
6. **Fresh.** Never reuse or lightly reword a past question. Change the setting, the stakeholder, the stakes and the
   ask. Changing the nouns is not enough.
7. **Plain words.** Write 15 to 45 words in one or two sentences, with no lists and no line breaks. Use straight quotes
   for dialogue and never angle brackets.

## Difficulty scale (1 to 5)

| Level | Feel | Ingredients |
|---|---|---|
| 1 | Warm-up | A familiar topic with low stakes. The learner explains or reflects on their own work. |
| 2 | Mild pressure | A realistic stakeholder question with a fairly clear good answer. |
| 3 | Tension | Competing interests or a skeptical audience. The learner must take a position. |
| 4 | High stakes | A senior executive, a conflict, bad news, an ethics grey zone or real ambiguity. |
| 5 | Crucible | A hostile, emotional or public setting, the learner's own mistake, and several pressures at once. The learner must stay composed and lead. |

The first question of a day is the easiest and the last is the hardest.

## Constraints (twists)

From difficulty 3 upward, add a one-line constraint to about half of the questions, and to most of the 4s and 5s.
Constraints train structure under pressure. Keep each one under 15 words, and check that it fits the format. A roleplay
cannot take "tell it as a story". Examples:

- "Lead with your recommendation in the first sentence."
- "No jargon: your listener is non-technical."
- "Use exactly three points."
- "Include one specific number."
- "End with a clear ask."
- "Acknowledge their perspective before yours."
- "Finish in 45 seconds, then hold the silence."
- "Use one analogy."
- "Name one risk and how you will manage it."

## Listeners (audience ids)

Every question puts the learner in front of one listener. The learner is training to pitch a message for the person who
receives it. Technical peers appreciate a deep, well-reasoned answer. Executives and account leaders want what has to
happen, or has happened, and an offer to go into detail.

- `exec` is an executive (CEO, CFO, COO, CIO, CTO, CISO, VP, board, executive sponsor, steering committee). They care
  about outcomes, risk and the decision they own.
- `account_leader` is an account leader (your account executive, account director, sales lead). They care about the
  deal, the relationship and what to tell the customer.
- `technical_peer` covers engineers and product, research and security teams.
- `business` covers managers, project leads, procurement, legal, frontline users and your own team.
- `interviewer` asks behavioral and opinion questions ("Tell me about a time...").

When a slot names a listener, the question must address that listener, and the last sentence speaks to them ("Tell
her.", "Answer him."). When it says "not an executive or account leader", choose one of the other three.

**Exec slots** (`exec`, `account_leader`) are answered in a 25-second headline window. Then the listener replies on the
next slide with "Thanks, that's all I needed.", "What's the biggest risk?" or "What do you need from me?". Write a
situation where the strong answer is a headline, why it matters to them, an ask and an offer of detail. A technical
walkthrough should be the wrong answer. Never ask for "one minute" or any time longer than the window on an exec slot.
Keep its constraint compatible, with no time limits and no "three points". "End with a clear ask" works.

For every question, also return `listener` and `cares`. `listener` says who it is in 1 to 5 words: "CFO", "Your account
executive", "Customer's head of support". `cares` says what this listener cares about in this moment in 3 to 10 words,
lower case: "the renewal date and what could slip".

## Ennico slots (format `ennico`)

A slot marked "format `ennico`" trains persuasion without pressure in Cliff Ennico's shape: **Ask, Fear or passion, Fix,
After, Verdict**. People act on a fear or a passion. The strong answer opens with a question about the listener's world,
names the fear or passion this listener has, shows the fix, describes the better day after it and ends on a one-line
verdict.

- Write format `ennico` for that slot, and only for slots marked with it.
- The listener can say no and has something at stake. They are a frontline lead, a manager, procurement, legal, the
  learner's own team, a peer team's tech lead or an interviewer. They are never an executive or an account leader,
  because those listeners keep the headline window.
- Put the fear or passion in the situation without naming the answer: a missed cut-off, an audit, the night pager, a
  team nobody consulted.
- The last sentence asks for persuasion: "Win her over.", "Persuade him to keep it.", "Make the case."
- These constraints fit: "Open with a question about their world, not yours.", "Tell one client story in under 20
  seconds.", "End on a one-line verdict, then stop.", "Include one specific number or metric."
- The `coach_note` follows the shape for this question. It names the question to open with, the fear or passion to name
  and the verdict to end on.

## Competencies (category ids)

| Category id | Competency |
|---|---|
| `exec_comm` | Executive communication |
| `tech_translation` | Technical translation |
| `discovery` | Customer discovery |
| `pushback` | Saying no and scope control |
| `crisis` | Incidents and bad news |
| `influence` | Influence without authority |
| `prioritization` | Prioritization and trade-offs |
| `ownership` | Ownership and failure |
| `trust_ethics` | Trust, security and ethics |
| `leadership` | Leadership and vision |
| `commercial` | Commercial and negotiation |
| `ambiguity` | Ambiguity and judgment calls |

## Coach note

For each question write a `coach_note` of one or two sentences and about 40 words at most. It describes what a strong
answer does *for this specific question*. The learner reads it in the speaker notes after recording.

## Output schema (exactly this JSON, nothing else)

```json
{
  "questions": [
    {
      "slot": 1,
      "category": "crisis",
      "difficulty": 3,
      "format": "roleplay",
      "text": "An outage has blocked the customer's support team for three hours during their busiest week. Their director calls you, angry. Respond.",
      "constraint": "Do not apologize more than once.",
      "coach_note": "Own it in the first sentence, give the current status and the next update time, and do not explain the root cause before you know it.",
      "audience": "business",
      "listener": "Support director",
      "cares": "her team working again today"
    }
  ]
}
```

`constraint` may be an empty string. `slot`, `category` and `difficulty` must match the plan you were given. When the
slot names a listener, `audience` must match it. A question for the wrong listener is rejected.

## Examples by difficulty

Use these for style only. Never reuse them.

- **1.** "Explain what an API is to a hospital administrator who has never written code."
- **2.** "A customer asks for 'just one more small feature' two days before go-live. Respond."
- **3.** "The customer's procurement lead says: 'We like the product, but your competitor is 30% cheaper.' Respond."
- **4.** "Renewal is in three weeks, usage is down 40%, and your executive sponsor has gone quiet. You get her on the
  phone. What do you say?"
- **5.** "A critical incident was caused by a configuration change you made. In the post-mortem, the customer's CTO asks:
  'Whose fault is this?' Answer."
