Feature: Pronunciation and legato end on a question about the passage
  Reading a passage aloud trains articulation and flow. A question at the end
  makes the listener recall what the passage said. Both practices ask it on the
  untimed Session Complete slide, on the closing video frame and in the YouTube
  description. It names a detail or a claim from the passage. When the passage
  gives advice, it asks what the listener will do differently.

  Scenario: Every built-in passage and bank paragraph has its own closing question
    Given the passage library, passage_questions.json and pronunciation_bank.json
    When their closing questions are checked
    Then every built-in passage and bank paragraph has a unique closing question ending in a question mark
    And every closing question passes the Unslop checks
    And advice passages ask what to change, and descriptive scenes ask what the listener remembers

  Scenario: Pronunciation ends its Session Complete slide, video frame and upload with the closing question
    Given a pronunciation session from the passage library and one from Claude mode
    When their decks, slide PNGs and YouTube descriptions are built
    Then slide 7 stays untimed and ends with CLOSING QUESTION and the session's question
    And slide7_closing.png renders the closing question card
    And the YouTube description includes the closing question

  Scenario: Legato ends its Session Complete slide, video frame and upload with the closing question
    Given a legato session built for a passage
    When its deck, slide PNGs and YouTube description are built
    Then slide 8 stays untimed and ends with CLOSING QUESTION and that passage's question
    And slide8_closing.png renders the closing question card
    And the YouTube description includes the closing question

  Scenario: Cold read hides the closing question until the session is recorded
    Given unrecorded pronunciation and legato sessions for today
    When status and history run before and after recording
    Then the closing question stays hidden before recording and appears once recorded

  Scenario: Imported passages get their own closing question offline
    Given a user-imported book with an advice passage and a descriptive story passage
    When legato and pronunciation sessions are built without Claude
    Then each session gets a closing question that passes the Unslop checks and names the author and the work
    And the advice passage asks what to do differently, and the story passage asks which detail stayed clearest
