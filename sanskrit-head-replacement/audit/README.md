# Search across Sanskrit editions

[Explore the matches](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#concordance) · [Read the selected passages](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#survey)

The register contains 127 entries with 325 primary units from 37 works. This independent search also covers material that has no entry in the register. A search result is a reading lead. Every primary entry has a separate source and summary.

## Extent

| Collection | Files inspected | With text | Scope |
|---|---:|---:|---|
| GRETIL TEI selection | 41 | 41 | Includes the two Harivaṃśa files, parallel Viṣṇu and Rāmāyaṇa files, and shorter selections |
| GRETIL Mahābhārata | 18 | 18 | All numbered books, including material with apparatus markers |
| Other GRETIL HTML texts | 22 | 22 | Includes Śatapatha books 1–11, 13 and 14. Book 12 is absent from this set |
| Suśruta | 186 | 186 | All numbered chapter files in six divisions of this digital edition |
| Caraka | 120 | 120 | All numbered chapter files in eight divisions of this digital edition |
| Śiva | 305 | 305 | Includes introductory material and files awaiting proofreading |
| Devī Bhāgavata | 333 | 323 | Includes introductory material. Files 7.41–50 have headings only |
| Vāyu | 111 | 111 | Two-part collection, including Gayā material |
| **Total** | **1,136** | **1,126** | The manifest records every path and immutable revision |

A work can have multiple files, editions, appendices, commentaries and display layers. Some witnesses are partial. For example the Skanda files cover the opening of one edition and the Revākhaṇḍa. The presence of all eighteen Mahāpurāṇas in the reading register indicates at least one passage per work. The corpus does not contain all chapters of those eighteen. The Padma, Bhaviṣya, Brahmavaivarta and Varāha passages in the reader are outside this bulk search. Manuscript sigla in the notes come from the linked apparatus. No manuscript images have been collated.

## Reading the files

1. [sources.csv](sources.csv) gives a stable file ID, the owner and repository, the exact commit, the path and the Git blob ID.
2. [hits.csv](hits.csv) uses that source ID. Each nonempty pattern column contains a space-separated list of one-based physical lines. Numbers refer to the original source, including its markup. Open the source in GitHub using the revision in the manifest, then select the line or use the raw text for a large file.
3. [scan.py](scan.py) contains the actual patterns and line selection rules. It retains separate rows for labelled text, commentary and split-word presentations. The reader's default search results include only edition and base rows. Other rows remain in the CSV. A continuous edition can include scholarly notes or multiple readings. The separate commentary pages contain attributed extracts only.

The source files were checked against the recorded Git blob IDs. The script removes inline tags, normalises accent marks and spacing and looks for stems within individual lines. Several stems can match a single line. The head-near-joining column records a head line if at least one joining match occurs within five physical lines in either direction in the same layer. Head-near-cutting uses the same rule. This is a discovery window and can cross a verse boundary. A zero in a digital file cannot establish absence from a tradition.

| Base and edition lines only | Matched lines |
|---|---:|
| Searchable lines | 1,104,168 |
| Head | 7,412 |
| Joining | 9,735 |
| Cutting | 5,890 |
| Desired form or bodily entry | 362 |
| Dadhyañc and related names | 298 |
| Animal compounds | 883 |
| Head of the sacrifice | 59 |
| Head near joining | 479 |
| Head near cutting | 820 |

The categories overlap. A joint, a bow being strung, a collection, a place name and a measure of distance can produce unrelated matches. A file may repeat verses. The scan has no morphological parser. Sandhi, editorial errors, word breaks, synonyms and references in other scripts can escape these rules. No hit count is a count of verified events.

## Reproduce the results

Run from this directory using Python 3.10 or later. For an existing local source collection use the directory layout DATA/owner/repository/path from the manifest. Alternatively the second command fetches missing files from their recorded public revisions. It makes up to 1,136 requests, so use a local checkout when available. The script checks each file identity before replacing the generated CSV.

```sh
python3 scan.py DATA
python3 scan.py DATA --fetch
```

Run `python3 test_scan.py` in this directory to check the scanner and the published inventory. The static page embeds its own snapshot to support offline use. Rebuilding hits.csv alone does not change the embedded snapshot.

## Checks against context

- [Devī Bhāgavata 7.36 compared with 1.4](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#compare/95/96) distinguishes the return of the sage’s own head from the fitting of a horse head to Viṣṇu.
- [Mahābhārata 11.16 compared with Bhāgavata 9.16](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#compare/114/113) shows why physical matching and return to life need separate evidence.
- [The two powers in Bhāgavata 11.15](https://jayakumarpommala.github.io/ResearchPapers/sanskrit-head-replacement/index.html#compare/118/119) distinguish the form chosen by a practitioner from entry into another body.

The Sanskrit editions remain at their sources. The manifest points to [GRETIL TEI](https://github.com/mmehner/gretil-corpus-tei), [the GRETIL mirror](https://github.com/INDOLOGY/GRETIL-mirror), [the Ayurveda collection](https://github.com/vishvAsa/kalpAntaram) and [the Purāṇa collection](https://github.com/vishvAsa/purANam).
