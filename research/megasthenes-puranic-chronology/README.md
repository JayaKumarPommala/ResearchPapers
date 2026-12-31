# Megasthenes and Purāṇic chronological reconstruction

[Historical Association · Iranian and Greek audit](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#iranian-greek-audit) compares the family trees, six military clues across 2,894 Persian couplets, Middle Persian textual layers and three Greek comparisons. The additional passages are cited inline, outside the frozen datasets.

## Historical Association

[Seven groups](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#historical-association) · [People & inscriptions](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#people-details) · [Independent accounts](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#war-identification) · [Egyptian evidence](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#egyptian-passages) · [Number checks](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#war-comparison) · [Passage reader](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#war-passages)

The [regional map](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#regional-lineages) connects the marriages in the Persian accounts to places in the Hindu Kush and the Helmand basin. The [Persian trees](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#regional-family-trees) preserve the two accounts of Narīmān’s family separately. The [Sanskrit families](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#regional-epic-families) distinguish marriage, descent and deployment at Kurukṣetra. The [shared grandfather](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/#reconstructed-family-tree) remains a hypothesis. All 153 positions and the duration registers are unchanged.

For offline viewing, keep [Regional_Lineages_Balkh_Zabul_Gandhara.png](Regional_Lineages_Balkh_Zabul_Gandhara.png) beside `index.html`. Run `python build_atlas.py` and `node test_atlas.mjs` from this directory to rebuild the atlas and verify the links and page structure.

The [people register](people_details.csv) contains 19 entries for seven research names. It covers work, language, places and labels in Greek, Old and Middle Persian, Parthian, Avestan and Egyptian sources. Each row gives the recorded form, a later rendering, its translator or catalogue, a paraphrase, interpretive limits and source links. Greek passages use the Perseus Digital Library and the Centre for the Greek Language. The Old Persian and Avestan readings use TITUS. The ŠKZ entries use Farnoosh Shamsian’s [aligned trilingual text](https://farnoosh-shamsian.github.io/SKZ/). The Egyptian statue spellings follow the linked photograph catalogue and retain its uncertainty.

The group field is a search target. A territory, a broad collective name and a local document have different evidentiary value. A similar place name alone leaves Kāmbojas unresolved. To group translations of a passage, use `source_id` with `locus`. For instance, the two English readings of Strabo 11.8.2 and the reference under Śakas belong to one Greek passage. The three ŠKZ languages represent one monument.

The separate event comparison uses original Greek, Old Persian, Avestan and Egyptian documents only. The seven target names and the proposed duration and force sizes define the question. Of the [seven groups](external_groups.csv), three have plausible name comparisons and one has a regional comparison. No passage identifies any as a participant in the proposed war. No date, reign, dynasty or position has been changed.

The [82 passages](external_passages.csv) include thirteen Egyptian records. The Egyptian labels at Susa follow Livius photograph captions and retain the uncertain reading. The remaining Egyptian extracts follow the written forms in [Simon D. Schweitzer’s AES](https://github.com/simondschweitzer/aes/tree/35276d2527cca1a055e31ed5f6683e777717170f) with links to [AED-TEI](https://github.com/simondschweitzer/aed-tei). The source editions are by Silke Grallert, Marc Brose, Stefan Grunert, Gunnar Sperveslage and Lutz Popko. Excerpts have been shortened and annotated. AES data and adaptations are [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The register distinguishes multiple labels on a single object from independent documents.

### Reproduction

Run these commands in this directory with Python 3, lxml and Node.

```sh
python audit_external.py /tmp/external-editions --output /tmp/external-check.csv
python audit_war_names.py /tmp/external-editions --offline --output /tmp/name-check.csv
python audit_variants.py /tmp/external-editions --out /tmp/variant-check
python build_atlas.py
node test_atlas.mjs
```

The [external search](external_screen.csv) uses [a fixed AES archive](audit_external.py), 14 Greek works and the TITUS Old Persian and Avestan collections. Inspect checksums before comparing results across editions. Use `--offline` with locally cached files. Neither search sends research data to the source sites. The earlier [name search](war_name_screen.csv) only tests eight alternative names across the Greek and Iranian files. The former comparison files historical_association.csv and historical_passages.csv are archival and are excluded from this section.

The group columns in external_screen.csv count loose spelling matches, including homonyms, personal names, compounds and damaged readings. They do not count people or battles. The keys are exploratory. Only readings supported in context appear in external_groups.csv. The Greek and Iranian numerical search records selected forms of 18 and pairs of 11 and 7 within 120 tokens of one another, using the last opposite number in either direction. Locations can repeat. Egyptian checks cover 101,796 edited sentence records across 16 subcorpora. Counts use separate digit strings in the written forms, including restored numerals. They omit numbers written entirely as words. The two 11 and 7 records are a dedication and an inventory. The search covers the specified editions and cannot rule out other spellings, broken or unedited records, or lost texts.

### Indirect numbers and Egyptian parallels

The [second search](audit_variants.py) supplements the base counts. It adds the Greek texts of Seven against Thebes and Antigone for a total of sixteen Greek works. Its selected additive, subtractive and ordinal spellings and Egyptian adjacent sentence pairs produced [ten candidate passages](variant_candidates.csv). Five Greek expressions of eighteen as twenty minus two count four fleets or ship totals and one period of years. Two more Greek passages concern years and one gives a total of seven defenders. The two additional Egyptian pairs are equipment for an image and a fragmentary inventory. Both pairs were checked in the XML sentence order. The CSV preserves the search forms separately from the original readings. Nothing in these comparisons dates the proposed war.

The [Kadesh collation](kadesh_copies.csv) compares §58 across ten AES text records of one poem. It uses editorial section tags only as locators. The original Egyptian written forms govern the reading. Four records preserve Pre, one partly restores the name, two lack it and three have no located §58 sentence. After downloading the two extra Greek editions, use `--offline` to repeat the check. The scope and source licence above also apply to these registers.

**Earlier work · [R05 synchronized chronology](investigation_v05.md) · [published research atlas](https://jayakumarpommala.github.io/ResearchPapers/megasthenes-puranic-chronology/). Checked Greek and Latin editions agree on 153; 154 survives in McCrindle’s English translation. Independent 153 reigning monarchs and a unique elapsed chronology remain unproved.**

Earlier sections retain their original findings and witness labels; R05 supersedes the simplified Greek/Latin and parallel-count comparison without changing the baseline files.

**Latest investigation: [v0.3 six-issue audit](investigation_v03.md).** Direct Vāyu/Brahmāṇḍa Sanskrit editions and verse-specific classical commentaries are now included in a supplementary ledger. The exact 14-year post-Nanda discrepancy has a witness-local numerical explanation: VA Maurya terms total 123 rather than 137, yielding the counterfactual 836-year sum. Classical commentaries establish distinct serial/elapsed-year readings and the relative Saptarṣi algorithm. No manuscript folios were independently collated; the baseline below is preserved as the historical v0.2 record. See v0.3 for current coverage and corrected source-specific interval readings.

Files: [new evidence](v03_evidence.json), [validator](validate_v03.py), [diagnostic JSONL](diagnostics_v03.jsonl).  
**Frozen constraints:** no epoch (including 6777 BCE or 3102 BCE), no change to text constants, no invented ruler, no inferred average reign, no fitting to the target count. Diagnostic logging is mandatory. All numbers are relative intervals and raw witness counts.

## 1. Research question and counting contracts

Three distinct classical reports survive. Arrian, *Indica* 9, describes 153 rulers and 6042 years ending at Sandrakottos, with three interruptions of republican government and a damaged passage; Pliny, *Natural History* VI.21, reports 154 and 6451 years 3 months ending at Alexander; Solinus 52.5 reports 153 intermediate rulers and the same 6451 years 3 months ending at Alexander. Greek name identification and endpoints are hypotheses to be checked after extraction. Their difference (409 years 3 months) is **not** a Purāṇic correction. Three months = 0.25 year only for this comparison. Do not subtract the fragmentary republic intervals to force a match.

The primary Sanskrit words for a succession, e.g. *tataḥ*, *putraḥ*, *ātmajaḥ*, *dāyādaḥ*, and the expressions *rājā*, *rājyam akārayat*, have distinct meanings. Descent, adoption, spouse, group of brothers, sovereignty, and explicitly stated time in office are not interchangeable. A named genealogical slot is not automatically a king. Names may differ by recension; repeated names at different positions are not automatically identical. An unnamed group member remains anonymous. A collateral branch may have had kings but is not automatically sequential to the main line.

## 2. Direct Sanskrit reconstruction (independent of 153)

| Witness | Pūru through Jarāsaṃdha inclusive (genealogical slots) | Sahadeva through Ripuñjaya inclusive | Pradyota | Śiśunāga | Nanda count | First Maurya | Total inclusive |
|---|---:|---:|---:|---:|---:|---:|---:|
| Viṣṇu 4.19, 4.23–24 | 33 | 22 | 5 | 10 | 9 | 1 | 80 |
| Bhāgavata 9.20–22, 12.1 | 32 | 22 | 5 | 10 | 9 | 1 | 79 |

Counts are from the selected e-texts, not sovereign verification. Both include seven unnamed Nanda princes; the direct path has 73/72 nonempty labels. Intermediate slots excluding both ends: 78/77. Viṣṇu has 21 names AFTER Sahadeva; Pargiter's collated postwar list has 22. Another online Viṣṇu witness was reported to lack Sumati, but could not be reverified in this run; no count from it is admitted.

The tentative maternal ancestry between Pṛthu and Pūru in Viṣṇu 1.14–15, 4.1, 4.6, 4.8, 4.10 contains 14 slots before Pūru when the ten Pracetases are a collective slot: Pṛthu, Antardhāna, Havirdhāna, Prācīnabarhis, Pracetases, Dakṣa, Aditi, Vivasvat, Vaivasvata Manu, Ilā/Sudyumna, Purūravas, Āyus, Nahuṣa, Yayāti. Combined with the 80 slots this gives 94 inclusive, 92 intermediate. It is not a succession of 94 kings. No separate Kaśyapa or Budha substituted for mothers. VP 1.15.129–132 places Aditi's children in a manvantara transition; VP 4.1.16 explicitly excludes Sudyumna from the kingdom share, while 4.1.17 describes a city grant. Manu's son/daughter narrative must not be turned into a serial accession list. At Virāṭ/other branches, do not add kings merely to fill missing count.

## 3. Reproduce the historical 153/154 claim as an audit, not a target

K. D. Sethna, *Purāṇa* VIII(1), 1966, pp.30–34, using Pargiter, identifies Dionysus with Pṛthu, leaves Pṛthu outside the intermediate count, and gives 53 ancestry slots through Sahadeva. His postwar 100 are:

| Segment | Count | Cumulative |
|---|---:|---:|
| Intermediate ancestry through Sahadeva | 53 | 53 |
| Bārhadratha AFTER Sahadeva | 22 | 75 |
| Pradyota | 5 | 80 |
| Śiśunāga | 10 | 90 |
| Nanda | 9 | 99 |
| Maurya | 10 | 109 |
| Śuṅga | 10 | 119 |
| Kāṇva | 4 | 123 |
| Āndhra | 30 | 153 |

The historical argument adds Bharadvāja separately for 154. It **explicitly** excludes Chandragupta Maurya as the endpoint and selects Gupta Chandragupta instead. If the same procedure stops before the first Maurya, it produces 99 intermediate slots (short by 54/55). If the endpoint is included, the ordinal is 100, not 153. The additional 54 slots after the Nanda dynasty are precisely 10+10+4+30. This is not confirmation of Megasthenes' list: the endpoint has changed. The conventional historical identification of Sandrakottos with Chandragupta Maurya is independently supported by Greek/Mauryan context, not by the target count (see UCL study in sources). Viṣṇu 4.24.12–15 itself describes other groups and regional rulers before/alongside mention of Guptas, not an immediate Andhra-to-Gupta accession. The sequence must not bypass these by fiat.

The two hypothesis CSVs enumerate every slot, not every demonstrated monarch. Their postwar labels are our transparent representative choices: Pargiter for Bārhadrathas and Andhra, selected Viṣṇu names for other dynasties, Sethna for the 53 ancestry slots. There are 146 nonempty labels in 153, 147 in 154, including mythic/collective/alias/variant candidates; seven unnamed Nanda sons in both. These are not 146 independently established named kings. The 154 insertion is a non-reigning person under the cited author's interpretation, not an additional proven ruler.

## 4. Key variants and resolution rules

| Issue | Sanskrit evidence / loci | Decision |
|---|---|---|
| Pṛthu–Dionysus | Brahma 4.117 calls Pṛthu *ādirāja*; Viṣṇu 1.13–15 has royal and agricultural creation narrative | plausible comparison, not identity proof; no Greek name or unique chronological match |
| Pracetases | VP 1.14 records ten brothers; collective fatherhood of Dakṣa in 1.15 | do not convert siblings into sequential reigns |
| Kaśyapa | VP 1.15.129 says Aditi is Dakṣa's daughter and Kaśyapa is Marīci's son | spouse not a son in that descent line |
| Budha and Ilā | VP 4.1.12–17; Budha son of Soma; Purūravas born to Ilā | spouse not substitution for genealogical ancestry |
| Abhayada / Cārupada | VP 4.19.1 / BP 9.20.2 | alternate same-position readings; do not add both |
| Rantināra branch | VP 4.19.1 Apratiratha→Ailīna; BP 9.20.6–7 Sumati→Rebhi; Sethna Matināra→Taṃsu | different chains retained; no union of incompatible branches |
| Bharadvāja / Vitatha | VP 4.19.6 explicitly awards Bharadvāja the name Vitatha; BP 9.20.35–39, 9.21.1 similarly adopted-child context; Agni 278 gives different account | alias in VP; compare separate-person alternative, do not double-count under VP |
| Bṛhatkṣatra→Hastin | VP 4.19.8 inserts Suhotra; BP 9.21.20 does not | preserve both counts |
| Jarāsaṃdha's parent | VP 4.19.17 and BP 9.22.6–9 direct son of Bṛhadratha; Agni 278.29–30 gives long chain via Sambhava | graph branches remain separate; Kuśāgra line may have ruled but not proven serial; do not combine |
| Somāpi/Mārjāri | BP 9.22.9 vs 9.22.46; VP 4.23.2 Somāpi; Mt 271.19 Somādhi | corresponding first postwar position; identity remains hypothesis |
| Nirvṛti | Mt 271.26 and Pargiter pp.13–17; absent direct VP/BP selected lists | one extra collated slot, not silently added to direct text |
| Nandas | VP 4.24.5: eight sons headed by Sumālya; Mt 272.20 Sukalpa variant | 9 total including father; 7 unnamed; no invented order or names |
| Kāṇvāyana and Bhūmimitra in Śiśunāga row | Mt 272.8, 32–34; Pargiter p.20 | direct witness says 12; suspected duplicated intrusion recorded separately from ten-name VP/BP |
| Mauryas | BP 12.1.12–14 has 9 explicit names but states 10; VP 4.24.6–7 gives ten including Daśaratha; Vā/Bd variants | retain counts and gaps; no automatic identity of Kunāla and Suyaśas |
| Andhra | VP 4.24.11 names 25 here, declares 30; Pargiter pp.36–37 lists 30 from multiple manuscripts (one extra 24a disputed) | 30 names from collation possible; manuscript support not uniform; do not turn 24a into a settled 31st |
| Parallel states | Mt 272.13–16 calls kings *tulyakālam* and *ekakālam*; VP 4.24.15 *tulyakālāḥ* | contemporaries not added serially; may overlap |

Pargiter p.36: the Andhra names in Matsya manuscripts are variable, some list all 30 after accounting for repeats and order displacement. Vāyu manuscripts have 17–19, one 25; Brahmāṇḍa 17; Bhāgavata about 23; Pargiter's Viṣṇu witnesses generally 24. The direct VP selected e-text has 25 because it includes an additional Śātakarṇi after Pulimān. Preserve the difference. In BP 12.1.24 the text mentions other rulers collectively (*bahavaḥ*); do not give those anonymous individuals arbitrary names or ordering. The first Andhra in BP 12.1.20 is described with *balī*, not unambiguously a proper name.

## 5. Reign-duration diagnostics (no adjusted numerals)

| Dynasty | Viṣṇu | Bhāgavata | Other witness / issue |
|---|---:|---:|---|
| Bārhadratha | 1000 | 1000 | Mt 271.29–30: 32 stated, 19 explicitly listed postwar in selected e-text, sum 835 (829 if Śuci read 58 instead of selected literal 64); Pargiter's 22 collated entries across alternatives, chosen comparison sum 940, not same-witness sum |
| Pradyota | 138 | 138 | Mt 272.1–4 four listed terms sum 125; Pargiter's five selected terms 23+24+50+21+20=138, with attested variants; some Mt 52/152 aggregate |
| Śiśunāga | 362 | 360 | Mt 272.12 reads 360; Pargiter suggests 163 via hypothetical Prakrit reading—NOT applied; duplicate Kāṇva names flagged in Mt |
| Nanda | 100 (father + sons) | 100 (sons wording) | Mt: Mahāpadma 88, eight sons collectively 12; father duration may be lifespan, not necessarily accession-to-death |
| Maurya | 137 | 137 | variant 9/10 and corrupt individual years, e.g. late Bṛhadratha 7/70/87 in Pargiter apparatus; not normalized |
| Śuṅga | 112 | >100 | Mt e-text 272.31 literal 300; textual corruption suspected, retained rather than changed |
| Kāṇva | 45 | 345 | BP 12.1.19 explicitly says 300 + 45; VP has 45; Mt 272.32–35 9+14+12+10=45 |
| Andhra | 456 | 456 | Pargiter's collated translation 460, Bd 456; 30 main collation, 29 known duration entries total 449.5 with 1 null; Pargiter conjectural 3 for Śivaskandha not used |
| Bharata | — | **27,000** | BP 9.20.32, *samās triṇavasāhasrīḥ*, sovereignty; preserved exactly |

For VP a naive sum is 2350 years, with 1500 preceding Nanda and 850 Nanda through Andhra. Do **not** identify the 2350 as elapsed historical years without testing dynasty overlaps and shared endpoints. Pargiter p.74 reports 836 from the Mahāpadma inauguration to last Andhra (difference 14 from 850); no change made. Separate relative anchor: VP 4.24.24 reads 1015 from Parīkṣit's birth to Nanda coronation. BP 12.2.26 adds *śatam* and reads 1115 in the inspected witness; Pargiter pp.74–75 reports 1050 for the Vā/Mt/Bd collated text (his note also reports VP/BP 1015). 1000-year aggregate and Parīkṣit's birth are not established equal-start intervals. None is an epoch.

Literal same-unit, sequential-duration hypothesis including Bharata cannot match either Greek total: 27000 − 6042 = 20958; 27000 − 6451.25 = 20548.75. This is a conditional falsification of a literal common chronology, not a claim that the religious text is mistaken. No conversion into divine years, reign-to-generation factor, or arbitrary compression introduced. A symbolic reading would need independent textual support and would be a separate model.

## 6. Other chronological leads

* Saptarṣi Kāla: VP 4.24.25–31 defines 100 human years per lunar mansion, associates Maghā with Parīkṣit and Pūrvāṣāḍhā with Nanda. 27 × 100 = 2700 years; the forward distance Maghā (10th) to Pūrvāṣāḍhā (20th) is 10 stations = nominal 1000 years. This is station spacing, not a precise date for the rulers, because unknown positions within the 100-year windows and the cycle number remain. Pargiter p.75 reconstructs a full 2700-year cycle in his interpretation, not an independently established absolute epoch. Do not choose a cycle to force either Greek elapsed time.
* Yudhiṣṭhira: VP 4.24.27–32 narrates Kṛṣṇa's departure, Yudhiṣṭhira's renunciation, and Parīkṣit's installation. It specifies relative events; no independent era start in absolute years. Varāhamihira's Yudhiṣṭhira/Śaka relation needs separate Sanskrit witness audit; not invoked here.
* Āryabhaṭīya and Sūrya Siddhānta: no astronomical constants used or modified, no back-projected civil dates, no epoch arithmetic. A text-derived astronomical observation of unambiguous identity would be needed before an independent astronomical test.

## 7. Coverage and source limits

The source register inventories 18 Mahāpurāṇas plus Vāyu and supplementary Narasiṃha. Direct Sanskrit extraction is strongest in VP, BP, Mt, Agni, Brahma and Garuḍa. Vāyu and Brahmāṇḍa are represented via Pargiter's published Sanskrit apparatus; they were not re-collated from manuscript images. He argues several dynasty witnesses share ancestral material and also regards the surviving Bhaviṣya edition as corrupt for this purpose (introduction §§7–8, 34, 52). This is his textual-historical assessment, not seven independent confirmations. Other Purāṇas are explicitly marked not audited instead of making a negative claim about their contents. The Bhāgavata commentary index was located, but the verse-specific classical Sanskrit glosses were not accessible in this run; no commentary interpretation is claimed as verified. The 1928 translation and 1913 apparatus corroborate parsing, not absolute history.

## 8. Reproducibility

* `source_ledger.json`: all witness-specific slots, durations, intervals, evidence keys and coverage.
* `witness_ledger.csv`: 496 records, with overlapping witnesses deliberately not deduplicated.
* `hypothesis_153.csv` and `hypothesis_154.csv`: historical arithmetic audit only; all 153/154 slots.
* `validate.py` and `diagnostics.jsonl`: deterministic checks and result log; Python stdlib only.
* `source_coverage.csv`: audit coverage, pending source work.
* `duration_ledger.csv`: transmitted dynasty totals and conjecture labels; individual reigns in witness ledger.

Run `python3 validate.py` in this directory. A validation pass proves counts and invariants, not history. The remaining questions are seven unnamed Nanda princes; Andhra list/duration variants; Bārhadratha genealogy and overlaps; three relative interval readings; provenance of Greek arithmetic and election of an endpoint; full collated manuscripts and commentaries across the unexamined corpus. A reconstruction of named kings and complete reign lengths must remain **open** if contradictory witnesses or missing names remain.

## 9. Source register

- **VP_EARLY**: https://nithinpalal.com/granthalaya/purana/vishnu/1-14 ; https://nithinpalal.com/granthalaya/purana/vishnu/1-15 ; https://nithinpalal.com/granthalaya/purana/vishnu/4-1 ; https://nithinpalal.com/granthalaya/purana/vishnu/4-6 ; https://nithinpalal.com/granthalaya/purana/vishnu/4-10
- **VP_PURU**: https://nithinpalal.com/granthalaya/purana/vishnu/4-19
- **VP_POST**: https://nithinpalal.com/granthalaya/purana/vishnu/4-23
- **VP_DYN**: https://nithinpalal.com/granthalaya/purana/vishnu/4-24
- **BP_PURU**: https://indike.org/pramana/in.purana.bhagavata.9.20 ; https://indike.org/pramana/in.purana.bhagavata.9.21 ; https://indike.org/pramana/in.purana.bhagavata.9.22
- **BP_POST**: https://indike.org/pramana/in.purana.bhagavata.9.22
- **BP_DYN**: https://indike.org/pramana/in.purana.bhagavata.12.1
- **MT_POST**: https://nithinpalal.com/granthalaya/purana/matsya/271
- **MT_DYN**: https://nithinpalal.com/granthalaya/purana/matsya/272
- **AGNI**: https://www.wisdomlib.org/hinduism/book/agni-purana-sanskrit/d/doc1234820.html
- **PARGITER**: https://griet.ac.in/images/rare/The%20Purana%20Text%20of%20the%20Dynasties%20of%20the%20Kali%20Age.pdf
- **SETHNA**: https://www.wisdomlib.org/hinduism/compilation/purana-bulletin/d/doc1456720.html
- **ARRIAN**: https://indike.org/pramana/inf.gr.roman.arrian.indica.9
- **PLINY_SOLINUS**: https://en.wikisource.org/wiki/Ancient_India_as_described_by_Megasthen%C3%AAs_and_Arrian/Frag._L._C
- **BRAHMA**: https://indike.org/pramana/in.purana.brahma.4.117
- **BP_INTERVAL**: https://vedabase.io/en/library/sb/12/2/26/
- **BP_BHARATA**: https://indike.org/pramana/in.purana.bhagavata.9.20.32
- **HISTORICAL_ENDPOINT**: https://discovery.ucl.ac.uk/id/eprint/10170898/1/Chandragupta-Maurya.pdf
- Pargiter, *The Purāṇa Text of the Dynasties of the Kali Age* (1913), printed pp.13–43, 67–76 and introduction. His normalized text is a collation, not a single manuscript.
- K.D. Sethna, *Megasthenes and the Indian Chronology*, *Purāṇa* VIII(1) (1966), pp.30–34. Audit of argument, not adopted historical conclusion.

## 10. Extended direct Sanskrit verification (v0.2)

- Matsya 49.32 explicitly calls Bharadvāja King Vitatha, while 49.34 treats Bharadvāja as a seer who anoints his son when Vitatha is born. This is an internal variant/contradiction, not an excuse to add one to VP's explicit alias. The 49.9–10 connection from Antināra to Duṣyanta is not clear enough to manufacture a complete chronological chain. Additional partial genealogy records therefore preserve the discontinuity.
- Matsya 50.28–34 presents a longer Bṛhadratha line through Kuśāgra, Vṛṣabha, Puṇyavat, Puṇya, Satyadhṛti, Dhanuṣa, Sarva, Sambhava, a second Bṛhadratha, Jarāsaṃdha and Sahadeva. This is an actual alternative to the direct VP/BP/Garuḍa parent link, and differs from Agni and Sethna. The second Bṛhadratha must not be silently removed. Mt 50.24 is syntactically uncertain; no normalized complete path asserted.
- Garuḍa 1.140.27–29 corroborates VP's parallel Kuśāgra branch and Jarāsaṃdha as direct son of Bṛhadratha. 1.141.9–11 gives 21 post-Sahadeva names (22 inclusive Sahadeva). Its order of Śrutañjaya and Senajit is inverted relative to VP/BP. The later dynasties are not enumerated in this chapter. This third direct Bārhadratha list supports 21 explicit names, not automatic insertion of a 22nd, although Nirvṛti remains attested in Mt. Early 1.140 compressed ancestry is included separately as a candidate, not a definitive succession.
- Matsya 273.2–17 gives 28 name/descriptor positions as transcribed, including ambiguous Saumya, but states 19 Andhra rulers (*ekonaviṃśatiḥ*) and 460 years. The 25 known duration terms sum to 364.5; 3 are unknown. Difference from aggregate: 95.5 years, not allocated to missing rulers. The first ruler Śiśuka and final Sulomā are kept as witnessed. No invented Kṛṣṇa or Skandhastambhi entries placed in this direct witness. The Pargiter collation remains separate.

Sources: [Matsya 49](https://nithinpalal.com/granthalaya/purana/matsya/49), [Matsya 50](https://nithinpalal.com/granthalaya/purana/matsya/50), [Matsya 273](https://nithinpalal.com/granthalaya/purana/matsya/273), [Garuḍa Sanskrit text](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_garuDapurANa.htm), [Garuḍa 1.141](https://vmlt.in/books/garudapurana/garpur-1-141).

## 11. R04 — 836-year manuscript variants and Mahābhārata/Bhāgavata synchronisms

See [investigation_v04.md](investigation_v04.md) for the expanded research. Pargiter's scanned 1913 critical apparatus explicitly attests Aśoka's 26-year Vāyu reading (against the more common 36). One of twelve variant comparisons is exact: 100+123+112+45+456=836. This is a conditional arithmetic reconciliation, not a universal or historical chronology. The 826 interval variant and 137 Maurya aggregate remain unchanged.

Mahābhārata 1.89–90, 2.13–14, 2.22 and 2.31, Bhāgavata 9.12, 9.22, 10.72–73, and the digitized Bhāvārthadīpikā provide branch relationships, explicit relative accession events and source-specific count variants. The epic register has 190 context rows, not 190 distinct kings. Ten parallel Purāṇic lines have 267 source-local slots (261 in the two-variant sensitivity), not a serial reign count. The 153/154 independent succession remains unproven; neither a missing-king insertion nor an assumed epoch was used.

- [v04_evidence.json](v04_evidence.json) — source/branch/variant registry.
- [epic_king_register.csv](epic_king_register.csv) — role-classified name and descriptor positions.
- [validate_v04.py](validate_v04.py) — exhaustive defined variant matrix and deterministic diagnostics.
- [diagnostics_v04.jsonl](diagnostics_v04.jsonl) — generated audit log.

## 12. R05 — Synchronized chronology and classical transmission audit

- [Report](investigation_v05.md) · [source/constraint register](v05_evidence.json) · [dynasty lanes](synchronized_dynasties.csv) · [event graph](event_constraints.csv).
- Original-language editions of Arrian, Pliny (CLIII), Solinus (centum quinquaginta tres) agree on **153**; McCrindle's 1877 English Pliny has 154. The Latin manuscript origin of 154 is unverified. Neither count establishes a Sanskrit king sequence.
- Direct MT/VA/BD counts of ten contemporary lines are 257/251/261, while Pargiter's edited comparison is 267. Kāśeya/Kālaka and Aśmaka/Śaka are retained as raw variants.
- Seventeen relative event nodes, 17 edges, 84 ordered pairs, 52 unresolved pairs. Parīkṣit–Vajra paired installation; 15 years consultation with Dhṛtarāṣṭra; ordinal 36th year Yādava catastrophe. No absolute dates.
- Run [validator](validate_v05.py) to reproduce [280 diagnostic events](diagnostics_v05.jsonl). [Static atlas](index.html) integrates the complete R01–R05 data and distinct commentary viewer.

## R06 — Dionysus identification and cross-language witnesses
See [investigation_v06.md](investigation_v06.md), [evidence JSON](v06_evidence.json), [diagnostics](diagnostics_v06.jsonl) and [static atlas](index.html#dionysus). The strongest thematic candidate is Pṛthu Vainya, but Greek successor names and reigns are not matched. A fifteen-link Bhāgavata Sātvata–Kṛṣṇa path is conditional; Śrīdhara also preserves a twelve-link route, and a different ancestor yields fifteen. Nepal's 43 local rulers and 39 Chinese Buddhist names are source-local, not additions to 153; Tibetan and Singaporean sources are separately qualified. The two 153-slot registers leave 148/149 unidentified as appropriate. No epoch or adjusted constant. Manuscript collation and complete king identities remain OPEN. Run `python make_r06.py && python validate_v06.py && python build_atlas.py && node test_atlas.mjs`.

## R07 — exact 52/20 succession and Eurasian evidence

See [investigation_v07.md](investigation_v07.md). Build: `python make_r07.py && python validate_v07.py && python build_atlas.py && node test_atlas.mjs`. 867 ordered positions in 60 source-local groups; 807 adjacent pairs, 254 known/553 incomplete, zero exact numeric matches in the extracted independent registers. The 52/20 Greek account is the target, not a constraint used to adjust data. Iranian-linked epic ethnonyms and Old Persian, Chinese, Avestan, Greek, Persian, Hebrew, Pāli and Old East Slavic evidence are kept separate from unproved chronological/geographical identifications. R06 frozen; no epoch. Diagnostic JSONL and four CSV registers are included.
