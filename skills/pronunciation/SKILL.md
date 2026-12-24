---
name: pronunciation
description: Pronunciation practice from FDE Impromptu Coach. The pen method is a 5-minute audio drill on the learner's hard words and a verbatim passage from a public-domain book. Use when the user types /pronunciation or says pronunciation (also misspelt "pronounciation", "pronunciaton"), pronounce, the pen method, hard words, add a hard word, clearer speech or articulation practice, or asks for their pronunciation streak, status or history. Runs the fde-coach CLI on macOS. Impromptu and legato have their own skills.
argument-hint: "[start | status | history | words | add <word> | remove <word> | passage <id> | upload]"
compatibility: macOS with FDE Impromptu Coach installed (the fde-coach CLI).
---

# Pronunciation practice (the pen method)

This practice runs at 05:45. The learner warms up on up to 3 of their due hard words and then the passage's own. They
read the passage three times, with a pen between their teeth in Round 2, and say the words again. The Session Complete
slide asks a closing question about the passage. The practice is audio only, takes about 5 minutes, and stops and saves
by itself. The text is a verbatim paragraph from a free public-domain book. The umbrella skill `fde-impromptu-coach`
covers set-up, settings, the passage library and troubleshooting.

The CLI is `~/FDE-Impromptu/bin/fde-coach`, written `fde-coach` in this file. If it does not exist, the coach is not
installed. Point the learner to *Install* in the `fde-impromptu-coach` skill and stop. Paths written as
`fde-impromptu-coach/...` are in the repo clone. The installed copy has the same files at `~/FDE-Impromptu/src/...`, so
this skill works from any workspace.

## What to run

Take the arguments from the words after the slash command, or from `$ARGUMENTS` if it was filled in. If there are none,
or the agent loaded this skill from the conversation, use the learner's own words. Run the first row that fits.

| Arguments or words | Run | Tell the learner |
|---|---|---|
| empty, `start`, "pen method", "start pronunciation" | `fde-coach pronounce session --detach` | It has warm-up words, 3 rounds with the pen in Round 2, then the words again. It takes about 5 minutes, records audio only and saves by itself. Check `fde-coach pronounce status` afterwards. |
| `status`, `streak` | `fde-coach pronounce status` | |
| `history` | `fde-coach pronounce history` | |
| `words`, "which words are due?" | `fde-coach pronounce words` | The pool and what is due. |
| `add <word>`, "add a hard word" | `fde-coach pronounce words --add <word>`, once per word | |
| `remove <word>` | `fde-coach pronounce words --remove <word>` | |
| `passage <id>`, "read Walden today" | `fde-coach library list` (filter with `--theme` or `--level`), then `fde-coach pronounce generate --replace --passage <id>` before recording | The passage's author and work, but not its text. |
| "I've read this passage before", "same passage again", "skip this passage" | `fde-coach pronounce passage --flag repeated`, then `fde-coach pronounce generate --replace` if today is not recorded | The passage stays away from both practices for 120 days. Do not show the new passage's text. |
| "this passage was too easy", "this passage was too hard" (the passage, not the questions) | `fde-coach pronounce passage --flag too-easy` or `fde-coach pronounce passage --flag too-hard` | The passage goes to the back of the queue. |
| "this passage was useless", "never show it again" | `fde-coach pronounce passage --flag unhelpful` | The passage stays away from both practices for a year. |
| `upload`, "the upload didn't happen" | `fde-coach pronounce upload` | |
| anything else | the table in the `fde-impromptu-coach` skill | |

When pronunciation ends, it offers legato.

## Rules

1. **Cold read.** Today's passage stays hidden until it is recorded. Do not use a reveal flag and do not open the deck
   unless the learner asks.
2. **Never write or rewrite a passage.** The text comes only from the passage library, either built in or imported from
   a free book. Claude writes coach notes for hard words and nothing else. Never offer an AI-written paragraph.
3. **Run it detached.** Always use `--detach`, then check `fde-coach pronounce status`.
4. **Record one take a day.** If today is already recorded, say so. Record again only if they want another take
   (`fde-coach pronounce session --force --detach`).
5. **Unslop before presenting.** Run the pass in `fde-impromptu-coach/references/unslop.md` on any text you write for
   the learner before you show it. Scan for each numbered pattern, rewrite the violations, and keep the meaning and
   tone. Passage text is exempt. Never open the hidden deck to run the pass.
