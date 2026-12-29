# Yudhiṣṭhira: independent relative chronology and branch identifiability

Planetory Software · 25 December 2026. Follow-up to [Yudhiṣṭhira birth tithi/pāda](Yudhisthira_Birth_Tithi_Audit.md). No historical year, 125-year lifespan, ephemeris substitution, commentary-derived computation or planetary-constant adjustment. The current 192 correlated conditional cells are the input, not a claim of globally exhaustive trajectories.

## 1. Main result: exact projection equivalence

The 192 archived `fixed48_local_day_native_varana` cells were authenticated by the preceding witness archive SHA-256. Every closed DBM was re-closed with the same native DBM implementation. In each of 24 site/mode/month groups, delete only variable index 1 (Yudhiṣṭhira's birth) from both the closed upper-bound matrix and its strictness matrix. Match complete projected matrices one-to-one.

- 96/96 Branch 2 cells have an exactly identical Branch 3 projected counterpart.
- Maximum matrix-element difference: **0 civil days**; strict/open flags identical.
- Balarāma, Kṛṣṇa, Bhīma, Arjuna, VJ origin, public reception, goddess birth, Pāṇḍu death and Vāraṇāvata departure all remain in the projection.

For closed difference-bound matrices, this is exact projection to the retained variables. Any additional constraint solely on those other variables has the same intersection with both branches. Thus further unrelated later astronomy cannot resolve the two Y birth choices. A restriction on Y's natal sky or an independently constrained Y-to-event age/duration is needed. This is a structural statement about the archived conditional model, not proof that every possible historical chronology is identical.

## 2. Birth month inferred from next actual full moon

| Output | Branch 2 | Branch 3 |
|---|---:|---:|
| Native Sun at Y birth | 74.418838–74.459008° (Mithuna) | 100.261177–100.300824° (Karkaṭa) |
| Native Moon at Y birth | 232.652891–233.179407° | 228.773658–229.294911° |
| Nakṣatra / pāda | Jyeṣṭhā 2 | Jyeṣṭhā 1 |
| Native tithi | Śukla 14 | Śukla 11 |
| Next actual full-moon lunar longitude | 256.181523° | 284.320856° |
| Next full-moon nakṣatra | Pūrva Āṣāḍhā | Śravaṇa |
| Corresponding next full-moon VJ witness longitude | 255.591398° | 284.623656° |
| Derived lunar-month identification (full-moon naming rule) | Āṣāḍha | Śrāvaṇa |
| Time from exact noon to start of Pūrṇimā tithi (E=168°) | 0.789086–0.830751 d | 3.264252–3.305924 d |
| Time to full Moon (E=180°) | 1.789984–1.831649 d | 4.226157–4.267829 d |

Month labels are **derived** under full-moon naming, not independently attested natal month words. Both birth phases are bright so the usual amānta/pūrṇimānta difference does not change which full moon is associated with that bright fortnight. Do not extend this to all intercalary month naming conventions. Branch 2 is closer to the alternate pūrṇe reading, but needs about 19–20 hours (47–50 ghaṭikās) just to enter Pūrṇimā tithi, outside the tested central-day interval; Branch 3 needs about 78–79 hours. No rounding or small birth-time margin admits either. Neither is thereby a verified natal date.

## 3. New independent Y-to-Duryodhana/Bhīma chain

Root [Ādi 1.107.9–12,15,22,24](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c107.htm):

- 1.107.9: *saṃvatsaradvayaṃ taṃ tu gāndhārī garbham āhitam / aprajā dhārayām āsa tatas tāṃ duḥkham āviśat* — two years of pregnancy.
- 1.107.10: *śrutvā kuntīsutaṃ jātaṃ bālārkasamatejasam* — after hearing that Kuntī's son had been born.
- 1.107.12c: *dvivarṣasaṃbhṛtāṃ kukṣau tām utsraṣṭuṃ pracakrame* — repeats two years.
- 1.107.15a: *jyeṣṭhaṃ kuntīsutaṃ jātaṃ śrutvā ravisamaprabham* — eldest Kuntī son, i.e. Yudhiṣṭhira.
- 1.107.22: *śaśāsa caiva bhagavān kālenaitāvatā punaḥ / vighaṭṭanīyāny etāni kuṇḍānīti sma saubalīm* — after this much time again. The nearest explicitly quantified duration is two years; etāvatā does not itself repeat the number. A parallel vulgate, [1.129.41](https://book.yugala.org/mahabharata/1/129/41), also uses etāvatā punaḥ.
- 1.107.24c: *janmatas tu pramāṇena jyeṣṭho rājā yudhiṣṭhiraḥ* — Y older by birth.
- Apparatus *1142.1–2 after 1.107.24: *yasminn ahani durdharṣo jajñe duryodhanas tadā / tasminn eva mahābāhur jajñe bhīmo 'pi vīryavān*; [CE 1.114.14](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c114.htm) likewise: *yasminn ahani bhīmas tu jajñe bharatasattama / duryodhano 'pi tatraiva prajajñe vasudhādhipa*. Same day, not same clock time.

1.114.1 additionally places Kuntī invoking Dharma after Gāndhārī's pregnancy had been established a year. It is not an exact count after Y birth. 1.107.34 has *māsamātreṇa* for the other Kaurava births, not a Y–D interval.

The engine calculated Hastināpura sunrise-to-next-sunrise day bounds containing Bhīma's Himalayan local noon. This broad day model is a sensitivity, not a proven ancient vāra convention. In the literal two-year repeat hypothesis, Gāndhārī receives news no earlier than Y's birth, then the second duration begins, so Y→D cannot be shorter than that repeat. Even use the shortest of the tested year units (12 VJ lunations; two such years = 708.387097 d, shorter than two solar years).

| Result | Branch 2 | Branch 3 |
|---|---:|---:|
| Y→Bhīma (actual native noons) | 456.005820–456.005823 d | 429.004536–429.004545 d |
| Y→Duryodhana (same sunrise-day window) | 455.720869–456.762928 d | 428.719585–429.761651 d |
| Minimum shortfall from shortest literal two-year repeat | 251.624 d | 278.625 d |
| Two-year recurrence, even with nonnegative news lag | 0/96 | 0/96 |
| One-year minimum sensitivity (not an explicit second duration) | 96/96 | 96/96 |

Conclusion: do not assume the ambiguous demonstrative means two years and then prefer the less bad residual. This reading eliminates both. An unquantified duration preserves both.

## 4. Annual birth cadence and year-long vrata

[Ādi 1.115.21](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c115.htm) *anusaṃvatsaraṃ jātā api te kurusattamāḥ* and Appendix I 67.45 *ekavarṣāntarās tv evaṃ parasparam ariṃdamāḥ*. Vulgate [1.133.25](https://book.yugala.org/mahabharata/1/133/25) additionally uses the five-years simile *pāṇḍuputrā vyarājanta pañcasaṃvatsarā iva*. Succession in named/calendar years is weaker than exact same-date annual spacing.

| Exact one-year hypothesis | Unit days | Branch 2 residual d | Branch 3 residual d |
|---|---:|---:|---:|
| SS mean sidereal year | 365.258756 | +90.747 | +63.746 |
| VJ year | 366 | +90.006 | +63.005 |
| 12 VJ lunations | 354.193548 | +101.812 | +74.811 |
| 13 VJ lunations | 383.709677 | +72.296 | +45.295 |

All four exact anniversary tests return 0/96 in both branches. Nominal successive year labels were already checked in the prior solver. Branch 3 is the smaller annual residual, while Branch 2 is closer to Pūrṇimā and the literal two-year reading: there is no textual authority to weight one of these incompatible exact hypotheses and pick a branch.

Ādi 1.114.19c: *dideśa kuntyāḥ kauravyo vrataṃ sāṃvatsaraṃ śubham*; 1.114.22–27 subsequent sequence. Bhīma→Arjuna = 493.096055–493.137717 d, the same in both branches, i.e. after a full-year vrata there is 127.096–127.879 d of residual time under the exact year sensitivity. No explicit further gestational duration from this verse is assigned. Both 96/96 pass the one-year minimum.

## 5. Vāraṇāvata additional calendar markers

- [Ādi 1.134.11](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c134.htm): *daśarātroṣitānāṃ tu* — ten nights after arrival before a new residence.
- [Ādi 1.135.4](https://enjoylearningsanskrit.com/scriptures/mahabharata/book-1/chapter-135/verse-4/): *kṛṣṇapakṣe caturdaśyāṃ rātrau* — intended dark 14th night (future statement, not an observed tithi of subsequent occurrence).
- [Ādi 1.136.1](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c136.htm): *parisaṃvatsaroṣitān* — after residing a full year.
- [Ādi 1.137.18](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c137.htm): *vijñāya niśi panthānaṃ nakṣatrair dakṣiṇāmukhāḥ* — nocturnal stellar navigation; no named mansion.

Conditional experiment: test a dark-Caturdaśī night (E∈[336°,348°)) during the mean lunation following 366 days from Vāraṇāvata departure, or following 376 days (including ten-night offset). No exact travel time is inferred; the Hastināpura horizon is only a proxy. Exact DBM intersections with SS roots, actual nighttime intervals and VJ linear phase windows.

| Hypothesis | Native SS feasibility, each branch | Native and VJ joint, each branch | Native elapsed days from prior departure |
|---|---:|---:|---:|
| 366 d + within one lunation | 96/96 | 0/96 | 374.122–375.281 |
| 376 d + within one lunation | 96/96 | 0/96 | 403.798–404.998 |

Neither is a hard historical rejection: the verse is predictive, year origin and travel days are not fixed, VJ is an independent mean calendar, and the time horizon is conditional. The event signatures are identical on both branches.

## 6. Independent lifespan closure — Appendix I

Appendix I 67.48–60, parallel vulgate [Ādi 1.134.3–9](https://book.yugala.org/mahabharata/1/134/9): 16-year Y at arrival, 13-year residence, subsequent half-year/year intervals, 23 years, 12+1 years, 36 years, six months; 108-year total. The same vulgate 1.134.10 instead confirms the **three-month** K→A and B→K offsets. It does not resolve the earlier contradiction by changing either three to fifteen months.

Arrival ages in the retained cells are 16.819–16.898 VJ years (Branch 2) and 16.745–16.825 (Branch 3). Reception→Vāraṇāvata departure in both: 5030.683–5059.802 days (13.745–13.825 Lagadha years). Neither exact 13 SS years nor exact 13 VJ years intersects the archived departure cells. Their prior 13-to-14-year interval gate must be recognized as a conditional interpretation.

Test literal sequential periods remaining after the departure; allow SS/VJ year range, six-month periods as 6 VJ mean lunations. This is a **closure sensitivity** only. The text does not guarantee that the periods have non-overlapping endpoints or that every period begins at the event used in the existing solver.

| Duration model | Branch 2 cells consistent with completed age 108 | Branch 3 | Minimum overrun beyond age 109 (B2/B3) |
|---|---:|---:|---:|
| One year residence + sequential durations, 79 years + 18 lunations after departure | 0/96 | 0/96 | 708.177 / 681.176 d |
| One year residence, two six-month periods overlap, 79 years + 12 lunations | 0/96 | 0/96 | 531.080 / 504.079 d |
| Same, treating 36th year as 35–36 elapsed | 0/96 | 0/96 | 165.821 / 138.820 d |
| Omit separate residence year, overlap and ordinal 36th-year sensitivity | 96/96 | 96/96 | 0 / 0 d |

The last case is a mathematical relaxation, not a recovered narrative chronology. CE [Mausala 16.1.1](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b16/b16c001.htm) uses *ṣaṭtriṃśe tv atha saṃprāpte varṣe*, an ordinal 36th year, unlike the literal Appendix duration. An ordinal reading alone still cannot fix the current strict sequential lifespan closure.

Further cross-text logical conflict: [Mahāprasthānika 17.1.1–2](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b17/b17c001.htm) places Y’s final journey after K’s passing. If Y dies while aged 108 and is older than K, K's earthly duration must be shorter than Y's. In the actual retained cells the most permissive upper limit is 107.846 VJ years (B2) or 107.919 (B3). Bhāgavata 11.6.25 (125 autumns since divine descent into the Yadu lineage) cannot simultaneously be treated as a literal elapsed human duration from birth alongside that Appendix lifespan and trajectory. No 125-year exact lifespan or terminal year was used for fitting; this is a comparison of mutually conditional readings.

## 7. Later shared astronomical events registered, not forced

- [Aśvamedhika 14.71.4](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c071.htm): *caitryāṃ hi paurṇamāsyāṃ ca tava dīkṣā bhaviṣyati* — Caitra full moon for the consecration, 14.72.1 narrates the appointed rite.
- [14.86.4](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c086.htm): *dvādaśīṃ māghapākṣikīm / iṣṭaṃ gṛhītvā nakṣatram* — Māgha fortnight Dvādaśī and preferred nakṣatra, **unnamed**. 14.86.8 mentions Māgha full moon at hand and a month remaining. No Puṣya in that root line.
- [14.88.4](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c088.htm) both Kṛṣṇa and Balarāma attend. Useful cross-corpus synchronism, no Y-specific exact age. No unique natal discriminator.
- Mausala 16.1.5: qualitative solar/lunar halos, no named mansion or tithi; not a unique eclipse.

## 8. Disposition and reproducibility

No unique trajectory or historical year has been proved. Explicit text conflicts are not repaired by choosing a date or changing constants. Both earlier CE-compatible Y birth choices remain conditional; additional literal duration hypotheses can eliminate both. The derived month contrast is the strongest target for a new independent root-text search (Āṣāḍha versus Śrāvaṇa), not evidence of one by itself.

24 additional source records with exact Sanskrit, separate interpretations, role and URL are included in the [precise stellar/calendar register](Precise_Astronomical_Reading_Register.md) (596 records; existing 4,179 source records remain intact). No exhaustive claim for all extant manuscripts; the later Aśvamedha markers lack an independently constrained birth-age link and have not been assigned a synthetic date.

Run from repository root:
```sh
python scripts/restore_archives.py
(cd engine && sh build_dbm.sh && python yudhisthira_linked_event_audit.py)
python scripts/build_precise_astro_register.py
```

[Results](../engine/derived/yudhisthira_linked_event_audit/results.json) · [192-cell ledger](../engine/derived/yudhisthira_linked_event_audit/cells.csv) · [Trace](../engine/derived/yudhisthira_linked_event_audit/audit.log). Frozen kernel hashes verified unchanged; no UI deployment changes.
