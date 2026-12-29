# R07 — 52/20 succession, Iranian frontier peoples, Eurasian river names

**Scope:** R06 baseline frozen. No absolute epoch, chronological constants, target-count interpolation, or emendation of transmitted names. All data are selected edition extracts or explicitly labelled translation/secondary leads, not a complete physical manuscript collation.

## 1. The exact constraint

[Arrian *Indica* 8.1–3 (Greek)](https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0074.tlg002.perseus-grc2:8/) reports Dionysus appointed his companion Spatembas; after his death Boudyas, his son, took the kingdom, and then Boudyas's son Kradeuas. The first two reigns are **52 and 20**; the third is unspecified. Sum 72, arithmetic mean 36, but neither is a general generation length. Directly linked father–son royal succession, individual reigns, exact terms, name and geographic scope are independent constraints. The Greek 153 report is preserved; it is not a Sanskrit count.

## 2. Reproducible scan

`python make_r07.py && python validate_v07.py` checks hashes of the original ledger and R03–R06 evidence, scans 867 ordered positions in 60 separate source-local groups (some witnesses repeat the same tradition), tests 807 adjacent pairs (254 both terms known; 553 incomplete). 54 nonserial epic entries excluded with a log. No exact 52/20 numeric pairs in these registers. No inference from missing durations. Every adjacent pair is logged; nonserial context never converted to succession. Four 20-year terms preceded by 21, 31, unknown and 36 in R03; the reverse-edge checks are also recorded.

- **Soma → Budha → Purūravas:** [BP 9.14.3, 13–15](https://indike.org/pramana/in.purana.bhagavata.9.14) has Brahmā appointing Soma over Brahmins, herbs and stars, then two descent links. [VP 4.6](https://www.sanskritsahitya.org/vishnupuranam/4.6) is a parallel lead. An intriguing structure, but the appointment is not Indian kingship; no companion, 52 or 20, or explicit royal transfer. Duncker previously proposed Boudyas/Budha and Kradeuas/Purūravas, the latter only by name conjecture. Do not emend. Kosambi's Indra/Aśvatthāman and the Purana Bulletin Saptāmbhas conjecture do not supply both reigns. The 3000 years in Aśvatthāman's punishment is no reign.
- **Matsya 273.23:** 52 years assigned to a group of Āndhra Śrīparvatīyas in one reading; aggregate, not individual. Preserve textual variants separately.
- **Kalhaṇa 1.54:** 52 lost kings, 1266 aggregate years; number of rulers rather than individual duration.
- **Mahāvaṃsa 2.28–31 (Pāli)** Bimbisāra 52 and son Ajātasattu 32. Dīpavaṃsa 3.59–61 related transmission. Residual (0,+12).
- **Herodotus 1.102–103 (Greek)** Median Deioces 53, son Phraortes 22, then Cyaxares. Residual (+1,+2), different polity and appointment story.
- **Hebrew Kings 15** Uzziah 52 and actual son Jotham 16; Pekah 20 in a distinct, overlapping kingdom. Exact numerical coincidence not a serial match.
- **Shāhnāmeh** Hūshang 40, Tahmuras 30. Persian civilizing traditions do not yield 52/20.

## 3. Mahābhārata and Iranian-linked populations

[MB CE 5.19](https://ambuda.org/texts/mahabharatam/5.19) names Sudakṣiṇa Kamboja with Yavanas and Śakas and Bhagadatta with Cīnas and Kirātas. [MB CE 6.20](https://ambuda.org/texts/mahabharatam/6.20) names Pahlavas explicitly, along with Śakas, Kirātas, Yavanas, and a separate Bāhlīka group. MB 7.6 names Śakuni and Gandhāra forces. Compare the Old Persian inscription DNa: Parthava, Bāxtriš, Gadāra, Sakā, Yaunā, Suguda, Hiduš. These are cross-linguistic ethnonym controls, not modern nationalities or proof of war participation independent of epic. The Harivaṃśa Sagara account is a different episode; do not silently import Pāradas into the war roster. The epic names an Iranian-linked population, not a named sovereign of historical Iran in the Pahlava verse.

## 4. River lead and Russia

RV 10.75.6 names Rasā; Sāyaṇa explicitly treats it as one river among several in the Sindhu hymn. Avestan Raŋhā, Middle Persian Arang tradition and Greek Rha (Ptolemy 6.14, conventionally Volga) form a linguistic/geographical comparison. Iranica discusses cognacy; a transferred hydronym is possible, not proof of a single river in every text. The Old East Slavic Primary Chronicle actually refers to upper Volga, Dvina and Dnieper. It supplies local names but no epic synchronism.

The specific MB CE 6.8.23 (vulgate numbering differs) says **phalarasaḥ** (fruit juice, masculine) becomes a river that circles Meru and goes to Uttarakuru. This is not the feminine proper name Rasā or a name “Russa”. In MB 2.25.11–15 Arjuna says he will not enter the northern Kurus' region; a separate encounter, not Russian participants at Kurukṣetra. Purāṇic Cakṣus and the Chinese Shiji's Gui near Bactria (commonly Oxus) require further independent location evidence.

## 5. Cross-script coverage

New selected reference sources: Sanskrit, Pāli, Greek, Hebrew, Persian, Avestan, Old Persian transliteration, Chinese, Old East Slavic; Middle Persian and Sumerian examined through translated/catalogued witnesses. R06 Chinese/Nepal/Tibet/Singapore work retained. All 20 Purāṇa coverage rows retain their differing extraction and manuscript statuses. Japan, Korea, Southeast Asia beyond Singapore, other European archives, Caucasian/steppe and other East Slavic sources remain uncollated. No blanket claim of all manuscripts examined.

## 6. Outcome

Dionysus remains unidentified; the 153/154 distinction remains preserved from R05/R06. Neither reign matching, name conjecture, cross-cultural ethnonyms, nor cognate river names establish a complete Sanskrit sequence or absolute history. `v07_evidence.json` holds source URLs, original-script extracts, English translations/notes, identity controls, river/ethnonym tables and distinct traditional commentaries vs research notes. `diagnostics_v07.jsonl` holds 960 diagnostic records including frozen checks, every pair, excluded nonserial records, evidence findings and final constraints. CSVs are separately downloadable from the atlas.
