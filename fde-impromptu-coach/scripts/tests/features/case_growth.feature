Feature: Case Drill growth reports
  A private report uses the recorded drills. It reads blind-cleared scores, moves with a quote
  from the transcript, delivery metrics and the interview outcomes that the learner logged.

  Scenario: A dimension you overrate in most sessions is named a blind spot
    Given four paired sessions where I score strategy above the coach
    When I open the growth report
    Then strategy is classified as a blind spot

  Scenario: Fewer than four paired sessions say how many more are needed
    Given only two blind-cleared paired sessions exist
    When I open the growth report
    Then the strategy quadrant says two more sessions are needed

  Scenario: Human scores confirm a blind spot or mark it coach only
    Given two human-scored videos disagree with my strategy and domain self-scores differently
    When I open the growth report
    Then strategy is confirmed and domain is marked coach only
    And the page says so in words, not in code names

  Scenario: A dimension you underrate is named a hidden strength
    Given four paired sessions where I score storytelling below the coach
    When I open the growth report
    Then storytelling is classified as a hidden strength

  Scenario: Coach data from a session not yet scored blind never reaches the report
    Given a recorded session has coach scores but no blind self-score
    When I open the growth report
    Then its coach scores and move ratings are excluded

  Scenario: The coach checks the carried fix against today's transcript
    Given today's recorded session carries yesterday's fix
    When the coach analyzes its transcript
    Then the coach returns a transcript-backed fix check

  Scenario: A move or fix check whose quote is not in the transcript does not count
    Given a coach marks a move and carried fix as applied with invented quotes
    When the coach analyzes the transcript
    Then those claims are downgraded without a retry

  Scenario: Move rates leave out moves that don't apply
    Given six sessions include one not-applicable move
    When I open the growth report
    Then the move rate uses only the five applicable sessions

  Scenario: The same fix dimension in three of five fixes is a stuck habit
    Given three or more of five fixes gain less than half a point
    When I open the growth report
    Then the repeated fix dimension is ranked as a stuck habit

  Scenario: A listener family half a point below average is named a context dip
    Given six technical-listener sessions score half a point below the overall average
    When I open the growth report
    Then the technical listener family is named as a context dip

  Scenario: Thinking time subtracts the time to read the question
    Given follow-up answers begin after a measurable pause
    When delivery metrics are computed
    Then thinking time excludes four-words-per-second question reading time

  Scenario: Card read-back counts the card's four-word phrases said word for word
    Given the story repeats two distinct four-word phrases from the case card
    When delivery metrics are computed
    Then card read-back counts distinct phrases rather than repeated occurrences

  Scenario: Hedged openings count hedges in the first 30 seconds and the first ten words of each follow-up
    Given a hedge appears in the story opening and one follow-up opening
    When delivery metrics are computed
    Then two of the four openings are counted as hedged

  Scenario: The scoreboard calls a change steady until it passes the noise rule
    Given two five-session windows differ by less than half a score point
    When I open the growth report
    Then the scoreboard trend is steady

  Scenario: Growth areas put a blind spot first and give one drill and one metric each
    Given strategy is a blind spot with a missed observable move
    When I open the growth report
    Then strategy ranks first with one drill and one watch metric

  Scenario: The Sunday review's focus follows the top growth area
    Given this week's top growth area targets strategy
    When Sunday's review is written
    Then next week's focus uses that growth area's drill

  Scenario: Real interview outcomes compare drill scores against loop results
    Given advanced and declined interview outcomes have prior blind-cleared drills
    When I record both outcomes and open the growth report
    Then readiness shows separate trailing drill averages without private notes
