Feature: The learner's background stays in local config
  The skills are public, and the learner's background is private. It belongs in learner_context in
  ~/FDE-Impromptu/config.json. FDE Learn returns it with today's topic, so the agent can choose the
  examples and the level of the maths. The public learning repo never gets it.

  Scenario: Today's topic comes with the learner's background
    Given learner_context is set in the local config
    When fde-coach learn today --json runs
    Then the JSON has the learner's background

  Scenario: The learning repo never gets the learner's background
    Given learner_context is set in the local config
    When a topic drops into the learning repo
    Then no file and no commit in the repo has the background

  Scenario: Without a background the JSON leaves it out
    Given learner_context is empty
    When fde-coach learn today --json runs
    Then the JSON has no learner_context
