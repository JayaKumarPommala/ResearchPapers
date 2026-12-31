# Multiverse, gender and multiple creations

[Open the website](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#overview) · [Read the main study](study.md) · [Audit and 32 additions](audit.md) · [Read the verse guide](verse-guide.md)

This study compares three questions in Hindu texts and living traditions. How many worlds can exist at once? How do stories of changing bodies and social roles describe a person’s choices? What returns when a new creation begins?

## Full Sanskrit with context

[Search the Devanāgarī edition](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#fulltext) · [Read the 22 Markdown volumes](sanskrit/README.md) · [Editorial method](edition-notes.md)

The 161 main readings include 4,338 numbered units. The separate concordance contains another 2,232 units, including neighboring text. A unit may be a verse, a shorter line numbered independently by the source, or a prose passage. Open an entry in the interpretation register to reach its full reading directly.

The [audit](audit.md) links the 32 passages added or extended after comparison with the Sanskrit sources. See the [102 boundary decisions](boundary-review.csv) and [coverage of the original search terms](search-coverage.csv). The reader is a selection, and further relevant passages may exist.

## Sanskrit survey

[Search the register](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#corpus) · [Passages by text](passages.md) · [Commentaries](commentaries.md) · [Search coverage](survey-method.md)

The thematic register contains 60 selected readings across the 18 titles enumerated in Bhāgavata 12.13, both Sanskrit epics and two additional Purāṇas. Each record has a stable link. The English summaries and the separate commentary notes are excluded from the Sanskrit evidence count.

## Explore the themes

| Theme | Readings |
| --- | --- |
| Multiverse | [Many universes](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#worlds) · [Worlds within worlds](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#nested) · [Time across realms](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#journeys) |
| Gender | [Embodiment and choice](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#gender) · [Divine forms](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#divine) · [Aravān at Koovagam](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#aravan) |
| Multiple creations | [Creation and renewal](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#creations) · [What returns?](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#recurrence) · [The Kurukṣetra war](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#war) |
| Across traditions | [The mirror of Devī](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#devi) · [Sanskrit passages](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#sanskrit) · [Sources and method](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#sources) |

The appendix preserves the earlier Yoga Vāsiṣṭha research. It includes [23 numerical references](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#counts), grouped guides to [2.3](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#chapter-2-3) and [6.1.22](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#chapter-6-1-22), and [notes on the shorter recension](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#editions).

## Build and verify

Open `index.html` directly in a browser for offline reading. The source links open external editions. Search, navigation and filtering use inline JavaScript. All sections appear in sequence with JavaScript disabled.

Run these commands from this directory with Python 3.10 or later.

```sh
python -m pip install "markdown-it-py>=3,<5" playwright
python -m playwright install chromium
python build_atlas.py
python test_atlas.py
```

The builder parses the Markdown volumes in `sanskrit/` with `full_text.py` and includes them in the offline HTML. It uses `corpus.py`, `evidence.tsv` and `survey-method.md` to regenerate `passages.md` and the register. It also reads `audit.md`, `commentaries.md`, `study.md`, `verse-guide.md`, `atlas.html.in`, `atlas.css` and `atlas.js`. Use the `CHROMIUM` environment variable to select an existing browser for the optional tests. The publication is a byte-for-byte copy of `index.html` at `multiverse-genders-multicreation/index.html` on `gh-pages`.

## Recheck the full readings and excerpts

The optional audit uses Python 3.11 or later. Its inputs are the [Sanskrit Wikisource article dump](https://dumps.wikimedia.org/sawikisource/20261201/sawikisource-20261201-pages-articles.xml.bz2), the [GRETIL Mahābhārata](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh1-18u.zip) and the [GRETIL Rāmāyaṇa](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_rAmAyaNa.xml). The verifier checks the SHA-256 of each input. Wikimedia rotates snapshots, so a later dump can require a new audit.

```sh
python -m pip install lxml indic-transliteration
python verify_survey.py sawikisource-20261201-pages-articles.xml.bz2 mbh1-18u.zip sa_rAmAyaNa.xml
```

The script reports the search coverage, verifies all 60 original excerpts and checks 6,570 numbered units against the Sanskrit sources. For Purāṇic passages the [reviewed source positions](source-spans.tsv) are fixed separately from the reader. A transcription edit cannot silently move or shorten an approved span. Run `python -m unittest test_alignment` to check the boundary regressions without the archives. For the epics it converts Devanāgarī back to IAST before comparison. M, G and C in the search output count candidate pages or lines for the three themes. Even a reference to an ordinary egg can produce a match. The 60 entries reflect editorial selection and contextual reading.

Each row in `evidence.tsv` contains a stable link ID, theme, evidence type, printed reference, Sanskrit and an English reading. For the Purāṇas, `key` and `source` give the Wikisource revision and article title. For the epics they give the line key and original transliteration.
