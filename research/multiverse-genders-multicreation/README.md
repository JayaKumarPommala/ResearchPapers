# Multiverse, gender and multiple creations

[Open the website](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#overview) · [Read the main study](study.md) · [Read the verse guide](verse-guide.md)

This study compares three questions in Hindu texts and living traditions. How many worlds can exist at once? How do stories of changing bodies and social roles describe a person’s choices? What returns when a new creation begins?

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

The builder reads `study.md`, `verse-guide.md`, `atlas.html.in`, `atlas.css` and `atlas.js`. Use the `CHROMIUM` environment variable to select an existing browser for the optional tests. The publication is a byte-for-byte copy of `index.html` at `multiverse-genders-multicreation/index.html` on `gh-pages`.
