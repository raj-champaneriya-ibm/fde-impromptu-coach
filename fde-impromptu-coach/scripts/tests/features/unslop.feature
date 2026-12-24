Feature: The Unslop pass reviews and fixes text before it reaches the learner
  Every practice and the learning track show text that the coach or Claude wrote: deck slides,
  model answers, coach notes, case cards and follow-ups, scorecards, learn pages and chat
  replies. The pass in fde-impromptu-coach/references/unslop.md has numbered rules against AI
  patterns. Whoever writes the text checks it against them and rewrites the violations before
  the learner sees it, and keeps the meaning and the tone. Verbatim passages, the learner's own
  words and literal strings are exempt. The headless generation prompts include the same rules,
  so a skill never opens hidden deck or state text to run the pass.

  Scenario: The Unslop rules live in one file with stable numbered ids
    Given the pass file references/unslop.md
    When a skill or a generation prompt cites it
    Then every id is used once, the ids only go up, and a gap marks a removed rule
    And the ids that skills cite still name the same rules

  Scenario: Every prompt that writes text for the learner includes the Unslop rules
    Given a prompt that asks Claude for questions, model answers, a case, a diagram, scorecard feedback or word notes
    When it is sent through call_claude
    Then the prompt has the Unslop rules after the rubric that asked for the text

  Scenario: Every skill runs the pass before presenting text
    Given the seven skills in this repo and the repo's ground rules
    When a skill writes text for the learner
    Then its rules say to run the Unslop pass first and cite references/unslop.md
