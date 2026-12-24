---
name: impromptu
description: Impromptu speaking practice from FDE Impromptu Coach. The learner answers five surprise questions on camera, some in exec slots with a 25-second headline window, then reads the exec answer key to practise the correct response. Use when the user types /impromptu or says impromptu (also misspelt "impromptue", "impromtu"), impromptu response practice, start or record my practice, today's questions, did I practise, my streak, how should I have answered, model or exec answers, say it back, my one-breath headlines, too easy or too hard, Ennico mode or speak like Cliff Ennico. Runs the fde-coach CLI on macOS. Pronunciation and legato have their own skills.
argument-hint: "[start | status | answers | headlines | harder | easier | brief <topic> | history]"
compatibility: macOS with FDE Impromptu Coach installed (the fde-coach CLI).
---

# Impromptu practice

The learner answers five new questions on camera. Each question names its listener, and exec slots train the
headline-first answer. After recording, the exec answer key shows a model answer for every question so the learner can
practise the correct response. The umbrella skill `fde-impromptu-coach` covers set-up, settings, Google,
troubleshooting and every other command.

The CLI is `~/FDE-Impromptu/bin/fde-coach`, written `fde-coach` in this file. If it does not exist, the coach is not
installed. Point the learner to *Install* in the `fde-impromptu-coach` skill and stop. Paths written as
`fde-impromptu-coach/...` are in the repo clone. The installed copy has the same files at `~/FDE-Impromptu/src/...`, so
this skill works from any workspace.

## What to run

Take the arguments from the words after the slash command, or from `$ARGUMENTS` if it was filled in. If there are none,
or the agent loaded this skill from the conversation, use the learner's own words. Run the first row that fits.

| Arguments or words | Run | Tell the learner |
|---|---|---|
| empty, `start`, "record today", "let's practise" | `fde-coach session --detach` | QuickTime starts. A 10-second intro comes first, then five questions of 60 seconds each. An exec slide lasts 25 seconds and a reply slide follows it. The session stops and saves by itself. Check `fde-coach status` afterwards. |
| `status`, `streak`, "did I practise today?" | `fde-coach status` | Whether today is recorded, and the streak. |
| `answers`, "how should I have answered?", "model answers", "response practice" | `fde-coach answers --open` | The key's status. `pending` and `partial` fill in by themselves. Before today is recorded the command refuses, so ask them to record first. |
| `say it back`, `headlines`, "all my one-breath lines" | `fde-coach answers --index --open` | The page has every day's one-breath lines. |
| `harder`, `easier`, "too easy", "too hard" | `fde-coach level --up` or `fde-coach level --down`, then `fde-coach generate --replace` if today is not recorded | The new categories and difficulty only. |
| `brief <topic>`, "make today about healthcare" | `fde-coach generate --replace --brief "<topic>"` | The categories and difficulty only. |
| `ennico`, "Ennico mode", "speak like Cliff Ennico", "persuade without pressure" | `fde-coach config --set ennico_mode.enabled=true`, then `fde-coach generate --replace` if today is not recorded | One slot a day becomes an Ennico slot (Ask, Fear or passion, Fix, After, Verdict) for a listener who is not an executive. The answer key adds the Ennico answer and six checks (`references/ennico_design.md`). `ennico_mode.enabled=false` turns it off. |
| `history` | `fde-coach history` | |
| `open`, "show me the deck" | `fde-coach open` | The thumbnail pane stays collapsed. |
| "I recorded it on my phone" | `fde-coach complete --video <path>` or `fde-coach complete --no-video` | The day counts. |
| anything else | the table in the `fde-impromptu-coach` skill | |

When the session ends, it offers pronunciation and then legato. The answer key opens after the last one.

## Rules

1. **Keep the surprise.** Never show today's questions before today is recorded. Do not use a reveal flag, and do not
   read the deck or the JSON, unless the learner asks.
2. **Model answers come after the attempt.** Never ask `answers` to reveal early, and never write model answers into
   the chat for an unrecorded day, unless the learner asks.
3. **Run it detached.** A session takes about 5.5 minutes. Always use `--detach`, then check `fde-coach status`.
4. **Record one take a day.** If today is already recorded, say so. Record again only if they want another take
   (`fde-coach session --force --detach`).
5. **Videos stay private.** Never change `youtube.privacy_status` unless the learner asks.
6. **Unslop before presenting.** Run the pass in `fde-impromptu-coach/references/unslop.md` on any text you write for
   the learner before you show it. Scan for each numbered pattern, rewrite the violations, and keep the meaning and
   tone. Never open the hidden deck or JSON to run the pass. The prompt that generated them already carries the rules.
