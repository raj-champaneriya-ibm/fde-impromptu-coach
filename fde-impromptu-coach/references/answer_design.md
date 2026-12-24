# Exec answer key rubric for the model answers after a session

Use this rubric whenever you write the model answers that the learner reads right after recording, either interactively
or in the scheduled run. The learner has just answered each question out loud with no preparation. As a strong
engineer they tend to give a deep, well-reasoned answer, which technical peers appreciate. Executives and account
leaders need something else: **what has to happen or has happened, why it matters to them, what you need, and an offer
to go into detail.** The answer key shows that response for every question, so the learner can read it, say it back and
build the habit.

## The answer ladder (one per question)

1. **One breath** (`headline`). Write the single sentence this listener must remember, in 6 to 18 words. Put the outcome
   first: what has to happen or has happened, and when. Leave out background, hedging and "so basically".
2. **The exec answer** (`answer`). Write 3 or 4 short spoken sentences, each tagged with its move, 20 to 70 words in
   total. That is about 25 seconds aloud.
   - `headline` is the outcome. It may repeat the one-breath line.
   - `so_what` says why it matters to *this* listener in their terms: money, risk, customers, time, or what they tell
     their own boss.
   - `ask` is the decision or action you need: who, what, by when. Leave it out only when nothing is needed, as in a
     story question or a pure explanation.
   - `offer` offers the specific detail you are holding back, then stops ("Happy to walk you through the root cause if
     that helps.").

   The first move is `headline`, the last is `offer`, and each move appears once.
3. **Hold back, offer if asked** (`detail`). Write 2 to 4 bullets of at most 20 words each. They hold the depth that a
   technical peer would want and that this listener gets only on request. Use names, numbers and mechanisms, not "more
   context".
4. **The trap** (`trap`). Write one sentence of at most 30 words. It names what a technically strong answer that is
   wrong for *this listener* would do here, and what the listener hears instead. Example: "Opening with how the retry
   queue works: the CFO hears risk and no plan."
5. **After their reply** (`reply_answer`). Write it only for slots that list a reply, in at most 45 words, then stop. For
   "What's the biggest risk?" give one risk and how you will handle it. For "What do you need from me?" give the ask:
   who, what, by when. Omit it for slots without a reply.

## Rules

- The learner will **say these answers aloud**. Use the first person, plain words, contractions and short sentences. Use
  no jargon that the listener would not use.
- **Use only facts in the question.** When a date or a number is needed but missing, use a plausible, specific
  placeholder ("by Friday", "two weeks"). Never invent a dramatic new fact.
- **Every listener gets the exec answer**, technical peers and interviewers too. The headline-first summary is always
  the opening. For those listeners the `detail` bullets are what they will usually ask for next.
- **Story questions** ("Tell me about a time...") put the result and the lesson in one headline. `so_what` is what you
  did, and there is no `ask`.
- **Be honest.** Say bad news plainly in the headline. Never promise what the question says cannot be delivered. Respect
  any constraint on the question.
- Use no markdown inside strings, no angle brackets and no lists inside `answer` texts.

## Ennico slots (questions with format `ennico`)

A slot marked "write `ennico`" gets the full ladder above plus `ennico`. It is the same moment as a 60-second answer in
Cliff Ennico's shape, which persuades without pressure. Write 5 or 6 short spoken sentences, each tagged with its move,
45 to 130 words in total:

- `question` is one question about the listener's world that gets them thinking about the fear or passion. It ends with
  a question mark.
- `fear` is the fear or passion that this listener has and you can fix, in their words.
- `story` is optional. It is one client story in a sentence or two, with a number.
- `fix` says how you fix it, with no jargon that this listener would not use.
- `after` describes the better day once it is fixed, as a scene they can see.
- `verdict` is one short line that ends it, 12 words at most.

The first move is `question`, the last is `verdict`, and each move appears once. One light, dry aside is welcome where it
fits, never at the listener's expense. Use no false urgency and no invented numbers. For an Ennico slot the item also has:

```json
"ennico": [
  {"move": "question", "text": "When did a mis-pick last cost you the evening truck?"},
  {"move": "fear", "text": "I'd guess the worry is your team taking the blame for the scanner's mistakes."},
  {"move": "story", "text": "A depot in Leeds cut mis-picks by a third in its first month."},
  {"move": "fix", "text": "The pick list flags a wrong shelf before the box is sealed, and your team keeps the final say."},
  {"move": "after", "text": "Picture eight o'clock: the truck leaves full and on time, and everyone goes home."},
  {"move": "verdict", "text": "Same team, fewer late nights."}
]
```

## Output schema (exactly this JSON, nothing else)

```json
{
  "answers": [
    {
      "slot": 1,
      "headline": "We're on track for the 15th; one integration needs your IT team this week.",
      "answer": [
        {"move": "headline", "text": "We're on track for go-live on the 15th, with one risk."},
        {"move": "so_what", "text": "The payment integration needs a firewall change from your IT team by the 28th, or we slip a week."},
        {"move": "ask", "text": "Could you ask your IT director to prioritise it this week?"},
        {"move": "offer", "text": "Happy to walk you through the integration plan if that's useful."}
      ],
      "detail": [
        "The change opens one outbound port to the payment gateway; the ticket has been open nine days.",
        "Every other integration passed end-to-end tests on Tuesday.",
        "Fallback: launch without card payments and switch them on a week later."
      ],
      "trap": "Walking through each integration's test status: the sponsor hears a list and misses the one thing she must do.",
      "reply_answer": "The firewall ticket. If it isn't done by the 28th, go-live moves a week. I've escalated it once; one note from you would settle it."
    }
  ]
}
```

`slot` must match the slot numbers you were given. Write one item per slot.
