# Troubleshooting

Start with `fde-coach doctor`. Add `--warmup` to show the macOS permission prompts again. The logs are in
`~/FDE-Impromptu/logs/`. `fde_coach.log` has every command, `daily.err.log` and `reminder.err.log` have the launchd
output, and `background.log` has detached sessions and uploads.

If today's streak is at risk, protect it first. Record any way you can, with QuickTime (**File > New Movie Recording**)
or your phone, and run `fde-coach complete --video PATH` or `fde-coach complete --no-video`. Fix the cause afterwards.

## Install, schedule and permissions

| Symptom | Likely cause | Fix |
|---|---|---|
| `/legato`, `/impromptu`, `/pronunciation`, `/stage`, `/case` or `/fde-learn` is "unknown", or Copilot or Claude does not recognise a practice | The skills are not linked in `~/.copilot/skills/<name>/SKILL.md` or `~/.claude/skills/<name>/SKILL.md`. The folder was copied, or the repo was cloned *inside* a skills folder, which is one level too deep. | `fde-coach doctor` shows the *GitHub Copilot skills* and *Claude Code skills* lines. From your clone, run `bash fde-impromptu-coach/link_skills.sh`, check it with `--check`, then reload the VS Code window or start a new session. If the clone is inside a skills folder, move it (for example to `~/Code/fde-impromptu-coach`) and run `install.sh` again. |
| Nothing happened at 05:30 | The Mac was asleep or off. | The 15-minute agent prepares everything when the Mac wakes. To have it ready on time, run `sudo pmset repeat wakeorpoweron MTWRFSU 05:25:00`. |
| Nothing happened at 05:45 | The pronunciation agent is not loaded. | Run `fde-coach install-agents`, which installs every agent again. Check `pronounce.err.log`. |
| Nothing happened at 06:00 | The legato agent is not loaded, or legato is turned off. | Run `fde-coach install-agents`. `fde-coach legato status` says if it is off, and `fde-coach config --set legato.enabled=true` turns it on. Check `legato.err.log`. |
| `doctor` shows an agent as "not loaded" | The agents were removed or failed to load. | `fde-coach install-agents` |
| No dialogs or banners appear | Focus or Do Not Disturb is on, or notifications are off for Script Editor. | In **System Settings > Notifications > Script Editor**, turn notifications on. Allow Script Editor in your Focus mode too. |
| "Python" is not allowed to control QuickTime, PowerPoint or Reminders | The Automation permission was denied. | In **System Settings > Privacy & Security > Automation**, turn on the switches under Python, and under Terminal if you start from Terminal or Claude Code. Then run `fde-coach doctor --warmup`. |
| The coach broke after a Homebrew Python upgrade | The virtual environment points at a Python that is gone. | Run `install.sh` again. Your history is kept. |
| A launchd agent keeps running after an uninstall | An old `uninstall.sh` did not know that agent. | Run `launchctl bootout gui/$(id -u)/com.fdecoach.pronounce`, with the agent's own label. The current script removes every agent. |
| You want to start again from nothing | | Run `bash uninstall.sh --purge`, then `install.sh`. |

## Recording and slides

| Symptom | Likely cause | Fix |
|---|---|---|
| The video is black or has no sound | QuickTime has no camera or microphone access, or the wrong input is selected. | In **Privacy & Security**, allow QuickTime Player under **Camera** and **Microphone**. In QuickTime, the menu next to the record button picks the camera and the microphone, and QuickTime remembers the choice. |
| Guided mode appeared and asks you to press record | The QuickTime automation failed. | Follow the dialog, then fix the Automation permission. |
| "Automatic saving didn't work" | QuickTime refused the scripted save. | Press ⌘S in QuickTime and save into `~/Movies/FDE-Impromptu`. The coach finishes by itself when the file appears. |
| The slides do not advance | "Use Timings" is off, or you clicked during the show. | The deck turns on Use Timings. In PowerPoint, check **Slide Show > Use Timings**. Do not click during the show. |
| The timer bar does not move | The deck is open in an app that ignores the animation. | Use Microsoft PowerPoint. Keynote and Google Slides ignore these timings. |
| A deck file was deleted | | Any command that needs it, such as `fde-coach open`, rebuilds it from the saved questions. |
| A pronunciation or legato recording does not start | QuickTime Player cannot use the microphone, or macOS blocks the automation. | Run `fde-coach doctor --warmup`. In QuickTime Player, choose **File > New Audio Recording**, select your microphone next to the record button and check the input meter. Then try again. The coach has no FFmpeg fallback. |
| Pronunciation or legato audio did not save by itself | QuickTime Player could not save the file. | Look for the recording in QuickTime Player and save it before you try again. Automatic recordings go into the practice's subfolder under `~/Movies/FDE-Impromptu/`. |
| A pronunciation or legato video was skipped | FFmpeg is not installed. | QuickTime Player keeps the `.m4a`. Run `brew install ffmpeg`, then `fde-coach pronounce upload` or `fde-coach legato upload`. The 15-minute tick also tries again. |

## State files

`~/FDE-Impromptu/state/` has one JSON file for each practice, with every session and streak. The coach reads a file up to
four times in about two seconds before it reports a problem.

| Symptom | Likely cause | Fix |
|---|---|---|
| "history.json was damaged", a streak is suddenly 0, or `doctor` names a `.corrupt` file | The file is not valid JSON, for example after an edit by hand or a power cut. The coach kept it as `history.json.corrupt-<date>-<time>` and started a new one. | With no practice running, restore `history.json` from Time Machine. Or find the mistake with `python3 -m json.tool` and the name of the `.corrupt` file, fix it in a text editor and save it as `history.json`. If you recorded a session after the problem, first copy its entry under `sessions` from the new file. Delete the `.corrupt` file at the end. |
| "Could not read .../history.json" | macOS refused every read, for example because another user owns the file after a migration. The coach has not changed the file. | Run the command again. If it fails again, look at the owner with `ls -l ~/FDE-Impromptu/state` and run `sudo chown -R $(whoami) ~/FDE-Impromptu`. |
| "config.json is not valid JSON" | You edited the settings by hand and left a mistake. Until you fix it, every command uses the default settings and no command saves over the file. | The message gives the line. Fix it in a text editor, then run `fde-coach config` to check. |

## Questions, answers and passages

| Symptom | Likely cause | Fix |
|---|---|---|
| Questions came from the "bank" | Claude Code was not available. It was not logged in, offline, over its usage limit or slow. | Run `claude` once in Terminal and log in. `fde-coach doctor` shows the path. Set `claude_path` if Claude Code is somewhere else. Until then the bank keeps the streak going. |
| Questions feel too easy or too hard | The level does not match you yet. | Click **Too easy** or **Too hard** after a session, or run `fde-coach level --up` or `fde-coach level --down`. Then run `fde-coach generate --replace` before recording. |
| There are too many or too few exec slides | `exec_mode.focus_slots` is 2 by default. Bank questions with an executive listener also become exec slides. | `fde-coach config --set exec_mode.focus_slots=N`. `exec_mode.enabled=false` turns exec slides off. |
| The answer key says "Model answer pending" | Claude Code was not available when the session finished. | You do not need to do anything. The 15-minute tick fills it in and notifies you, up to `answer_key.max_attempts` times. To try now, run `fde-coach answers --open`. `answer_key.last_error` in `fde-coach status --json` gives the reason. |
| The answer key did not open after the session | It opens after the last practice of the morning, or `answer_key.open_after_session` is `false`. | `fde-coach answers --open` |
| You do not want the "Pronunciation practice next?" or "Legato practice next?" prompts | | `fde-coach config --set pronunciation.prompt_after_fde=false` and `fde-coach config --set legato.prompt_after_pronunciation=false` |
| `fde-coach answers` refuses | Today is not recorded yet, and model answers would spoil the surprise. | Record first. To see them anyway, add `--reveal`. |
| The pronunciation words never change | Every word retired after 4 easy answers in a row. | `fde-coach pronounce words --add WORD` puts a new word into the schedule at once. |
| Pronunciation warm-up words have no respellings | A due word has no coach notes yet, and Claude Code was not available. | The practice still works. The coach adds the notes the next time Claude Code answers. `fde-coach doctor` shows the Claude CLI. |
| You want the AI-written work paragraphs | | `fde-coach config --set pronunciation.paragraph_source=claude` |
| The same few passages keep coming | A `themes` filter is narrow, or you have read every passage once. | `fde-coach config --set 'legato.themes=[]'`, and the same key under `pronunciation`. Add books with `fde-coach library import-gutenberg N`. |
| `library import-gutenberg` fails | The Mac is offline, the ebook number is wrong, or the book has no plain-text edition. | Check gutenberg.org/ebooks/N. Or download the .txt yourself and run `fde-coach library import-file PATH --author A --title T`. |
| An imported book added 0 passages | Its paragraphs are mostly dialogue, verse or very long. | Try `--max 40` or another book. Prose with paragraphs of 50 to 130 words works best. |
| You want to check that a built-in passage is unchanged | | `python3 scripts/tools/build_passage_library.py verify` downloads the editions again and compares every passage. |

## YouTube and Google Calendar

| Symptom | Likely cause | Fix |
|---|---|---|
| YouTube says "authorization expired" every week | The Google OAuth app is still in **Testing**. | In **Google Auth Platform > Audience**, choose **Publish app** so it is in production. Then run `fde-coach youtube-auth`. |
| "Connect YouTube once" | YouTube is not authorized yet. | Follow *Google set-up* in the README, then run `fde-coach youtube-auth`. |
| YouTube returns a quota error or a 403 | The daily API quota is used up, or the account has no channel. | Failed uploads try again by themselves up to 12 times. Check that the account has a YouTube channel. `fde-coach upload` tries now. |
| The upload status is "missing" | The video file was moved or deleted. | Put it back at the recorded path, or upload it by hand. |
| A YouTube playlist never fills | No playlist id is set. | Set `youtube.pronunciation_playlist_id`, `youtube.legato_playlist_id`, `youtube.stage_playlist_id` or `youtube.case_playlist_id`. |
| No Google Calendar alert came on a missed day | The calendar is not connected, the Calendar API is off, or the device blocks notifications. | Run `fde-coach doctor`. Enable **Google Calendar API** in the Cloud project and run `fde-coach calendar-auth`. Turn on notifications in the Google Calendar app, or in calendar.google.com under **Settings > Notification settings**. |
| A calendar alert came although you recorded | You recorded on another machine, or the Mac was offline when you recorded. | `fde-coach calendar-sync`. It also runs every 15 minutes and deletes the event once the Mac is online. |
| Google Calendar says "authorization expired" | The OAuth app is in Testing, or its access was removed. | Publish the app so it is in production, then run `fde-coach calendar-auth`. |
| "FDE practice not recorded yet" events are left over | The tool was removed without its uninstaller. | `fde-coach calendar-sync --clear`, or delete them in Google Calendar. |

## Running the tests

From your clone, `make test` runs the whole suite once and keeps the full output in `.test-output.log`. Without make, run
this in the `fde-impromptu-coach/` folder:

```bash
~/FDE-Impromptu/venv/bin/python -m unittest discover -s scripts/tests -v
```

The suite simulates macOS (`FDE_COACH_DRYRUN=1`), uses a temporary data folder and a fake Claude CLI, and never records,
uploads or changes your schedule. A clean run ends in `OK`. The tests that draw video frames skip when the Apple Symbols
font is missing, as it is off macOS.

## Environment variables for testing and debugging

`make sandbox ARGS='stage status --json'` in your clone sets the test variables and runs one command in a temporary home.

| Variable | Effect |
|---|---|
| `FDE_COACH_HOME` | Uses another data folder |
| `FDE_COACH_DRYRUN=1` | Simulates every macOS action, with no dialogs, recording or upload |
| `FDE_COACH_DRYRUN_ANSWERS='Start now,Later'` | Answers the next dialogs in this order, in a dry run |
| `FDE_COACH_NOW=2026-10-01T07:31:00` | Uses this time instead of the clock, for testing reminders |
| `FDE_COACH_TODAY=2026-10-01` | Uses this day. It replaces the date in `FDE_COACH_NOW` |
| `FDE_COACH_RECORDINGS` | Uses another recordings folder |
| `FDE_COACH_AGENTS_DIR` | Writes the launchd agents to another folder than `~/Library/LaunchAgents` |
| `FDE_COACH_NO_CLAUDE_DISCOVERY=1` | Uses only `claude_path` from the settings and never looks for the real `claude` |
| `FDE_COACH_NO_TOOL_DISCOVERY=1` | Never looks for a transcriber on the Mac |
| `FDE_COACH_SKIP_NETWORK_WAIT=1` | Calls Claude without waiting for the network |
