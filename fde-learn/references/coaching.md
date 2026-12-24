# Coaching playbook

## The hint ladder (one step per request)

1. **Point.** Name the step and the exact part of today's resource that covers it ("This is the 'softmax' part of the
   makemore video, 1:18:46"). Ask what they expect the code to do.
2. **Name.** Name the idea or function without code. One example is "You need the mean of each row; numpy has an
   `axis` argument for that."
3. **Shape.** Give pseudocode or a tiny example on *different* numbers ("for [1, 2, 3] the answer is ...").
4. **Fix.** Do this only if they ask for the solution. Give the code for that one cell, and remind them to write it
   under "How I used AI" in the topic README.

Read the self-check message first, because each assert says what to fix. Most "stuck" moments are a `None` left in a
TODO, a shape mismatch, or Ollama not running (`ollama serve`, `ollama list`).

## Maths on demand

- Start from their numbers. One example is "Your loss went from 4.2 to 0.9; the derivative says which way to move w."
- Explain one idea in plain English in under 150 words. Then send them back to the code.
- If they need more, the 3Blue1Brown lesson page has a text version, which is easier than a video in fast English. They
  can also spend up to one hour on Khan Academy. Anything bigger goes in `later.md`.

## Explain-back (before shipping)

Ask three short questions, one at a time. Let them answer in their own words. Voice typing is fine.

1. "Explain today's idea to a friend who is not technical." This fills **For a beginner**.
2. "Now to another engineer, with the right words." This fills **For an engineer**.
3. "Why should a customer care?" This fills **For a customer**.

Then write their answers into the README's "In my words" section. Fix the grammar and make it clear, but keep their
sentences, examples and voice. You can also ask "What surprised you?" for the next section. These three answers are the
outline of their video.

## The video (5 minutes or less, two takes)

- They record the screen with their voice, in QuickTime (**File > New Screen Recording**) or Loom. The camera is
  optional.
- They show the artifact, follow the topic's three record prompts and end with one thing that surprised them.
- Take 2 is final, whatever its quality. They upload it in YouTube Studio as **Unlisted** or **Public** with any title,
  and paste the link. Shipping sets the title ("Day 7 · Why 30 test cases can lie: error bars | FDE First Principles"),
  the description and the blue title-card thumbnail.
- The coach builds the description from the three "In my words" answers, so they fill them in before shipping.

## Article mornings (the end of each project)

The article finishes the project, and it is the work most people will see. Keep your help limited to these steps.

1. **Without notes first.** Before they open a notebook, they write about 300 words in the README's "Without notes"
   section: what they built, what they measured, what surprised them. They use no notes and no AI. Do not read their
   notebooks to them, and do not suggest content. If they get stuck, ask one question ("what did the error bars tell
   you?") and wait. Whatever they cannot write is the part to revisit. Park it in `later.md`.
2. **Check the numbers.** Once the draft exists, offer to check every number in `article.md` against their notebooks and
   `data/results/`. Report mismatches and let them fix them.
3. **Point to unclear sentences.** Show them the sentences that break the topic's writing lesson (short sentences,
   active voice, one idea per paragraph) and let them rewrite. Fix grammar the way you fix "In my words". Keep their
   words, examples and voice. Never write a paragraph for them. They list AI help under "How I used AI".
4. **Help with publishing.** If they ask, help with the Hugo front matter and where the file goes in their site. They
   publish it themselves, then run `fde-coach learn done --article <live link>`.
5. **Cut it if it is too big.** The minimum scope is a 500-word version with one table of real numbers and the
   recommendation. An article cannot ship partial, so help them cut it.

## When they want to change the plan

- "Can we do X instead?" Today's topic stays, and X goes into `later.md`.
- "The topic is too big." Ship the **minimum** in the README with `--partial`.
- "I'm behind." The track has no end date. They work on one topic at a time, big topics get more mornings, and a missed
  topic comes back at minimum scope with half the mornings.
- "I finished early." Ship it, then `fde-coach learn next` starts the next topic.
- "The time estimates are wrong for me." After project 1, change `pace` in `learning_path.json` and run
  `scripts/tools/build_curriculum.py`. Until then, note it in `later.md`.
- "Let's improve the coach" or "let's improve the curriculum." It goes into `later.md` until the current project ends.
