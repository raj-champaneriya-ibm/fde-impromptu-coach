Feature: Case Drill turns one analytics or applied-AI case a weekday into practice on camera
  Interviews for Forward Deployed Engineer, architect and AI engineer roles judge the
  back-and-forth, not the monologue. Every weekday the learner prepares one case off camera
  from a case card, tells it on camera with the seven-beat story spine, answers three
  follow-ups they see only on their slides and asks the listener one question back. Phases
  raise the pressure: a six-minute story with the beats on screen, then five minutes with an
  interruption, then a cold boardroom. Weekends never break the weekday streak. Every
  company is fictional; Friday is the learner's own story, from local config only.

  Scenario: Monday's case comes from the bank when Claude is offline
    Given Claude is unreachable
    When Monday's case is generated
    Then the deck is built from the bank with a fictional financial services company
    And the follow-ups stay hidden until the day is recorded

  Scenario: Claude writes the case and a repeat falls back to the bank
    Given Claude is reachable
    When Monday's case is generated
    Then Claude wrote it with a fictional company and two sets of follow-ups
    And a case that repeats a past company or names a real one falls back to the bank

  Scenario: Phase 1 tells a six-minute story with the seven beats on screen
    Given the learner is in phase 1
    When the deck is built
    Then the story runs six minutes with the seven beats, a headline mark and a wrap-up cue
    And three 75-second follow-ups and a 30-second question back follow a reset

  Scenario: From phase 2 an interruption cuts into the story
    Given the learner is in phase 2
    When the deck is built
    Then an interruption slide lands 90 to 150 seconds into a five-minute story
    And the story slides show only the four cue words

  Scenario: Phase 3 is cold and alternates the C-suite and the deep dive
    Given the learner is in phase 3
    When Monday's and Tuesday's decks are built
    Then the brief appears only on a two-minute cold brief slide
    And the first story runs three minutes and the next ten

  Scenario: The case card opens with the deck and hides the follow-ups
    Given today's case
    When the scheduled run fires
    Then the deck and the case card open
    And the card shows the company, the data, the constraint, the listener and the spine
    And it never shows a follow-up or the interruption

  Scenario: A weekend never breaks the weekday streak
    Given the learner recorded Monday to Friday
    When case status runs on the next Monday
    Then the current streak is 5 and nothing is broken
    And a missed weekday breaks it

  Scenario: The schedule and the alerts follow case.days
    Given the launchd agent for Case Drill
    Then it runs at 06:30 on weekdays and at 10:00 on Saturday and Sunday
    And a calendar alert waits on weekdays only
    And changing case.days reinstalls the schedule

  Scenario: Friday is your story from your local config
    Given two Friday stories in the local config
    When Friday's case is generated
    Then the card tells the first story and the follow-ups probe decisions
    And the brief is never sent to Claude and stays off YouTube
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

  Scenario: Case Drill is a real skill
    Given the skills in this repo
    When link_skills.sh, CLAUDE_SKILLS and AGENTS.md are compared
    Then each of them names case
    And /case with no arguments starts a detached session

