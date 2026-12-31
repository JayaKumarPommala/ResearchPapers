# Worlds within worlds

[Open the study](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#overview) · [Read the manuscript](study.md) · [Check the texts and numbering](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#sources)

This atlas follows the two discussions in the *Yoga Vāsiṣṭha* about worlds, changes of form and the return of epic narratives. The verse guides compare 2.3 and 6.1.22 with *Mokṣopāya* 2.3 and 6.23. They also identify the relevant passages and commentary in the *Laghu-Yogavāsiṣṭha*.

## Explore

- [Numerical register](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#counts)
- [Four Sanskrit passages](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#sanskrit)
- [Multiple worlds](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#worlds)
- [Gender and embodiment](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#gender)
- [The mirror of Devī](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#devi)
- [The Kurukṣetra war](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#war)
- [Vasiṣṭha and Rāma](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#chapter-2-3)
- [Bhuśuṇḍa’s account](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#chapter-6-1-22)
- [Shorter readings and commentary](https://jayakumarpommala.github.io/ResearchPapers/multiverse-genders-multicreation/#editions)

## Build and verify

Open `index.html` directly in a browser for offline reading. The source links open external editions. Search, navigation and filtering use inline JavaScript. All sections appear in sequence with JavaScript disabled.

Run these commands from this directory with Python 3.10 or later.

```sh
python -m pip install "markdown-it-py>=3,<5" playwright
python -m playwright install chromium
python build_atlas.py
python test_atlas.py
```

The builder reads `study.md`, `atlas.html.in`, `atlas.css` and `atlas.js`. Use the `CHROMIUM` environment variable to select an existing browser for the optional tests. The publication is a byte-for-byte copy of `index.html` at `multiverse-genders-multicreation/index.html` on `gh-pages`.
