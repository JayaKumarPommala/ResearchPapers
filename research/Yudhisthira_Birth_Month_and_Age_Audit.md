# Yudhiṣṭhira: natal month and age at later astronomical events

Planetory Software · 25 December 2026. Follow-up to [linked-event audit](Yudhisthira_Linked_Event_Audit.md). All 192 inherited conditional location-linked cells (96 per branch, 24 sites) were re-closed with the existing engine. No historical year, Krishna lifespan, commentary-derived gate, modern ephemeris or constant adjustment. Both branches remain. This is a targeted audit of relevant accessible Sanskrit witnesses and the archived 4,179-record corpus, **not** all extant Sanskrit manuscripts.

## 1. Original Sanskrit — natal month discovery

| Witness | Exact relevant Sanskrit | Grammatical reading and computational disposition |
|---|---|---|
| [Ādi CE 1.114.4](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm) | *aindre candrasamāyukte muhūrte 'bhijite 'ṣṭame / divā madhyagate sūrye tithau puṇye 'bhipūjite* | Moon associated with Indra's mansion (Jyeṣṭhā, by ordered Lagadha deity register); eighth Abhijit muhūrta; Sun at midday; auspicious tithi. No month, ordinal tithi or pāda. |
| [Kumbhakonam Ādi 1.129.21](https://www.hinduhistory.in/granth/mahabharata/read/adi-parva/129/) | *tithau pūrṇe hi pūjite* | Alternate adjective pūrṇe. Edition numbering can differ (prior cited comparison 1.129.22). The accompanying gloss explicitly assigns Tulā, Śukla Pañcamī and usually Āśvina; these words are **not** in this root verse. Excluded from computational constraints. |
| [Harivaṃśa CE 24.23](https://indike.org/pramana/in.lit.mahabharata.harivamsa%2Acrit.24.23) | *yasyāṃ sa dharmavid rājā dharmād jajñe yudhiṣṭhiraḥ* | Genealogy, not a natal month. |
| [Bhāgavata 9.22.27](https://vedabase.io/en/library/sb/9/22/27-28/) | *jātā dharmānilendrebhyo yudhiṣṭhira-mukhās trayaḥ* | Births headed by Y; ablative divine parentage, not stars or months. |
| [Viṣṇu 4.20.40](https://www.sanskritsahitya.org/vishnupuranam/4.20) | *dharmavāyuśakrair yudhiṣṭhirabhīmasenārjunāḥ* (normalized word separation) | Genealogy; no dated age or month. |
| [Brahma 14.23](https://indike.org/pramana/in.purana.brahma.14) | *yasyāṃ sa dharmavid rājā dharmo jajñe yudhiṣṭhiraḥ* | Variant dharmo, compared to HV dharmād; neither adds a calendar marker. |
| [Matsya 50.49](https://indike.org/pramana/in.purana.matsya.50) | *dharmādyudhiṣṭhiro jajñe mārutācca vṛkodaraḥ* | Genealogy; no age or month. |
| [Agni 13.9](https://indike.org/pramana/in.purana.agni.13) | *śataśṛṅgāśramapade ... ṛṣiśāpāttato dharmāt kuntyāṃ pāṇḍoryudhiṣṭhiraḥ* | Explicit hermitage name corroborates shared Himalayan site class, no geographic coordinates or natal month. |
| [Agni 274.48](https://indike.org/pramana/in.purana.agni.274) | *dharmādyudhiṣṭhiraḥ pāṇḍorvāyoḥ kuntyāṃ vṛkodaraḥ* | Genealogical cross-link (next verse Rāma in Rohiṇī, **mother's name**); no date. |
| [Devī Bhāgavata 2.6.53–54,58](https://www.satsangdhara.net/devi/devi02-06.htm) | *saṅgamya suṣuve putraṃ prathamaṃ ca yudhiṣṭhiram*; *varṣe varṣe trayaḥ putrāḥ kuntyā jātā mahābalāḥ*; *varṣavarṣāntare jātā* | Distributive locative varṣe varṣe: year after year. Independent textual corroboration of annual cadence, not an exact anniversary or named month. |
| [Devī Bhāgavata 6.25.35–36](https://sa.wikisource.org/wiki/देवीभागवतपुराणम्/स्कन्धः_०६/अध्यायः_२५) | *yudhiṣṭhiro bhīmasenas tathaivārjuna ity api* | Genealogical order only. |
| [Mudgala 3.41.9](https://vishvasa.github.io/purANam/mudgala-purANam/3_mahodara-charitam/41_yudhiShThirakRShNasamAgamaH/) | *tataḥ kuntyāṃ samudbhūto dharmād dharmabhṛtāṃ varaḥ / yudhiṣṭhiro mahābhāgo mantrasāmarthyakāraṇāt* | Parentage; no natal month. |

No original named Y birth-month was found in these witnesses. Search also covered alternate Sanskrit spellings of Āṣāḍha/Śrāvaṇa/Āśvina, janma, age terms, and Garga natal text already in corpus. Searches for Vāyu/Brahmāṇḍa/Pāṇḍavapurāṇa did not produce a verified independent natal-month verse; these are **not certified exhaustively searched**. The 4,179-record local corpus was scanned in full; six explicit name-plus-temporal-word contextual hits (including false positives) are retained in the machine-readable index. It is a targeted name-window index, not a complete Sanskrit morphological concordance; other already reviewed verses lack the name.

## 2. Month discriminator verified over all allowed origins

The native Sun and Moon are evaluated at the same fixed natal local noon; the following true full-moon root is solved by the existing native engine. For Lagadha, enumerate all origin-relative lunation indices feasible in each closed DBM, not just one witness phase. Each cell lies entirely within one bright fortnight (asserted in code).

| Quantity | Branch 2 (96 cells) | Branch 3 (96 cells) |
|---|---:|---:|
| Native Sun | 74.418838–74.459008° Mithuna | 100.261177–100.300824° Karkaṭa |
| Native Moon | 232.652891–233.179407° | 228.773658–229.294911° |
| Native tithi/pāda | Śukla Caturdaśī / Jyeṣṭhā 2 | Śukla Ekādaśī / Jyeṣṭhā 1 |
| Native following full Moon | 256.181523° Pūrva Āṣāḍhā | 284.320856° Śravaṇa |
| Lagadha following full Moon | 255.591398° Pūrva Āṣāḍhā | 284.623656° Śravaṇa |
| Amānta, bright fortnight full-moon naming | Āṣāḍha | Śrāvaṇa |
| Pūrṇimānta, bright fortnight full-moon naming | Āṣāḍha | Śrāvaṇa |
| Sidereal solar sign (not the same as lunar month name) | Mithuna | Karkaṭa |
| Hypothetical independent natal Āṣāḍha witness | 96/96 | 0/96 |
| Hypothetical independent natal Śrāvaṇa witness | 0/96 | 96/96 |

For intercalary month names or a different mansion-based naming convention, this narrow full-moon-name classification would need a separate mapping. No named month was inserted as input.

## 3. Appendix I No. 67, age grammar

[Ādi App I 67.48–50](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm): line 48 *ṣoḍaśābdo yudhiṣṭhiraḥ* is an age compound; line 49 *bhīmasenaḥ pañcadaśe bībhatsur vai caturdaśe* uses locative ordinals (elliptic year); line 50 *trayodaśābdau ca yamau* is dual compound. Line 60 *āyur aṣṭottaraṃ śatam* states lifespan 108, not a date of birth or exact last birthday.

Test all 2³ independent completed/running-year choices for Y/Bhīma/Arjuna, on each SS and VJ year length. Reusing the retained cells, each all-completed interpretation passes all 96 cells per branch per clock; all other seven combinations pass 0 in each branch per clock. Because the original cells were conditioned on completed-age bands, this is a compatibility audit, **not** a global exclusion of mixed-age interpretations in the original 17 families. Exact 16th birthday on arrival and exact 13 years from reception to Vāraṇāvata departure both fail in each clock. It is not justified to replace *ṣoḍaśābda* with an exact birthday. The Devī Bhāgavata annual cadence passes 96/96 in both branches with the same nominal Lagadha year boundaries.

## 4. Precise relative age — computed, not quoted

All bounds use full strict DBMs; Y birth is day zero, clocks not converted to historical years.

| Event | Branch 2 age days | Branch 3 age days |
|---|---:|---:|
| Balarāma birth | 50.939703–51.029816 | 23.938419–24.028539 |
| Kṛṣṇa birth | 422.491467–422.533133 | 395.490183–395.531855 |
| Bhīma birth | 456.005820–456.005823 | 429.004536–429.004545 |
| Arjuna birth | 949.101875–949.143540 | 922.100591–922.142262 |
| Pāṇḍu death (spring, late-event star conditional) | 6140.522875–6168.970830 | 6113.521591–6141.969552 |
| Hastināpura public reception (sunrise + muhūrta) | 6155.786146–6184.803924 | 6128.784862–6157.802646 |
| Vāraṇāvata departure (Phālguna eighth day, Rohiṇī) | 11215.444931–11215.629698 | 11188.443647–11188.628421 |

Public reception identification is conditional (gate arrival versus subsequent reception); textual evidence Ādi 1.117.10,27 and App 67.48–50. Both intervals fit completed age 16; they overlap by 2.016500 days even before any new uncertainty. Pāṇḍu death age envelopes overlap by 1.446677 days; neither has an independent Y age number at that event. Vāraṇāvata [1.133.30](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c133.htm) age bounds have a **26.816511-day gap**. An independently established precise Y age at this event with total symmetric measurement interval width <26.816511 days (half-width <13.408255 days) cannot intersect both envelopes. It could intersect neither; this is a sufficient non-overlap condition, not a proof that such a source exists. In Lagadha units, Y is 30.64329–30.64380 years versus 30.56952–30.57002 years. An age rounded to completed years (30) is insufficient.

## 5. Newly linked astronomical event — Kārttikī departure

- [Āśramavāsika CE 15.1.6](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c001.htm): *cakrus tenābhyanujñātā varṣāṇi daśa pañca ca* — 15 years of conducting affairs with Dhṛtarāṣṭra's authorization.
- [15.19.15](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c019.htm): *manaś cakre mahādāne kārttikyāṃ janamejaya* — intention to give on Kārttikī.
- [15.20.17](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c020.htm): *daśāham evaṃ dānāni dattvā* — ten days of gifts.
- [15.21.1–3](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b15/b15c021.htm): *tataḥ prabhāte*; *kārttikyāṃ kārayitveṣṭiṃ brāhmaṇair vedapāragaiḥ* — morning and Kārttikī ritual prior to departure.
- [Devī Bhāgavata 2.7.15](https://www.satsangdhara.net/devi/devi02-07.htm): *aṣṭādaśaiva varṣāṇi sthitvā tatraiva duḥkhitaḥ / dhṛtarāṣṭro vane yānaṃ prārthayāmāsa dharmajam* — 18 years before requesting forest departure. If the two durations were taken to measure the same endpoints, they differ by 3 years (1,098 VJ / 1,095.776 SS days); even one-year completed-age bands are disjoint. But the CE duration describes consultation, not an explicitly identical endpoint to the request. Do not merge or average them. [Agni 15.1](https://indike.org/pramana/in.purana.agni.15) attests forest departure while Y rules without duration.
- [Bṛhatsaṃhitā 13.3–4](https://sanskritvidya.com/library/brhatsamhita/5): *āsan maghāsu munayaḥ śāsati pṛthvīṃ yudhiṣṭhire nṛpatau*; *ekaikasminn ṛkṣe śataṃ śataṃ te caranti varṣāṇām* — Saptarṣi in Maghā during his rule, 100 years per mansion in this tradition. Not a Moon position or Y natal date. Era-offset half-verse excluded under epoch-free requirement. No Saptarṣi observations were fabricated or computed by the Navagraha engine.

### Conditional numerical test

Appendix 67.52–56, interpreted sequentially after Vāraṇāvata departure, gives 42 years plus two six-month periods before postwar rule; including the separate CE residence year gives 43 years plus 12 lunations. Adding the CE 15-year interval yields 57/58 years plus 12 mean lunations. These are explicit **sensitivity models**; actual event endpoints, overlap and travel intervals are not fixed by the root passages. No forced ten-day relation between the two Kārttikī mentions. Test exact elapsed periods and an extra single year of calendar flexibility, narrow Kārttika naming (following full Moon in Kṛttikā, true Pūrṇimā tithi [168°,180°)); no exact instant or sunrise imposed.

| Hypothesis | Native SS or VJ elapsed-year convention, native sky gate (B2/B3) | Native + VJ sky gate |
|---|---:|---:|
| 57 years + 12 lunations, exact | 0/96 · 0/96 | 0 · 0 |
| Same, +0–1 year | 0/96 · 0/96 | 0 · 0 |
| 58 years + 12 lunations, exact | 0/96 · 0/96 | 0 · 0 |
| Same, +0–1 year | 96/96 · 96/96 | 0 · 0 |

In the last sensitivity alone, native-only Kārttikī-compatible Y age is **33015.594817–33016.559295 d** (90.20654–90.20918 VJ years) in B2 and **32988.593533–32989.558017 d** (90.13277–90.13540) in B3. These are derived ages, not an attested age of 90. Joint clock rejection is model-specific (the VJ mean calendar is not the true lunar ephemeris; narrow month naming and elapsed-period hypothesis are optional). Exact and flexible tests never prefer one branch.

## 6. Decision and reproducibility

The two branches remain structurally underdetermined. All closed DBM projections without Y birth match exactly (96 pairs, zero matrix residual and identical strictness). Hence adding astronomy of other individuals or later events without an independent age-to-Y link cannot distinguish them within these cells. The evidence required is an independent root natal month or a relative-age marker precise enough to discriminate the envelopes, or an independent constraint reopening the phase families. No year, no selected branch by a residual weighting, and no constant changes. Other known contradictions (literal three-month offsets, five classical exaltations, exact annual spacing and lifespan closure) remain in the preceding reports.

Run:
```sh
python scripts/restore_archives.py
(cd engine && sh build_dbm.sh && python yudhisthira_month_age_audit.py)
python scripts/build_precise_astro_register.py
```

[Results](../engine/derived/yudhisthira_month_age_audit/results.json) · [Cell ledger](../engine/derived/yudhisthira_month_age_audit/cells.csv) · [Context hit ledger](../engine/derived/yudhisthira_month_age_audit/corpus_hits.csv) · [Trace](../engine/derived/yudhisthira_month_age_audit/audit.log).
