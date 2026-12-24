# Learner state fixture (sanitised)

These files come from `fde-impromptu-backup` at commit e6987b1 (2026-11-07) and hold 30 legato and 40 pronunciation
sessions. They keep only the fields that the passage-rotation evals read: date, day_number, source, recorded and
passage_id, and for legato also flow_level, feedback (the flow tap) and response_prompt. Audio paths, video links,
notes, paragraph text, hard words and streaks were removed. `config.json` keeps only the legato and pronunciation
settings that the migration eval checks.
