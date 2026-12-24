Feature: Case Drill turns one analytics or applied-AI case a weekday into practice on camera
  Interviews for Forward Deployed Engineer, architect and AI engineer roles test how the
  learner handles follow-up questions. Every weekday the learner prepares one case off camera
  from a case card. On camera they tell it with the seven-beat story spine, answer three
  follow-ups that they first see on their slides, and ask the listener one question back.
  Each phase is harder. Phase 1 is a six-minute story with the beats on screen. Phase 2 is a
  five-minute story with an interruption. In phase 3 the case is cold, and the learner has
  two minutes on camera to prepare. Weekends never break the weekday streak. Every company is
  fictional. Friday is the learner's own story, which stays in the local config.

  Scenario: Monday's case comes from the bank when Claude is offline
    Given Claude is unreachable
    When Monday's case is generated
    Then the deck is built from the bank with a fictional financial services company
    And the follow-ups stay hidden until the day is recorded

  Scenario: Claude writes the case and a repeat falls back to the bank
    Given Claude is reachable
    When Monday's case is generated
    Then Claude wrote it with a fictional company and two sets of follow-ups
    And a case that repeats a past company, names a real one or breaks the schema falls back to the bank

  Scenario: Phase 1 tells a six-minute story with the seven beats on screen
    Given the learner is in phase 1
    When the deck is built
    Then the story runs six minutes with the seven beats scaled to the story clock, a headline mark and a wrap-up cue
    And three 75-second follow-ups and a 30-second question back follow a reset

  Scenario: The case card fits its times, milestone and metrics to the case
    Given a fashion retail case with a deadline
    When case prep runs
    Then the seven beat times add up to the story's length, and the card and the map give the same headline target
    And the card and the problem map show only the primary and guardrail metrics that fit this case
    And Execution sets the first decision-ready milestone inside the deadline and asks for honest value math

  Scenario: From phase 2 an interruption cuts into the story
    Given the learner is in phase 2
    When the deck is built
    Then an interruption slide appears 90 to 150 seconds into a five-minute story
    And the story slides show only the four cue words

  Scenario: Phase 3 is cold and alternates the C-suite and the deep dive
    Given the learner is in phase 3
    When Monday's and Tuesday's decks are built
    Then the brief appears only on a two-minute cold brief slide, never in the generate output
    And the first story runs three minutes and the next ten

  Scenario: The case card opens with the deck and hides the follow-ups
    Given today's case
    When the scheduled run fires
    Then the deck and the case card open
    And the card shows the company, the data, the constraint, the listener and the spine
    And it never shows a follow-up or the interruption

  Scenario: A draw.io problem map shows the problem without giving away the answer
    Given today's case
    When case prep runs
    Then a draw.io problem map is written beside the case card and linked from it
    And it has a white background, black ink and no visible grid
    And its boxes show the messy data, the broken state, the hard constraint, the listener and an empty Your Call
    And a map that fails the layout checks is drawn again before it is saved
    And it never shows a follow-up, the interruption or a model answer
    And in phase 3 no problem map is written until the cold case is recorded

  Scenario: The problem map fits a long fix and the week's focus
    Given a carried fix of 25 words and any of the six week focuses
    When the problem map is drawn
    Then every box holds its text

  Scenario: A weekend never breaks the weekday streak
    Given the learner recorded Monday to Friday
    When case status runs on the next Monday
    Then the current streak is 5 and nothing is broken
    And a missed weekday breaks it

  Scenario: The schedule and the alerts follow case.days
    Given the launchd agent for Case Drill
    Then it runs at 06:30 on weekdays and at 10:00 on Saturday and Sunday
    And a calendar alert is set on weekdays only
    And changing case.days reinstalls the schedule

  Scenario: Friday is your story from your local config
    Given two Friday stories in the local config
    When Friday's case is generated
    Then the card tells the first story and the follow-ups probe decisions
    And the brief is never sent to Claude and stays off YouTube
    And neither its scoring nor its Saturday redo nor later cases send the brief to Claude
    And with no stories configured the default brief is used

  Scenario: The recording uploads privately with chapters
    Given Monday's case
    When the session runs
    Then QuickTime records the camera into the case recordings folder
    And the upload is private with chapters for the story, each follow-up and the question back

  Scenario: A brief targets an interview before recording
    Given Monday's case is not recorded yet
    When the learner asks for a case about a target role
    Then Claude gets the brief and the new case replaces the old one
    And offline the bank case closest to the brief is used
    And a recorded day can't be replaced

  Scenario: The case bank holds at least 40 fictional cases
    Given the case bank
    When it is validated
    Then it holds at least 40 cases across ten domains, the eight seeds among them
    And a real company's name is refused

  Scenario: Case Drill has its own skill
    Given the skills in this repo
    When link_skills.sh, CLAUDE_SKILLS and AGENTS.md are compared
    Then each of them names case
    And /case with no arguments starts a detached session

  Scenario: The transcript is made on the Mac with word timestamps
    Given a local transcriber
    When a case is recorded
    Then a transcript with word timestamps is saved beside the scorecard
    And whisper.cpp and mlx-whisper give the same words
    And a failed transcription is retried by the tick

  Scenario: Delivery metrics are computed in code
    Given a transcript with known timings
    When the case is analyzed
    Then words per minute, fillers per minute, time to headline and the longest pause are exact
    And each follow-up answer is timed and one still running at the slide change is flagged
    And a missed headline can be timed by hand

  Scenario: Without a transcriber self-scoring still works
    Given no transcriber is installed
    When the case is recorded and scored
    Then the blind scores save and the scorecard shows the model answer without coach scores
    And the doctor says how to install a transcriber

  Scenario: The coach's scores stay hidden until mine are saved
    Given a recorded case the coach has scored
    When the learner asks for the score before scoring themselves
    Then the coach's scores are hidden, in the review page too
    And once the six blind scores are saved the coach's appear with the gap
    And blind scores can't change afterwards
    And a new recording is scored blind again

  Scenario: The coach scores with evidence from the transcript
    Given the coach invents a quote on its first attempt
    When the case is analyzed
    Then the invented quote is refused and the retry quotes the transcript with timestamps
    And a reply that breaks the schema is queued for another try
    And the scorecard has the one fix, a seven-beat model answer and answers to the follow-ups

  Scenario: The scorecard puts my scores beside the coach's
    Given five scored cases
    When the scorecard opens
    Then it shows my scores beside the coach's with the evidence
    And today's metrics beside the last four sessions
    And the model answer's headline with Say it back

  Scenario: Nothing is scored before the day is recorded
    Given today's case is not recorded
    When the learner asks to score it or open the scorecard
    Then both refuse and the follow-ups stay hidden

  Scenario: Tomorrow's intro shows the one fix
    Given Monday's scorecard has a fix
    When Tuesday's deck is built
    Then its intro shows the learner's fix, or the coach's when they gave none

  Scenario: Saturday redoes the week's weakest case with new follow-ups
    Given a scored week with Wednesday the weakest
    When the Saturday run fires and the learner starts the redo
    Then Wednesday's case comes back with three follow-ups never asked before
    And its scorecard shows the change per dimension
    And the weekday streak does not change

  Scenario: Sunday's review shows the trend and sets next week's focus
    Given a scored week where system design is the weak spot
    When the Sunday run fires
    Then the review page shows the trend per dimension, the gap and the week's best story
    And next week's focus targets the weak spot and shows on Monday's intro
    And the learner can set the focus by hand, and reviewing a past week leaves it alone

  Scenario: A phase moves up only when its gate is met
    Given five transcribed phase 1 sessions that meet the gate
    When the phase is checked in its first week
    Then the gate is met but the phase waits for four weeks
    And after four weeks the Sunday review moves it to phase 2
    And an unmet gate lists what is missing, and --set overrides it

  Scenario: A story worth keeping is promoted
    Given a scored case
    When the learner promotes it
    Then the local story library keeps its scores and model answer, once
    And an unrecorded day can't be promoted

  Scenario: The export fits the job tracker
    Given a week of scored cases, a Friday story and a Saturday redo
    When the learner exports since Monday
    Then the CSV has exactly the Questions tab's columns
    And the redone case counts as asked twice with its next drill date
    And --stories prints the Friday story for the Stories tab

  Scenario: Private names are flagged and never reach Claude
    Given a private name in the local config
    When a transcript names it and a company the brief did not contain
    Then the scorecard flags both and reminds the learner to remove real names
    And the coach's and the case writer's prompts have the private name redacted

  Scenario: Human scores calibrate the coach
    Given four videos a human scored lower than the coach
    When the Sunday review runs
    Then it shows how often the learner, the coach and humans agree
    And it warns that the coach scores higher than humans do
    And the next coach prompt gets those videos as calibration anchors
