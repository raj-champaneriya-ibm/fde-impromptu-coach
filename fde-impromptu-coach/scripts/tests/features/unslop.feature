Feature: The Unslop pass reviews and fixes text before it reaches the learner
  Every practice and the learning track present text the coach or Claude wrote: deck slides,
  model answers, coach notes, case cards and follow-ups, scorecards, learn pages and chat
  replies. Before it is shown, the Unslop pass in fde-impromptu-coach/references/unslop.md
  scans the text for the numbered AI-pattern rules and rewrites the violations, preserving
  meaning and tone. Verbatim passages, the learner's own words and literal strings are exempt.
  The headless generation prompts embed the same rules, so a skill never opens hidden deck or
  state text just to run the pass.

  Scenario: The Unslop rules live in one file with stable numbered ids
    Given the pass file references/unslop.md
    When a skill or a generation prompt cites it
    Then the rules are numbered from 1 without gaps, and a removed rule leaves a gap

  Scenario: Every prompt that writes learner-facing text embeds the Unslop rules
    Given a prompt that asks Claude for questions, model answers, a case, a diagram, scorecard feedback or word notes
    When it is sent through call_claude
    Then the Unslop rules ride in the prompt, after the rubric that asked for the text

  Scenario: Every skill runs the pass before presenting text
    Given the seven skills in this repo and the repo's ground rules
    When a skill writes text for the learner
    Then its rules say to run the Unslop pass first and cite references/unslop.md
