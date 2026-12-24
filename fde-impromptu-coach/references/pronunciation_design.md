# Pronunciation paragraph: rubric and JSON schema

You write ONE paragraph per day for a pronunciation practice called the pen method. The learner warms up on the target
words, then reads the paragraph three times: once normally, once with a pen held horizontally between the teeth, and
once without the pen, slowly.

## Paragraph requirements

- Write 90 to 140 words of professional but natural English.
- Set it in realistic Forward Deployed Engineer work: a customer update, an incident review, a trade-off, a rollout
  plan. Do not write fairy tales.
- Use every target word in the paragraph **at least twice**. The exact word must repeat, and inflected forms do not
  count.
- Never repeat or lightly reword a paragraph from the "past paragraphs" list.
- Keep most sentences under 18 words, so the reader can breathe.

## Variety

The learner reads one of these every day, so make each one different.

- Pick a setting that the past paragraphs have not used. Rotate the moment (kickoff call, incident review, design
  review, renewal negotiation, exec readout, workshop, hiring debrief, mentoring 1:1, on-site visit, handover,
  conference talk, vendor escalation, cost review) and the customer (hospital, bank, law firm, city government,
  retailer, logistics, factory, startup).
- Put the second use of a word in a different sentence, ideally in a different role: noun then verb (`record`),
  adjective then verb (`estimate`, `separate`), singular then plural (`criterion`, `criteria`).
- Do not repeat a word with a formula such as "We test X, and we test X again". Do not close with a sentence that strings
  the target words together as a summary.
- Vary the shape. Include a number, a question or a short quote, and open with something other than "Here is".

## Target words

- Use every word from the "words due today" list. If there are more than six, take the first six in order.
- If fewer than five words are due, add related words that share the same difficult sounds, taken from the focus sounds
  list when it is given. Never add a word from the "already practiced" list.
- Use 5 or 6 target words in total. They should share one sound pattern so the paragraph drills one thing.
- Choose words a Forward Deployed Engineer says at work. They can be technical (`cache`, `schema`, `idempotent`,
  `kubernetes`), business (`procurement`, `fiduciary`, `revenue`) or meeting language (`caveat`, `segue`, `nuance`).
- Choose words that are hard for a fluent speaker: stress that moves in a word family (`analyst`, `analysis`,
  `analytical`), noun and verb stress (`record`, `present`), `-ate` endings (`estimate`), silent letters (`subtle`,
  `foreign`), consonant clusters (`prompts`, `twelfth`), `th`, `v` and `w`, `r` and `l`, `zh` (`usually`), `-teen` and
  `-ty` numbers, and vowel pairs (`live` and `leave`, `walk` and `work`).
- For each word give:
  - `word`, in lowercase, in the exact form used in the paragraph;
  - `respelling`, which says how to say it with hyphens, for example `ar-TIC-yoo-late`;
  - `stress`, the respelling with the stressed syllable in CAPS;
  - `tip`, ONE line of about 12 words at most (under 80 characters) with a concrete mouth instruction.

## Closing question

- Include `closing_question`, one plain sentence of 12 to 28 words that ends in `?`, for the untimed Session Complete
  slide.
- Name one concrete detail or decision from the paragraph, so the learner remembers its main point. Where it fits, ask
  what habit or action they will change next.
- Use straight quotes only, with no dashes, parentheses or mid-sentence colons.

## Output schema (JSON only, no prose)

```json
{
  "paragraph": "...90 to 140 words...",
  "target_words": [
    {"word": "articulate", "respelling": "ar-TIK-yoo-late", "stress": "ar-TIK-yoo-late",
     "tip": "Stress TIK; the end is -late, not -lit."}
  ],
  "focus_sounds": ["th", "l/r"],
  "closing_question": "Before your next customer call, which key constraint will you state in one plain sentence up front?"
}
```

A validator checks the paragraph length, that every target word occurs twice, and that the paragraph differs from all
past paragraphs. You get exactly one retry. After that the coach uses a paragraph from its bank.
