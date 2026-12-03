Feature: Practices fit the week the learner can actually keep
  Five practices plus a weekday case drill can break every streak at once. Two
  levers keep the week honest: the impromptu practice can run on demand instead
  of every morning, and any daily practice can name the weekdays it runs on, so
  its off days never break its streak, never nag and never raise an alert.

  Scenario: Impromptu runs on demand when its daily run is off
    Given daily_enabled is false
    When the 05:30 run and the reminder ticks fire
    Then no deck is built and nothing asks to start
    And no missed-practice alert is created
    And fde-coach session still records today on demand

  Scenario: A practice with days skips its off days
    Given legato runs on Monday, Wednesday and Friday
    When the legato run fires on a Tuesday
    Then it builds nothing and asks nothing
    And the calendar alerts cover only legato days

  Scenario: Off days never break a practice-day streak
    Given legato was recorded on the last four of its days
    When legato status runs on an off day
    Then the current streak is 4 days and nothing is broken
    And a missed practice day breaks it
