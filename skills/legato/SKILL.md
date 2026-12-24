---
name: legato
description: Legato practice from FDE Impromptu Coach. It trains smooth, connected speech in a 5-minute audio drill with breath and hum, a linking drill, three reads of a public-domain passage and a 45-second impromptu response to the author. Use when the user types /legato or says legato (also misspelt "lagato", "legatto"), connected speech, linking words, sounding less choppy or smoother, breath or fluency practice, or asks for their legato streak, status or history. Runs the fde-coach CLI on macOS. Impromptu and pronunciation have their own skills.
argument-hint: "[start | status | history | passage <id> | themes <theme> | upload]"
compatibility: macOS with FDE Impromptu Coach installed (the fde-coach CLI).
---

# Legato practice (smooth, connected speech)

This practice runs at 06:00. The learner breathes and hums, then practises a linking drill built from the passage
("turn it off" becomes "tur-ni-toff"). They read the passage three times: with breath marks and underlined joins, on one
note, and in a natural voice. Then they answer the author for 45 seconds. The Session Complete slide asks a closing
question about the passage. The practice is audio only, takes about 5 minutes, and stops and saves by itself. The text
is a verbatim paragraph from a free public-domain book. The umbrella skill `fde-impromptu-coach` covers set-up,
settings, the passage library and troubleshooting.

The CLI is `~/FDE-Impromptu/bin/fde-coach`, written `fde-coach` in this file. If it does not exist, the coach is not
installed. Point the learner to *Install* in the `fde-impromptu-coach` skill and stop. Paths written as
`fde-impromptu-coach/...` are in the repo clone. The installed copy has the same files at `~/FDE-Impromptu/src/...`, so
this skill works from any workspace.

## What to run

Take the arguments from the words after the slash command, or from `$ARGUMENTS` if it was filled in. If there are none,
or the agent loaded this skill from the conversation, use the learner's own words. Run the first row that fits.

| Arguments or words | Run | Tell the learner |
|---|---|---|
| empty, `start`, "connected speech", "linking practice" | `fde-coach legato session --detach` | It has breath and hum, a linking drill, 3 reads and a 45-second response. It takes about 5 minutes, records audio only and saves by itself. Check `fde-coach legato status` afterwards. |
| `status`, `streak` | `fde-coach legato status` | |
| `history` | `fde-coach legato history` | |
| `passage <id>`, "read Walden today" | `fde-coach library list` (filter with `--theme` or `--level`), then `fde-coach legato generate --replace --passage <id>` before recording | The passage's author and work, but not its text. |
| "I've read this passage before", "same passage again", "skip this passage" | `fde-coach legato passage --flag repeated`, then `fde-coach legato generate --replace` if today is not recorded | The passage stays away from both practices for 120 days. Do not show the new passage's text. |
| "this passage was too easy", "this passage was too hard" (the passage, not the questions) | `fde-coach legato passage --flag too-easy` or `fde-coach legato passage --flag too-hard` | The passage goes to the back of the queue. |
| "this passage was useless", "never show it again" | `fde-coach legato passage --flag unhelpful` | The passage stays away from both practices for a year. |
| `themes <theme>`, "only speeches" | `fde-coach config --set 'legato.themes=["speaking"]'`. The themes are speaking, story, reflection, india and nature. | |
| `upload`, "the upload didn't happen" | `fde-coach legato upload` | |
| "felt choppy", "flow too easy" | nothing to run | The *Choppy*, *Mostly smooth* and *Smooth* buttons after the session move the flow level. |
| anything else | the table in the `fde-impromptu-coach` skill | |

Legato is the last practice of the morning. The impromptu answer key opens when it ends.

## Rules

1. **Cold read.** Today's passage stays hidden until it is recorded. Do not use a reveal flag and do not open the deck
   unless the learner asks.
2. **Never write or rewrite a passage.** The text comes only from the passage library, and the coach computes breath
   marks and linking chains from it. Never paraphrase, shorten or "improve" a passage.
3. **Run it detached.** Always use `--detach`, then check `fde-coach legato status`.
4. **Record one take a day.** If today is already recorded, say so. Record again only if they want another take
   (`fde-coach legato session --force --detach`).
5. **Unslop before presenting.** Run the pass in `fde-impromptu-coach/references/unslop.md` on any text you write for
   the learner before you show it. Scan for each numbered pattern, rewrite the violations, and keep the meaning and
   tone. Passage text is exempt. Never open the hidden deck to run the pass.
