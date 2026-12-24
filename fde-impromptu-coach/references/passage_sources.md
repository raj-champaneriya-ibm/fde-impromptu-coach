# Passage library: sources, policy and verification

The pronunciation and legato practices read **paragraphs by human writers from free, public-domain books**, never
AI-written text.

## Policy for built-in passages

* **Every work is in the public domain.** Each was first published **before 1929**, so it is in the public domain in the
  USA. Its authors and translators all **died before 1956**, so it is also in the public domain in countries that protect
  a work for 70 years after death, and in India, which protects it for 60. The law differs in a few countries. The source
  link on every passage lets you check.
* **Every passage is verbatim** from a free edition that anyone can open, either
  [Standard Ebooks](https://standardebooks.org), which is carefully proofread and releases its own edits as CC0, or
  [Project Gutenberg](https://www.gutenberg.org).
* **Only the typography is normalised.** That covers line wrapping, invisible word joiners, Gutenberg's `_italic_` and
  `=bold=` markers, `--` written as an em dash, and drop-cap capitals (`MAN'S mind` becomes `Man's mind`). No word is
  added, removed or changed.
* **Every excerpt starts and ends on a sentence boundary** and has 50 to 130 words, about a minute aloud. The choices suit
  reading aloud: prose with rhythm, speeches, and passages about speaking itself.
* **The passages avoid text that is offensive to read aloud every morning.** The opening of *Kim* was left out for its
  colonial framing. The library has the Grand Trunk Road from Chapter III instead.

## What is in it (224 passages, 155 works, 108 writers)

| Theme | Examples |
|---|---|
| speaking (56) | *The Art of Public Speaking* (Carnegie & Esenwein, 1915) on pause, breath, pace and stage fright; Washington, Franklin, Douglass, Lincoln and Gandhi on learning to speak; Plutarch on Demosthenes; Cicero and Kleiser on the voice; Hazlitt, Emerson and Quiller-Couch on style; Shaw on phonetics; Gibran's *On Talking*; Bacon on studies and on discourse |
| reflection (55) | Marcus Aurelius, Epictetus and Seneca; Thoreau, Emerson and William James; Okakura's *The Book of Tea*; Faraday, Darwin, Huxley and Babbage on science; Ford, Sullivan and Follett on work; Nightingale on leading questions |
| story (62) | Austen, Dickens, the Brontës, George Eliot, Hardy and Gaskell; Twain, Hawthorne, Crane, Cather and Fitzgerald; Tolstoy, Hugo, Cervantes and Chekhov in translation; Carroll, Grahame, Barrie and Montgomery for children; Doyle, Stoker and Wells |
| india (27) | Tagore's poems, stories, memoirs and letters; Gandhi's autobiography; five chapters of the *Kural* (tr. Aiyar); Vivekananda; Kipling's *The Jungle Book* and *Kim*; folk tales by Jacobs, and by Mitra and Bell |
| nature (24) | Muir, Darwin, Thoreau, Burroughs and Mary Austin; Stevenson on foot in the Cévennes; Dana, Slocum and Scott at sea; Whymper on the Matterhorn |

`fde-coach library list` shows them all. `fde-coach library show ID` prints one with its credit, link and notes.

## Which practice a passage is for

Legato needs words that link. `scripts/tests/passage_evals.py` counts the links, the drill chains, the places where a t
or a d drops between two words, and the words in a breath. A passage that falls short is for pronunciation only, and its
entry in `passage_sources.json` says `"practices": ["pronunciation"]`. There are 11 of them. The other 213 suit both.

## Levels

The build tool computes both levels from the text.

* **`level`** is the average sentence length. Level 1 is under 17 words, level 2 is 17 to 26 and level 3 is longer.
  Legato picks the passage nearest your flow level.
* **`pronunciation.level`** counts the words of three beats or more in every 100 words. Level 1 is under 6, level 2 is 6
  to 11 and level 3 is more.

## Pronunciation notes

`assets/passage_annotations.json` has five coach notes per passage. Each has the word as it appears, a respelling with
the stressed syllable in caps and a one-line tip. The notes cover 1,120 different words, and no word is used twice. Each
passage also lists the sounds or stress patterns that its words share (`focus_sounds`) and the intonation that its
sentences need (`intonation`: question, list, contrast, conditional or parenthesis).

The library grew by 168 in December 2026. Claude wrote the notes and the closing questions for the new ones, and each
respelling was compared with the CMU Pronouncing Dictionary for its beats and its stress. The notes are for coaching.
They are not part of the text.

## Rebuilding and verifying

Run these from the `fde-impromptu-coach/` folder of your clone:

```bash
python3 scripts/tools/build_passage_library.py verify   # downloads the editions and checks that every passage is verbatim
python3 scripts/tools/build_passage_library.py build    # regenerates assets/passages.json
python3 scripts/tools/build_passage_library.py review   # prints every passage with its word count and level
```

The inputs are `assets/passage_sources.json` (books, paragraph locations, start and end anchors, metadata),
`assets/passage_annotations.json` and `assets/passage_questions.json`, which has the closing question for each passage.
The tool downloads the sources from the Standard Ebooks and GITenberg (Project Gutenberg) repositories on GitHub into
`~/.cache/fde-coach-sources`. The first run downloads all 155 books, about 100 MB. Later runs use the copies.

## Adding your own books

```bash
fde-coach library import-gutenberg 1342 --theme story --year 1813   # gutenberg.org/ebooks/1342
fde-coach library import-file ~/Downloads/speech.txt --author "Swami Vivekananda" \
    --title "Address at the World's Parliament of Religions" --year 1893 --url https://en.wikisource.org/...
fde-coach library list --mine
fde-coach library remove pg1342-007
```

The importer keeps paragraphs of 50 to 130 words that read as prose. It skips headings, footnotes, illustrations, tables
of contents, long runs of dialogue and anything already in the library. It spreads its choices evenly through the book.

Imported passages join the legato rotation at once. For pronunciation, Claude marks up five hard words the first time a
passage is chosen and never edits the text. Without Claude, the coach uses the built-in passages. Import only text you
have the right to use. The download happens on your Mac, and nothing is shared.
