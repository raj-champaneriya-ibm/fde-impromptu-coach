# FDE Impromptu Coach: the full guide

This guide covers installing, connecting Google, using and uninstalling the coach. The
[repo README](../README.md) introduces the practices.

The impromptu practice takes five minutes a day, on camera. You answer five questions you have never seen, and each is
a little harder than the last. It trains the communication and leadership side of the **Forward Deployed Engineer**
role.

Every morning at **05:30** your Mac does three things:

1. It writes five new questions with Claude Code. It checks each one against every question you have answered, and the
   difficulty rises with practice. Without Claude Code it uses a bank of 253 questions.
2. It builds a plain blue deck in Calibri. A 10-second intro comes first, then one question per slide with a 60-second
   progress bar. The slides advance by themselves.
3. It opens the deck and asks **Start now**, **Snooze** or **Later**. PowerPoint opens with its thumbnails collapsed,
   so you do not see the questions early.

When you start, QuickTime records your camera and the slides run by themselves. Everything stops after about 5½
minutes. The video is saved to `~/Movies/FDE-Impromptu/` and uploaded to YouTube as a **private** video. Its
description has the questions and chapter marks, and its thumbnail is a title card. Your streak goes up.

If you miss it, the Mac reminds you at 06:30, 07:30, 09:00, 12:30, 17:30, 19:30, 21:00 and 22:00. **Google Calendar**
alerts you too, at 07:30, 12:30, 18:00 and 21:30, on your phone, in your browser and by email. The calendar alerts
come only on days you have not recorded, and they arrive even when the Mac is closed.

Two short audio practices follow, **pronunciation** at 05:45 and **legato** at 06:00. Both read paragraphs from free
public-domain books. **Case Drill** runs on weekdays at 06:30 and **Weekend Stage** on Saturday at 08:00. Each
practice has its own streak.

## 1. Install (about 3 minutes)

You need:

- **macOS 12 or later and Python 3.9 or later.** Apple's command line tools include Python
  (`xcode-select --install`).
- **GitHub Copilot or Claude Code** for the skills. The coach also uses the Claude Code CLI, logged in, to write new
  questions, cases and model answers. Without it the coach uses its built-in banks.
- **Microsoft PowerPoint** for a slide show that starts and stops by itself. Keynote can open the deck instead. See
  *Using Keynote* below.
- **A camera and a microphone.** MacBooks have both. On a Mac mini or another desktop, plug in a USB webcam with a
  microphone, such as a Logitech Brio 100, and select it once in QuickTime (**File > New Movie Recording**, then the
  menu next to the record button). If you have no camera, set `recording.mode=none` (section 3).

Clone the whole repo outside `~/.copilot/skills`, `~/.claude/skills`, Documents, Desktop and Downloads. Then run the
installer from the clone:

```bash
git clone https://github.com/rajchampaneriya/fde-impromptu-coach ~/Code/fde-impromptu-coach
bash ~/Code/fde-impromptu-coach/fde-impromptu-coach/install.sh
```

You can also [install from a release](#install-from-a-release), without a clone.

Add `--time 06:00` to use another time for the impromptu practice.

The installer does the following:

- It creates `~/FDE-Impromptu/` for your history, decks, logs and settings, with a Python virtual environment inside.
- It writes the launcher `~/FDE-Impromptu/bin/fde-coach` and links it to `~/.local/bin/fde-coach`.
- It installs a launchd agent for each practice: impromptu at 05:30, pronunciation at 05:45, FDE Learn at 05:50, legato
  at 06:00, Case Drill at 06:30 and Weekend Stage at 08:00. One more agent runs every 15 minutes for reminders.
  `fde-coach doctor` shows if each agent is loaded.
- It copies the scripts and assets to `~/FDE-Impromptu/src`, and the schedule runs from that copy. macOS blocks
  background jobs from reading protected folders such as Downloads and Documents.
- It links every skill into `~/.copilot/skills` and `~/.claude/skills` with `link_skills.sh`. Then `/impromptu`,
  `/pronunciation`, `/legato`, `/stage`, `/case` and `/fde-learn` work in every GitHub Copilot and Claude Code session.

Both agents look only at `<skills-dir>/<name>/SKILL.md`. A repo cloned *into* `~/.copilot/skills` or
`~/.claude/skills` is one level too deep, and they cannot see it. To check the links:

```bash
bash ~/Code/fde-impromptu-coach/fde-impromptu-coach/link_skills.sh --check
```

A zip of only this folder, unzipped into `~/.claude/skills/`, still installs the coach and this skill. It does not
include the one-practice skills or `fde-learn`.

**Run `install.sh` again after every update.** Until you do, the schedule runs the old copy in `~/FDE-Impromptu/src`.
Your history, settings and sign-ins are kept.

### Install from a release

A clone of `main` has the newest changes. A release is a version that passed every test. Choose one on the
[releases page](https://github.com/rajchampaneriya/fde-impromptu-coach/releases) and put its number in the first
line:

```bash
VERSION=10.0.0
mkdir -p ~/Code && cd ~/Code
curl -fLO "https://github.com/rajchampaneriya/fde-impromptu-coach/releases/download/v$VERSION/fde-impromptu-coach-$VERSION.tar.gz"
curl -fLO "https://github.com/rajchampaneriya/fde-impromptu-coach/releases/download/v$VERSION/SHA256SUMS"
shasum -a 256 -c SHA256SUMS &&
  tar -xzf "fde-impromptu-coach-$VERSION.tar.gz" &&
  bash "fde-impromptu-coach-$VERSION/fde-impromptu-coach/install.sh"
```

Keep the unpacked folder, because the skill links point into it. To update, run the same commands with the new number.
The installer moves the links to the new folder, and then you can delete the old one.

GitHub Packages has the same two files. [ORAS](https://oras.land/docs/installation) downloads them in place of the two
`curl` commands:

```bash
oras pull "ghcr.io/rajchampaneriya/fde-impromptu-coach:$VERSION"
```

### Approve the permission prompts

After the install, macOS asks for each permission once. Click **OK** or **Allow** on every prompt:

| Prompt | What it is for |
|---|---|
| "Python" wants to control "QuickTime Player", your presentation app or "Reminders" | The coach starts the recording and the slide show, and adds the reminder. |
| QuickTime Player would like to access the camera or the microphone | QuickTime records the video. A 3-second preview opens as the check. |
| Script Editor notifications | macOS shows the coach's reminder banners under "Script Editor". |

If you missed one, run `fde-coach doctor --warmup` to show the prompts again. You can also turn them on in **System
Settings > Privacy & Security** under **Automation**, **Camera** and **Microphone**, and in **System Settings >
Notifications > Script Editor**.

Check the result:

```bash
~/FDE-Impromptu/bin/fde-coach doctor
```

To try a session, double-click **`~/FDE-Impromptu/Start Practice.command`**.

## 2. Google set-up for YouTube and Calendar (once)

YouTube uploads and Google Calendar alerts use your own free Google Cloud project. Your videos and events go straight
from your Mac to your account. YouTube keeps uploads from a new, unverified API project private, which is what this
tool needs.

Steps 1 to 9 take about 15 minutes and leave the app in **Testing**, where Google ends your sign-in every 7 days. Step
10 moves the app to **In production** and stops that. It needs a small website and a Google branding review that can
take a few days.

1. Check that your Google account has a YouTube channel. If not, create one on youtube.com. For the custom thumbnail,
   also verify the channel with a phone number at youtube.com/verify. Without that the upload still works, and YouTube
   picks a thumbnail.
2. Open <https://console.cloud.google.com/> and create a project.
3. Go to **APIs & Services > Library**. Search for **YouTube Data API v3** and click **Enable**. Then search for
   **Google Calendar API** and click **Enable**.
4. Open **Google Auth Platform** and click **Get started**. Older consoles call this page "OAuth consent screen".
   Choose the audience **External** and enter your email as the support and contact email. Choose an **app name that
   identifies you**, for example "RajC FDE Impromptu Coach". Google rejects generic names such as "fde-coach" in step
   10, and the name must match your home page exactly.
5. Go to **Audience > Test users > Add users**, enter your Gmail address and click **Save**.
6. Go to **Clients > Create client**, choose the application type **Desktop app** and click **Create**. Click
   **Download JSON** right away, because Google may not show the secret again.
7. Save that file as `~/FDE-Impromptu/secrets/client_secret.json`:
   ```bash
   mv ~/Downloads/client_secret_*.json ~/FDE-Impromptu/secrets/client_secret.json
   chmod 600 ~/FDE-Impromptu/secrets/client_secret.json
   ```
8. Run `~/FDE-Impromptu/bin/fde-coach youtube-auth`. A browser opens. Choose the account with your channel. Google warns
   that it "hasn't verified this app", because it is your own project. Click **Continue**, which may be under
   **Advanced**. If checkboxes appear, tick **both** YouTube permissions. One uploads the videos. The other sets
   thumbnails, and for FDE Learn it sets the title and description of the videos you upload yourself. It never changes
   their privacy.
9. Run `~/FDE-Impromptu/bin/fde-coach calendar-auth` and approve it the same way, with the Google account whose calendar
   you use. This permission lets the tool add and delete its own events only.
10. **Publish the app (recommended).** Google asks for branding details first:
    - Host three public pages on a domain you own. GitHub Pages works. The home page shows the exact app name and
      describes the tool. The privacy policy lists both YouTube permissions and the Calendar permission. The third page
      has the terms of service. Link the privacy policy from the home page.
    - Under **Branding**, enter the three URLs and add your domain under **Authorized domains**. Do not upload a logo.
    - Verify the domain in **Google Search Console** with the same Google account. Choose **Add property > Domain**, pick
      "Any DNS provider" and add the TXT record at your DNS provider.
    - Request branding verification. When Google approves it, go to **Audience > Publish app** so the status reads **In
      production**. Do not submit the app for verification.
    - Run `youtube-auth` and `calendar-auth` again. Sign-ins made in Testing still expire after 7 days.

    If you skip step 10, everything works, but you must run `youtube-auth` and `calendar-auth` every 7 days. Recordings
    queue up in the meantime and upload when you sign in again.

The coach uploads any recordings you made before connecting. It never makes a video public. **If an update adds a new
Google permission, run the matching `-auth` command again.**

### How the missed-practice alerts work

Every day has a red "FDE practice not recorded yet" event at 21:30 in your Google Calendar. It has alerts at 07:30,
12:30, 18:00 and 21:30, and an email at 12:30. Recording deletes that day's event, so you see no alert on a day you
practise. The events for the next two days are always in place, so the alerts arrive when the Mac is closed or off.
The events do not block your free/busy time.

To receive them on your phone, install Google Calendar. To receive them in a browser, turn on desktop notifications in
calendar.google.com under **Settings > Notification settings**. The email goes to your Gmail either way.

You can change the times, for example:

```bash
fde-coach config --set 'google_calendar.popup_times=["08:00","13:00","20:00"]'
fde-coach config --set google_calendar.event_time=21:00
fde-coach calendar-sync
```

Google Calendar allows at most 5 alerts per event, popups and emails together, all at or before `event_time`. To turn
the alerts off and remove the upcoming events, run `fde-coach config --set google_calendar.enabled=false`.

## 3. Using it

| What you want | What to do |
|---|---|
| Record today | Click **Start now** in the morning dialog, double-click `Start Practice.command`, or tell GitHub Copilot or Claude Code "start my FDE practice". |
| See your streak | `fde-coach status` |
| Review past questions | `fde-coach history`. Today's questions stay hidden until you have recorded. |
| Make questions harder or easier | Click **Too easy** or **Too hard** after a session, or run `fde-coach level --up` or `fde-coach level --down`. |
| See how you should have answered | `fde-coach answers --open`, after recording. The page also opens by itself after the last practice of the morning. |
| Revise every one-breath line | `fde-coach answers --index --open` |
| Get more or fewer exec slides | `fde-coach config --set exec_mode.focus_slots=3`. The default is 2, and `exec_mode.enabled=false` turns exec slides off. |
| Practise persuading like Cliff Ennico | `fde-coach config --set ennico_mode.enabled=true` for one Ennico slot a day. `ennico_mode.enabled=false` turns it off. |
| Choose today's topic | Ask GitHub Copilot or Claude Code to "make today's FDE questions about a hospital rollout", or run `fde-coach generate --replace --brief "hospital rollout"`. |
| Tell the coach about yourself | `fde-coach config --set 'learner_context=Backend engineer moving into FDE roles at AI companies; I ramble when challenged'` |
| Change the time | `fde-coach config --set daily_time=06:15` |
| Change the reminder times | `fde-coach config --set 'reminders.times=["07:00","12:30","20:00","22:00"]'` |
| Practise on a Mac with no camera | `fde-coach config --set recording.mode=none`. The slides run and the day counts, with no video and no upload. `recording.mode=auto` brings video back. |
| Count a session you recorded some other way | `fde-coach complete --video ~/path/to/video.mov` |
| Save disk space | `fde-coach config --set keep_recordings_days=14` deletes local impromptu videos older than 14 days that are already on YouTube. |
| Check today's calendar alert | `fde-coach status`. "Armed" means it will alert you until you record. |
| Practise legato now | `fde-coach legato session`, or tell GitHub Copilot or Claude Code "start legato". |
| Read a particular book today | `fde-coach library list`, then `fde-coach legato generate --replace --passage ID` |
| Add passages from a free book | `fde-coach library import-gutenberg 2680`, with the number from gutenberg.org/ebooks/N |
| Fix a problem | `fde-coach doctor`, then `references/troubleshooting.md` |

During a session, look at the camera and not at the slide. Each slide shows the competency, the difficulty as dots,
**who you are talking to and what they care about**, and the question. Some slides add a **constraint**, such as "No
jargon: your listener is non-technical." The bar fills over 60 seconds, and a **Wrap up** cue appears at 0:45.
Pressing **Esc** ends the slide show early and stops the recording. If the recording is short, you can keep it or try
again.

**Exec slides** have an executive or an account leader as the listener. There are two a day by default. You get a
25-second **headline window** with the shape on screen (*Headline, So what, What I need, Offer detail*) and an **Offer,
then stop** cue at 0:20. Then the listener replies on the next slide. After *"Thanks, that's all I needed."* you say
"great" and stay silent for 10 seconds. You have 20 seconds to answer *"What's the biggest risk?"* and 15 seconds to
answer *"What do you need from me?"*.

**Ennico slides** train persuasion without pressure. They are off until you turn on `ennico_mode`, which adds one a
day. The listener can say no but is not an executive, such as a shift lead, a procurement manager or a peer team's tech
lead. The shape on screen is *Ask, Fear or passion, Fix, After, Verdict*, and the cue at 0:45 reads **Land the
verdict**. Open with a question about their world. Name the fear or passion you can fix. Show the fix and the better
day after it. End on one short line. The answer key adds the Ennico answer to that card and six checks for scoring
your take, 0 to 2 each (`references/ennico_design.md`).

The **exec answer key** opens in your browser when your practices are done. For every question it shows the one-breath
headline, a 25-second answer with each sentence tagged by its move, the detail to hold back and offer if asked, and the
trap. Press **Say it back** on a card to blur the answer and run a 25-second bar while you say it in your own words.
Then compare. Offline, the page opens with an empty shape to fill in, and the model answers arrive later by themselves.
The speaker notes of each slide list what a strong answer does and a five-point checklist for reviewing your video.

### Pronunciation (the pen method)

This practice runs at **05:45**. A 7-slide deck trains the words you find hard to pronounce. You warm up on words with
respellings, then read today's passage three times. The first reading is normal. For the second you hold a pen
horizontally between your teeth and over-articulate. The third is without the pen, slow and clear. Then you say the
words again. The passage is a verbatim paragraph from a public-domain book, credited on the slides and in the video
description. QuickTime Player records the audio and saves the `.m4a` in `~/Movies/FDE-Impromptu/pronunciation/`. FFmpeg
then combines the slides and your voice into an MP4 for a private YouTube upload.

Pronunciation and legato use the microphone selected in QuickTime Player. To change it, choose **File > New Audio
Recording** and use the menu next to the record button. Neither practice records through FFmpeg if QuickTime Player
fails.

| What you want | What to do |
|---|---|
| Start it now | `fde-coach pronounce session --detach`, or tell GitHub Copilot or Claude Code "start pronunciation practice" |
| Add or remove a hard word | `fde-coach pronounce words --add entrepreneur` or `fde-coach pronounce words --remove WORD` |
| See the streak and due words | `fde-coach pronounce status` |
| Review past sessions | `fde-coach pronounce history` |
| Change the time | `fde-coach config --set pronunciation.daily_time=06:00` |

Words are scheduled like flashcards. A word you mark **hard** after the session comes back tomorrow. Each easy answer
doubles the gap (1, 2, 4, then 8 days), and a word retires after four easy answers in a row. Each day's passage
contains your due words where possible. Up to three due words lead the warm-up list, then the passage's own hard words
fill it to six. Each word has a respelling and a tip. The coach asks Claude Code only to mark up words that
have no notes yet (`references/pronunciation_annotation.md`). Claude never writes or edits the text, and the practice
works without it.

The original AI-written work paragraphs are still available. `fde-coach config --set
pronunciation.paragraph_source=claude` brings them back, with a bank of 51 paragraphs for offline days
(`references/pronunciation_design.md`).

Without FFmpeg, QuickTime Player still saves the audio. To build and upload the video, run `brew install ffmpeg`, then
`fde-coach pronounce upload`.

### Legato (smooth, connected speech)

This practice runs at **06:00**. It is audio only and takes about 5 minutes. Pronunciation offers it when it ends. The
deck has 8 slides, and the middle six are the practice:

1. **Breath and hum, 30 seconds.** Take a low breath, hum for 8 counts, open into "mah" and glide on one breath.
2. **Linking drill, 45 seconds.** Practise joins taken from today's passage. "Turn it off" becomes *tur-ni-toff*. Say
   each one twice, slowly and then at speed.
3. **Read 1, phrase map, 60 seconds.** The passage has `/` where you breathe, `//` at sentence ends, and the joined
   words underlined.
4. **Read 2, intone, 60 seconds.** Chant the same text on one note, so you can hear every gap.
5. **Read 3, speak it, 60 seconds.** Read the clean text in a natural voice.
6. **Respond, 45 seconds.** Answer the author without preparation. One prompt is "Agree or disagree with
   the author. One reason, one example." Another is "Retell the passage to a colleague who has not read it."

After the session, click **Choppy**, **Mostly smooth** or **Smooth**. Your *flow level* runs from 1 to 3, and higher
levels have longer sentences. *Choppy* steps it down and *Smooth* steps it up. Seven calm sessions at a level also step
it up. An optional list then lets you flag the passage as too easy, too hard, read recently or not useful. Both
practices share one reading history, so a passage you read in pronunciation will not appear in legato a few days later.
The coach computes the breath marks and joins from the book's own text and never changes the words.

| What you want | What to do |
|---|---|
| Start it now | `fde-coach legato session --detach` |
| See the streak and today's passage | `fde-coach legato status` |
| See past sessions with their passages | `fde-coach legato history` |
| Read only certain themes | `fde-coach config --set 'legato.themes=["speaking","india"]'` |
| Change the time | `fde-coach config --set legato.daily_time=06:15` |
| Turn it off | `fde-coach config --set legato.enabled=false` |

`references/legato_design.md` has more detail.

### Case Drill and Weekend Stage

The [repo README](../README.md) explains both practices and lists their main commands.
`references/case_design.md` and `references/stage_design.md` have the full designs and every setting.

### Reading passages from real books

The library has 224 passages from 155 public-domain works by 108 writers. They include *The Art of Public Speaking* by
Carnegie and Esenwein on pause, breath and fluency; Washington, Franklin, Douglass, Lincoln and Gandhi on learning to
speak; Tagore's *Gitanjali*, stories and letters; five chapters of the *Kural*; Marcus Aurelius, Epictetus, Thoreau and
William James; Darwin and Muir on nature; and stories by Dickens, Austen, Twain, Tolstoy, Cather and Woolf. Each passage
is verbatim from a free Standard Ebooks or Project Gutenberg edition, and the closing slide shows the link.
`fde-coach library list` lists them. `fde-coach library show ID` prints one with its hard words, focus sounds and
intonation.

Two reads a day take 112 days to go through the library, so a daily learner meets the first repeat on day 113. Every
passage suits pronunciation. Legato leaves out the 11 whose words link too rarely.

You can add any free book. `fde-coach library import-gutenberg NUMBER` keeps up to 20 readable paragraphs from across
the book. `fde-coach library import-file PATH --author A --title T` takes any text you have the right to use.
`references/passage_sources.md` covers the policy, the licences and how to verify the built-in passages again.

### Using Keynote

`fde-coach config --set presentation_app=Keynote` makes the coach open the deck in Keynote. The coach can start and stop
the slide show by script only in PowerPoint. With Keynote, start the show yourself when the deck opens (**Play > Play
Slideshow**). The recording still stops by itself after the session length. The coach also cannot collapse Keynote's
slide navigator, so do not look at it before you start.

### How difficulty grows

There are 5 levels and you start at 2. Every 6 recorded sessions add a level. The five questions of a day sit at L, L,
L+1, L+1 and L+2, where L is your level. Constraint twists start at level 3, and the framework hints disappear after
level 2. Twelve competencies rotate, with the least practised first: executive communication, technical translation,
discovery, saying no, incidents and bad news, influence without authority, prioritization, ownership, trust and ethics,
leadership, commercial conversations, and ambiguity.

## 4. Optional: wake the Mac for 05:30

If the Mac is asleep at 05:30, the coach prepares the practice when it wakes, and you lose nothing. To have it ready on
time, schedule a wake. This needs an admin account. A MacBook wakes most reliably when it is plugged in with the lid
open.

```bash
sudo pmset repeat wakeorpoweron MTWRFSU 05:25:00
```

Undo it with `sudo pmset repeat cancel`.

## 5. Google Slides

The deck uses only plain shapes, text and speaker notes, so Google Slides imports it without changes (**File > Import
slides**, or open the .pptx from Drive). Google Slides ignores PowerPoint's timings for each slide. Use **Slideshow >
Auto-play > Every minute** there. Only PowerPoint on the Mac runs the full timing.

## 6. Privacy and where things live

| What | Where |
|---|---|
| Settings | `~/FDE-Impromptu/config.json` |
| Impromptu questions and streak | `~/FDE-Impromptu/state/history.json` |
| Other practices' history | `~/FDE-Impromptu/state/` (`pronunciation.json`, `legato.json`, `stage.json`, `case.json`) |
| Passages you imported | `~/FDE-Impromptu/library/passages.json` |
| Decks and thumbnails | `~/FDE-Impromptu/decks/` |
| Exec answer keys | `~/FDE-Impromptu/answers/`, where `index.html` lists every one-breath line |
| Case cards, transcripts and scorecards | `~/FDE-Impromptu/case/` |
| Scripts the schedule runs | `~/FDE-Impromptu/src/`, refreshed by `install.sh` |
| Videos | `~/Movies/FDE-Impromptu/`, with a subfolder for every other practice |
| Logs | `~/FDE-Impromptu/logs/` |
| YouTube and Calendar sign-in | `~/FDE-Impromptu/secrets/`, readable only by you |

Four things leave your Mac:

- **Prompts to Claude through your Claude Code login.** They ask for questions, answer keys, cases, scorecards and word
  notes. If you set `learner_context`, the prompts for questions, answer keys, cases and scorecards include it. The Case
  Drill scorecard prompt also includes the transcript of your recording and your positioning line. Both Case Drill
  prompts leave out the names in `case.private_names`. On a Friday that transcript is your own story. The prompts never
  include the Friday story brief or your audio.
- **Private videos** to your own YouTube channel.
- **Calendar events** to your own Google Calendar.
- **FDE Learn topics** to your public GitHub repo, once you set up that track.

`fde-coach library import-gutenberg` downloads a book from gutenberg.org and sends nothing there.

## 7. Uninstall

Run the script from your clone. It removes the schedule, the launcher, the skill links and the upcoming calendar
alerts, and it keeps your history and videos.

```bash
bash ~/Code/fde-impromptu-coach/fde-impromptu-coach/uninstall.sh          # keeps ~/FDE-Impromptu
bash ~/Code/fde-impromptu-coach/fde-impromptu-coach/uninstall.sh --purge  # also deletes ~/FDE-Impromptu
```

The uninstaller never deletes videos in `~/Movies/FDE-Impromptu/`.
