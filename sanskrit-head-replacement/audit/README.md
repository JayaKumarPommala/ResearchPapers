# Search across Sanskrit editions

[Explore the matches](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#concordance) · [Read the selected passages](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#survey)

The register contains 201 entries with 625 primary units from 41 works. This independent search also covers material that has no entry in the register. A search result is a reading lead. Every primary entry has a separate source and summary.

## Extent

| Collection | Files inspected | With text | Scope |
|---|---:|---:|---|
| GRETIL TEI selection | 38 | 38 | Includes the two Harivaṃśa files, parallel Viṣṇu files, and shorter selections |
| GRETIL Mahābhārata | 18 | 18 | All numbered books, including material with apparatus markers |
| Other GRETIL HTML texts | 22 | 22 | Includes Śatapatha books 1–11, 13 and 14. Book 12 is absent from this set |
| Suśruta | 186 | 186 | All numbered chapter files in six divisions of this digital edition |
| Caraka | 120 | 120 | All numbered chapter files in eight divisions of this digital edition |
| Śiva | 305 | 305 | Includes introductory material and files awaiting proofreading |
| Devī Bhāgavata | 333 | 323 | Includes introductory material. Files 7.41–50 have headings only |
| Vāyu | 111 | 111 | Two-part collection, including Gayā material |
| **Total** | **1,133** | **1,123** | The manifest records every path and immutable revision |

A work can have multiple files, editions, appendices, commentaries and display layers. Some witnesses are partial. For example the Skanda files cover the opening of one edition and the Revākhaṇḍa. The presence of all eighteen Mahāpurāṇas in the reading register indicates at least one passage per work. The corpus does not contain all chapters of those eighteen. The Padma, Bhaviṣya, Brahmavaivarta, Varāha and Kālikā passages in the reader are outside this bulk search. Manuscript sigla in the notes come from the linked apparatus. No manuscript images have been collated.

## Reading the files

Entry, source and review IDs remain stable when the scope changes. Gaps are intentional.

1. [sources.csv](sources.csv) gives a stable file ID, the owner and repository, the exact commit, the path and the Git blob ID.
2. [hits.csv](hits.csv) uses that source ID. Each nonempty pattern column contains a space-separated list of one-based physical lines. Numbers refer to the original source, including its markup. Open the source in GitHub using the revision in the manifest, then select the line or use the raw text for a large file.
3. [scan.py](scan.py) contains the actual patterns and line selection rules. It retains separate rows for labelled text, commentary and split-word presentations. The reader's default search results include only edition and base rows. Other rows remain in the CSV. A continuous edition can include scholarly notes or multiple readings. The separate commentary pages contain attributed extracts only.

The source files were checked against the recorded Git blob IDs. The script removes inline tags, normalises accent marks and spacing and looks for stems within individual lines. Several stems can match a single line. The head-near-joining column records a head line if at least one joining match occurs within five physical lines in either direction in the same layer. Head-near-cutting uses the same rule. This is a discovery window and can cross a verse boundary. A zero in a digital file cannot establish absence from a tradition.

| Base and edition lines only | Matched lines |
|---|---:|
| Searchable lines | 1,048,987 |
| Head | 7,068 |
| Joining | 9,295 |
| Cutting | 5,627 |
| Desired form or bodily entry | 275 |
| Dadhyañc and related names | 298 |
| Animal compounds | 830 |
| Head of the sacrifice | 59 |
| Head near joining | 463 |
| Head near cutting | 773 |

The categories overlap. A joint, a bow being strung, a collection, a place name and a measure of distance can produce unrelated matches. A file may repeat verses. The scan has no morphological parser. Sandhi, editorial errors, word breaks, synonyms and references in other scripts can escape these rules. No hit count is a count of verified events.

## Reproduce the results

Run from this directory using Python 3.10 or later. For an existing local source collection use the directory layout DATA/owner/repository/path from the manifest. Alternatively the second command fetches missing files from their recorded public revisions. It makes up to 1,133 requests, so use a local checkout when available. The script checks each file identity before replacing the generated CSV.

```sh
python3 scan.py DATA
python3 scan.py DATA --fetch
```

Run `python3 test_scan.py` in this directory to check the scanner and the published inventory. The static page embeds its own snapshot to support offline use. Rebuilding hits.csv alone does not change the embedded snapshot.

## Purāṇic variants and changes of form

[Read by question](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#variants) · [Inspect the 149 retained source lines](form-context.csv)

The additional register comprises entries 149–206. It includes 254 complete numbered units from 23 Purāṇic works. Reference numbering follows each linked edition. The two readings of Viṣṇu 5.36.9 count as two units because the comparison depends on their different endings. A half-verse numbered independently in its edition, such as Brahma 106.36, is a complete numbered unit.

The form review starts with the existing form column of hits.csv and takes only base and edition rows from sources 4, 9–12, 15–20, 22–24, 27–31, 79–81 and 388–1136 present in the manifest. Of 151 matching lines, two embedded epic retelling lines in source 20 are outside this comparison. The retained 149 are individual readings, including parallel files. Read the original line and its surroundings at the supplied revision. The CSV classifies the use of a word in context. The optional entry links to a selected passage and its English explanation. The classifications keep regional names, descriptive epithets, promises, changes that occur in the story and entry into another body separate. The file IDs have not changed.

This lexical search cannot exhaust the material. Additional close readings were found by checking the surrounding narrative and different wording, including स्वेच्छया, रूपमास्थाय, विहाय, त्यक्त्वा, धारयति and references to the head, body and donor. The negative instruction in Brahma 106.36 is also important for interpreting apparent connections. These selections do not alter the earlier search denominators.

Kālikā 59–60 was checked separately in the digital base text, outside the 1,133 files. Kālikā 60 repeats number 97 and has no number 98 between the two occurrences and 99. Both stanzas remain as transmitted. The first half of 59.18 matches a quotation in the Caturdharī. The parallel does not establish direct dependence.

The commentary witnesses have individual pages and source links. Devīmāhātmya 3 corresponds to Mārkaṇḍeya 83 in the linked edition. The commentary source files for that chapter are separately labelled transcriptions of a collected edition. They are outside the original bulk scan. Source headings and colophons have been distinguished where they disagree. The Śrīdhara and Viśvanātha files require further printed-page checks. The reference by Bhāskararāya to other Purāṇas does not identify a title. Bhaviṣya 3.4.12.99–100 remains open as to the destination of a second head.

## Checks against context

- [Devī Bhāgavata 7.36 compared with 1.4](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#compare/95/96) distinguishes the return of the sage’s own head from the fitting of a horse head to Viṣṇu.
- [Mahābhārata 11.16 compared with Bhāgavata 9.16](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#compare/114/113) shows why physical matching and return to life need separate evidence.
- [The two powers in Bhāgavata 11.15](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#compare/118/119) distinguish the form chosen by a practitioner from entry into another body.

The Sanskrit editions remain at their sources. The manifest points to [GRETIL TEI](https://github.com/mmehner/gretil-corpus-tei), [the GRETIL mirror](https://github.com/INDOLOGY/GRETIL-mirror), [the Ayurveda collection](https://github.com/vishvAsa/kalpAntaram) and [the Purāṇa collection](https://github.com/vishvAsa/purANam).

## Context review

Each heading below counts physical source lines. Repeated lines, different editions, excerpts, variant apparatus and neighbouring lines can all describe one episode. A report of joining can be spread across two lines. A statement of intent, the actual fitting and the return of life are classified separately where the narrative distinguishes them. The first code in each row records the principal reading of the line in context.

[Browse the review](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#review) · [Original and additional matches](review.csv) · [Parallel displays](presentation.csv)

- **463 original matches (E)** cover the lines with a head term near a joining term in the edition and base layers. The notes identify what was joined, what the head refers to or why a hit is incidental. The continuous Bṛhadāraṇyaka file includes commentary. E33–E42 are flagged as Śaṅkara material and include an embedded quotation.
- **143 additional matches (X)** cover a follow-up on the same 7,068 head lines. New stems include समायोज, योज्य, समानीय and variants of सञ्जीव. The follow-up was designed after reading the Bhṛgu story. It excludes all E lines. It uses the same distance of five lines in either direction and stops at Markdown layer boundaries. Its results are supplementary, not a statistical sample. Run `python3 expand.py DATA` to print source, head line, nearby lines and layer in X order.
- **A1–A89** record original matches within explicitly labelled medical glosses. Each commentator has a separate file. See [Ḍalhaṇa](review-dalhana.csv), [Cakrapāṇi](review-cakrapani.csv), [Śivadāsa](review-sivadasa.csv) and [Gaṅgādhara](review-gangadhara.csv). These notes classify matches. The fifteen commentary reading pages remain a separate collection of selected attributed extracts.
- **P1–P70** are alternate displays linked to their corresponding E rows. They carry no additional evidentiary weight.

| Principal reading | Original lines | Additional lines |
|---|---:|---:|
| Animal head fitted | 11 | 0 |
| Own head restored | 6 | 4 |
| Both steps in one gloss | 1 | 0 |
| Two human heads exchanged | 6 | 0 |
| Rejoining without a named donor | 2 | 0 |
| Instruction, plan or prediction | 12 | 0 |
| Context of a related event | 20 | 0 |
| Ritual or sacrificial body | 84 | 7 |
| Revival without head fitting | 0 | 3 |
| New head or altered form | 2 | 0 |
| Initial body formation | 2 | 0 |
| Placement or identification | 4 | 1 |
| Form, image or epithet | 28 | 16 |
| Title for one who restores heads | 1 | 0 |
| Medical or anatomical context | 80 | 18 |
| Weapons, injury or severance | 51 | 10 |
| Another action or object | 81 | 54 |
| Name or incidental word match | 71 | 30 |
| Interpretation unresolved | 1 | 0 |
| Total | 463 | 143 |

These are editorial judgments about the listed lines and the surrounding text. The search does not attempt a complete morphological analysis. It misses unsearched synonyms, lines outside its window and sentences without a matching head word. Some files are continuous prose with many sentences per line. In the CSV, the reader entry can point to the same passage, an embedded quotation or its closest comparison. Follow the source column to identify the precise witness.

### Four accounts of Bhṛgu

| Register | Source | What to compare |
|---|---|---|
| 128 · E472 | Devī Bhāgavata 4.12.10–17 | Joining, declaration, sprinkling, rising and the astonishment of the gods |
| 129 · X55–56 | Matsya 47.107–110 | The text explicitly joins her to the head and reports revival after sprinkling |
| 130 · X27 | Brahmāṇḍa 2.72.144–148 | Revival is reported in 146 and sprinkling in 147 |
| 131 · X150 | Vāyu, Uttarārdha 35.143–147 | The wording brings the head to the body and mentions taking water |

These four tellings are closely related. The table does not establish four independent historical events or the direction of borrowing. The digital readings are preserved even where a word appears corrupt. The formula in entry 143 and the narrative in 138 are explicitly bounded parts of longer prose contexts.

### Checks

`python3 test_scan.py` checks the identifiers, classifications, source-line references and the page data. Run `python3 test_review.py DATA` with the original files to reproduce the supplementary search and check each mapping. The review CSVs are the maintained editorial records. Run `python3 sync_review.py` after editing them to refresh the review payload in the static page. This command does not change the manually edited atlas readings.
