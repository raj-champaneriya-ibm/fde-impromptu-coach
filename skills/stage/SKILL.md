---
name: stage
description: Weekend Stage practice from FDE Impromptu Coach. The learner studies one famous TED talk per weekend off camera (ten talks, ten subjects, easiest to hardest), then records three takes. Take A mirrors the speaker, Take B uses the same delivery move on the learner's own FDE material, and Take C adds a twist. Use when the user types /stage or asks for weekend practice, TED talk practice, practising a famous speech, speech delivery, shadowing a speaker, this weekend's talk or its segment, or their weekend streak, status or history. Runs the fde-coach CLI on macOS. Impromptu, pronunciation and legato have their own skills.
argument-hint: "[start | prep | status | history | segment <M:SS> <M:SS> | talks | upload]"
compatibility: macOS with FDE Impromptu Coach installed (the fde-coach CLI), a camera, and a browser for TED's player.
---

# Weekend Stage (one TED talk a weekend, on camera)

This practice runs once a week. On Saturday at 08:00 the coach builds the deck and opens a prep page. Sunday at 08:00
catches a missed Saturday. The streak counts weekends.

1. **Study for about 25 minutes, off camera.** The prep page embeds TED's own player and names the segment. The learner
   watches the segment three times: once as it is, once muted to see the body, and once with eyes closed to hear the
   voice. They write a beat sheet with 5 to 7 keywords, `/` for a pause and CAPS for stress. Then they speak along with
   the segment twice, wearing headphones.
2. **Record three takes in about 10 minutes.** QuickTime records while the slides run. Take A mirrors the speaker. Take
   B uses the same move on the learner's own material, for the listener on the slide. Take C adds a twist that they see
   only on its slide. The recording stops and saves by itself, and the video uploads as private.

`fde-coach stage talks` lists the curriculum: Cutts, Okamoto, Treasure, Sinek, Pink, Rosling, Robinson, Brown, Adichie,
Stevenson. Use the command and do not open `fde-impromptu-coach/assets/talks.json`, because that file has every Take C
twist. The design note is `fde-impromptu-coach/references/stage_design.md`.

The CLI is `~/FDE-Impromptu/bin/fde-coach`, written `fde-coach` in this file. If it does not exist, the coach is not
installed. Point the learner to *Install* in the `fde-impromptu-coach` skill and stop. Paths written as
`fde-impromptu-coach/...` are in the repo clone. The installed copy has the same files at `~/FDE-Impromptu/src/...`, so
this skill works from any workspace.

## What to run

Take the arguments from the words after the slash command, or from `$ARGUMENTS` if it was filled in. If there are none,
or the agent loaded this skill from the conversation, use the learner's own words. Run the first row that fits.

| Arguments or words | Run | Tell the learner |
|---|---|---|
| empty, `start`, "record my weekend talk" | `fde-coach stage session --detach` | It records three takes on camera in about 10 minutes and saves by itself. If they have not studied this weekend's talk yet, offer `fde-coach stage prep` first. Check `fde-coach stage status` afterwards. |
| `prep`, "this weekend's talk", "what am I practising?" | `fde-coach stage prep` | The talk, the segment and the page that opened. Do not mention Take C's twist. |
| `segment 2:05 5:10`, "the segment starts at 2:05" | `fde-coach stage segment --start <M:SS> --end <M:SS>` | The times now show on the prep page and the Take A slide. |
| `status`, `streak`, "is my weekend done?" | `fde-coach stage status` | |
| `history` | `fde-coach stage history` | |
| `talks`, "which talks are coming?" | `fde-coach stage talks` | |
| "a different talk this weekend" | `fde-coach stage talks`, then `fde-coach stage generate --replace --talk <id>` before recording | |
| "move it to Sunday 9:00" | `fde-coach config --set stage.time=09:00` and `fde-coach config --set 'stage.days=["Sun"]'` | The schedule is reinstalled. |
| `upload`, "the upload didn't happen" | `fde-coach stage upload` | |
| anything else | the table in the `fde-impromptu-coach` skill | |

## Rules

1. **Study before recording.** The takes practise a move that the learner finds in the study. If they start without the
   prep, ask once whether they have done it.
2. **Keep the twist hidden.** Take C's twist stays off the prep page and out of the chat until the weekend is recorded.
   Do not read the deck or the state file to find it.
3. **Links, not text.** TED talks are CC BY-NC-ND 4.0. Never paste, summarise or rewrite a transcript, never download
   TED video or audio, and never put TED's words into a deck, a note or an upload. Point to ted.com instead. Coach
   notes describe pace, pauses, emphasis and gesture. They never quote the talk.
4. **The learner writes the beat sheet.** If they ask for help with it, ask what the beats are and tighten their own
   keywords. Never supply the speaker's lines.
5. **Run it detached.** Always use `--detach`, then check `fde-coach stage status`.
6. **Record once a weekend.** If this weekend is recorded, say so. Record again only if they want another take
   (`fde-coach stage session --force --detach`).
7. **Videos stay private.** The upload is the learner's own camera recording with a TED credit line.
8. **Unslop before presenting.** Run the pass in `fde-impromptu-coach/references/unslop.md` on any text you write for
   the learner before you show it. Scan for each numbered pattern, rewrite the violations, and keep the meaning and
   tone. TED titles and credit lines are exempt. Never open Take C's twist to run the pass.
