# Regression baseline

This command records `baseline.json`:

    python3 scripts/tests/test_passage_rotation.py record-baseline

The first recording was on commit 798feed, before any passage-rotation fix. The file holds 7 days of impromptu
questions (all 12 categories, from the bank, without Claude), legato and pronunciation content for 3 pinned passages
each, and a digest of skill evals 1 to 8. The regression scenarios in `passage_rotation.feature` compare against it.
Record it again only when you mean to change those outputs, and say so in `CHANGELOG.md`.

Later changes recorded parts of it again. The passage texts, drill chains and word notes, and the evals digest, still
match the first recording.

- `feat/question-bank-voice` added questions to the bank, so the bank picks different questions for the 7 days.
- `docs/unslop` replaced the curly quotes in the bank with straight ones. The questions are the same.
- `docs/unslop` also gave every passage at least two focus sounds, so *douglass-twelve* has "first-syllable stress" as a
  third one.
