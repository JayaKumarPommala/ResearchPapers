# Birth-location and later-event chronology audit

**Result:** both previously preferred branches of frozen phase family 5 (`391:-1:42692305`, combination A) remain feasible at all 24 sampled Himalayan coordinate pairs under the conditional native-only late-star and elapsed co-birth interpretation. No unique trajectory or historical year is established. Stricter daylight/sunrise interpretation of the Vāraṇāvata departure eliminates **both**, not just one. The original native planetary and Lagadha kernels, archived phases, native obliquity, nominal-year and conditional node-exaltation hypotheses are unchanged.

## 1. Evidence-weighted geography

| Person/event | Sanskrit root witness | Grammatical/geographical consequence | Coordinates used (illustrative modern proxy, degrees N/E) |
|---|---|---|---|
| Kṛṣṇa | Garga 4.5.19 `mathurāyāṃ yadoḥ pure`; BhP 10.1.27–28; 10.3.47–51; ViP 5.3.16 | Locatives place birth in Mathurā, not at foster home; the subsequent travel crosses to Vraja | 27.49, 77.67 (existing reference) |
| Balarāma | BhP 10.2.7 `rohiṇī ... āste nanda-gokule`; 10.2.8 `rohiṇyā udare sanniveśaya`; Garga 1.10.25–28 `atha vraje ... vibhāsayan nandagṛham` | Rohiṇī already resides in Nanda's Gokula; transfer to her womb; Garga birth episode locative Vraja. Garga 1.10.32 also says `jāto 'yaṃ mathurāpure`, so earlier origin and literal alternate reading must be flagged, not silently equated. | 27.44, 77.72 (Gokul/Vraja proxy); Mathurā sensitivity at 31/80 |
| Yogamāyā | BhP 10.2.9 `yaśodāyāṃ nanda-patnyām`; 10.3.47; Garga 1.11.43 `vraje nandapatnyāṃ` | Distinct Vraja birth; shared night on two local horizons | same Vraja proxy |
| Yudhiṣṭhira, Bhīma, Arjuna | CE Ādi 1.110.42–45 route, 1.111.5; 1.114.37 `śataśṛṅganivāsinām`; 1.117.20–25; apparatus 1200.4 `śataśṛṅge nagottame`; Virāṭa 4.39.14 `jāto himavataḥ pṛṣṭhe` | Śataśṛṅga hermitage/Himalayan setting. `himavataḥ` genitive with `pṛṣṭhe` locative describes place, not latitude or elevation. Do not assign a particular modern peak. | shared site grid lat 27,29,31,33,35,37; lon 75,80,85,90 |
| Pāṇḍu death | CE Ādi 1.116.1–2 `parvate ... madhumādhave`; *1245.1–5 | same mountain setting; spring/age/recitation linked conditionally | same shared Pāṇḍava-site grid |
| Public reception | CE Ādi 1.117.4–10, 27; App. I 67.48–50 | Hastināpura; city reception is a subsequent event after reaching gate in verse 8 | 29.16, 78.02 |
| Vāraṇāvata departure | CE Ādi 1.133.30, `prayātāḥ` before `vāraṇāvatam āsādya` | Departure from Kuru capital; not arrival at Vāraṇāvata | Hastināpura proxy |

Route cross-check: [GRETIL Ādi 1.110](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c110.htm), [1.111](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c111.htm), [1.117](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c117.htm), [1.107](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b01/b01c107.htm). Other witnesses from [stored full research-range corpus](Complete_Sanskrit_Research_Corpus.md). Coordinates are deliberately illustrative, not derived from quoted words. No modern site identification of Śataśṛṅga, route distance, elevation or mountain horizon was authenticated. All horizons remain the ideal spherical ones inherited in the engine.

## 2. New event links

- Ādi 1.117.10 `muhūrtodita āditye ... niryayuḥ puravāsinaḥ`: a temporal locative construction; the townspeople come out after the Sun has been risen a muhūrta. This identifies public reception, **not** an explicitly timed arrival at the city gate. Model tests exact sunrise + 48 minutes, sunrise + one fifteenth of daylight, and first 48-minute window; connecting age-at-arrival to public reception is conditional.
- Ādi 1.117.27 `itaḥ saptadaśe 'hani`: deictic seventeenth day. Test inherited elapsed 16–17 days and new inclusive local sunrise-date index −16, allowing events to have differing longitude. The date label is not an exact elapsed-duration assertion.
- Ādi *1245.1–5 `pūrṇe caturdaśe varṣe ... uttaraphalgunyāṃ pravṛtte svastivācane ... tasmin kāle`: completed fourteenth year; Uttara Phalgunī at the recitation, with death episode in same contextual interval. Daylight recitation is an additional sensitivity, not an explicit hour. Exact 14-year anniversary bracket [14 SS solar years, 14 VJ years] tested independently. No inferred pregnancy duration or travel speed.
- Ādi 1.133.30 `aṣṭame 'hani rohiṇyāṃ prayātāḥ phalgunasya te`: eighth day (not expressly `tithau`), Rohiṇī locative, past participle `prayātāḥ` (set out), subsequent arrival. Test eighth tithi at departure, daylight departure, and tithi present at local sunrise independently. The 13-year residence remains a conditional elapsed departure bracket rather than a textual precise instant.
- Ādi 1.114.14 `yasminn ahani ... tatraiva`: same day Bhīma and Duryodhana; not same clock time, site or nakṣatra. Ādi 1.107.9–12 gives Gandhārī two years of pregnancy, hearing of Kuntī's son's birth; 1.107.22 `kālenaitāvatā` refers to an interval without a new independent astronomical measurement. This cannot set an exact natal gap without additional witness assumptions. The distinct vulgate duration is not imported.
- Appendix I 67.61–62 `tribhir māsaiḥ` still cannot be equated to approximately 371.53 or 526.6 days. Garga five-classical-exalted gate and strict central shared-muhūrta gate remain rejected from prior audits. No new site information replaces those tests.

## 3. Computation and verification

The thin `SitePhase` adapter inherits all phase/planet functions and changes only the site geometry (`theta`, `loc`, `hclock`, solar event root). Longitude is relative to the old Mathurā meridian, not a reset of ahargaṇa. Recompute Y/H true local noon, B midday/Libra/weekday-compatible cells, A daylight and exact optional joint Phalgunī cusp, K lunar upper-limb root, D's shared night using the two local horizons. Rerun all family-5 birth cells, including the formerly eliminated Branch 1, rather than shifting fixed birth witnesses. `DBM` interval closure retains correlation between events. No new planetary constant, model calibration, calendar year, ephemeris or commentary.

Control at original geometry reproduces 26 base, 18 local-night/15 co-birth, 6 exact-junction cells. Site adapter equals old geometry at original coordinates, and all nine geocentric graha outputs are bit-identical at identical instants for geographic test sites. Quarter-minute B partition; one-minute corner checks and alternate B site in regression.json. Native eclipse/parallax physics, terrain, refraction, and true stellar coordinates beyond existing sector representation are not independently certified. Counts describe correlated cells across sampled locations, not separate births, probabilities or global branch coverage. All original kernel hashes unchanged. The inherited `PhaseModel` is an archived relative phase construction rather than the dated `Native` model; no claim of independent historical certification.

| Stage | Total cells across 24 samples | Locations retaining | Branches |
|---|---:|---:|---|
| Base births | 516 | 24 | multiple before exact cusp |
| Elapsed local night/15 sister gate | 420 | 24 | multiple before exact cusp |
| Both-clock exact Arjuna cusp | 144 | 24 | 1, 2, 3 |
| Original elapsed later-event + native Vāraṇāvata | 96 | 24 | 2, 3 |
| Fixed 48-min Hastināpura reception + local seventeenth day + native late star | 192 | 24 | 2, 3 |
| Above with daylight death/recitation | 144 | 24 | 2, 3 |
| Above fixed reception plus native Vāraṇāvata (without daylight death restriction) | 192 | 24 | 2, 3 |
| Seasonal-muhūrta or first-48-min reception, native late star | 192 each | 24 | 2, 3 |
| Fixed reception + joint VJ and SS late star | 0 | 0 | none |
| Tight 14-year anniversary, native late star | 0 | 0 | none |
| Native Vāraṇāvata and daylight departure or eighth tithi at local sunrise | 0 | 0 | none |

Archive comprises 1,008 correlated witness records with full matrices and strict flags; exact counts differ for each named gate. Additional departure output counts 192 death-only and 192 departure-bearing input cells (384 combined); strict 14-year restriction applied to former, departure gates to latter. The 192 departure-bearing cells have one common native interval, relative day `[10792.9447856072,10793.0878873721)`, local apparent 22:36:48–02:02:49. At next sunrise (06:47:11) elongation is 88.02847°, Moon 55.87265° outside Rohiṇī. Prior sunrise elongation 76.28780°, Moon 43.11144°. Literal daytime/ sunrise-eighth departure fails across all sampled branches; night departure can be consistent only under eighth tithi at the event, not the sunrise-day rule. Not a reason to select a branch. Apparatus duration and calendar assumptions remain conditional.

## 4. Representative same-site trajectories

31°N, 80°E is a grid sample, not a claim for historical Śataśṛṅga. Both branches below satisfy the fixed 48-min morning public reception, local sunrise-date seventeenth day, native late star and broad native Vāraṇāvata event without daylight restrictions. Day zero Yudhiṣṭhira, days elapsed:

| Birth | Branch 2 | Branch 3 |
|---|---:|---:|
| Yudhiṣṭhira | 0 | 0 |
| Balarāma | 50.977816 | 23.976534 |
| Kṛṣṇa | 422.505356 | 395.504074 |
| Bhīma | 456.005821 | 429.004539 |
| Arjuna | 949.115763 | 922.114481 |

Across grid: Y→B 50.939703–51.029816 or 23.938419–24.028539 days; B→K 371.503316–371.551764; K→H 33.472691–33.514353; H→A 493.096055–493.137717. Y branches differ by about 27.0013 days (one lunar sidereal cycle). Their Y Moon spans 232.652891–233.179407° or 228.773658–229.294911°; both Jyeṣṭhā. Jupiter at Bhīma local noon 65.6296–69.3643° altitude (zero-latitude approximation). No differential stellar pāda is explicitly supplied by the natal text. The common B/K/H/A trajectory stays tied to the same native phase family; differing Y birth-day choices do not create a second Kṛṣṇa birth phase.

**Disposition:** retain both branches. A precise additional independent constraint specifically linking Yudhiṣṭhira to another event (not a heuristic preference or tuned location) is needed to decide. No BCE date and no exact coordinate of Śataśṛṅga can be derived here. Twins remain deferred.

## 5. Reproduce

```sh
python scripts/restore_archives.py
(cd engine && sh build_dbm.sh && python location_linked_trajectory.py && python location_departure_audit.py)
```

`engine/derived/location_linked_trajectory/` contains `grid.csv`, `results.json`, audit log, departure sensitivity and regression output. Full DBM witness archive is split ASCII base64 gzip parts with a lossless SHA-256 manifest; `location_departure_audit.py` also reads the parts when raw JSON is not present. All prior source and kernel files are preserved. The live HTML has not been updated by this computational audit.
