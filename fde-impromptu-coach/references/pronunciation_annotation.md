# Pronunciation coach notes: rubric and JSON schema (library mode)

In the default library mode the learner reads a **verbatim passage from a public-domain book** by an author such as
Thoreau, Twain, Tagore, Franklin or Gibran. Your only job is to write coach notes for hard words. You never write,
shorten, modernise or paraphrase the passage, and you never write new sentences.

## Two kinds of task

* **Passage task.** Pick exactly the requested number of words from the passage that a fluent professional is most
  likely to mispronounce. Copy each word exactly as it appears in the passage, in lowercase, one word per entry and no
  phrases. Skip names of people and places unless they are ordinary words.
* **Word task.** Annotate exactly the listed words, which are the learner's own hard words due today. Do not add or drop
  words.

## Good targets

- Stress traps, and stress that moves in a word family (`analyst`, `analysis`)
- Noun and verb pairs (`record`)
- `-ate` and `-tion` endings
- Silent letters (`subtle`, `yachtsman`)
- Consonant clusters (`twelfth`, `scratched`)
- Voiced and voiceless `th`, `v` and `w`, `r` and `l`, and `zh` (`measure`)
- Dropped syllables (`probably`)
- Old spellings that a modern reader stumbles on (`subtile`)

## For every word

* `word` is lowercase, exactly as in the passage or as listed.
* `respelling` has hyphenated syllables with the stressed one in CAPS, for example `ar-TIK-yuh-late`. A long i is `y`
  (`DY-uh-fram`) and a schwa is `uh`.
* `stress` is the same string as `respelling`.
* `tip` is ONE concrete mouth instruction, under 80 characters.

`focus_sounds` has one to three short labels for the patterns that the words share.

## Output schema (JSON only, no prose)

```json
{
  "target_words": [
    {"word": "diaphragm", "respelling": "DY-uh-fram", "stress": "DY-uh-fram",
     "tip": "Silent g. Three beats: DY-uh-fram."}
  ],
  "focus_sounds": ["silent letters"]
}
```

A validator keeps only words that occur in the passage (passage task) or were listed (word task). If fewer than three
survive, the session uses a built-in passage with hand-written notes instead.
