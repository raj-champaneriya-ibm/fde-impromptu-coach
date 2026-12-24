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
  colonial framing.

## What is in it (56 passages, 34 works, 29 authors)

| Theme | Examples |
|---|---|
| speaking (21) | *The Art of Public Speaking* (Carnegie & Esenwein, 1915) on pause, breath, fluency and stage fright; Booker T. Washington on public speaking and the 1895 Atlanta address; Franklin on improving his style and on modest phrasing; Douglass on the speeches that "gave tongue" to his thoughts; Gibran's *On Talking*; Bacon's *Of Studies* |
| reflection (10) | Marcus Aurelius, Thoreau (*Walden*), Emerson (*Self-Reliance*), Arnold Bennett, James Allen, Gibran's *On Work* |
| story (17) | Twain, Dickens, Austen, Fitzgerald, Woolf, Melville, London, Stevenson, Doyle, Baum, Carroll, Jerome, Chekhov (tr. Garnett), Chesterton |
| india (6) | Tagore (*Gitanjali* 13 and 35, *The Cabuliwallah*, *The Home and the World*), Kipling's *Jungle Book*, *The Tiger, the Brahman, and the Jackal* |
| nature (2) | John Muir, Thoreau's *Walking* |

`fde-coach library list` shows them all. `fde-coach library show ID` prints one with its credit and link.

## Pronunciation notes

`assets/passage_annotations.json` has five hand-written coach notes per passage. Each has the word as it appears, a
respelling with the stressed syllable in caps and a one-line tip. The notes cover 280 different words, and no word is
used twice. They are coaching notes, not part of the text.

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
`~/.cache/fde-coach-sources`.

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
