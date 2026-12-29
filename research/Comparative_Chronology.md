# Comparison of existing researchers — alternative Kṛṣṇa chronologies

This comparative register distinguishes an author's published or reported hypothesis from our native forward evaluation, and from the independent phase-family search. No researcher date is used as an input to the epoch-independent birth solver. All dates below are BCE; a civil-calendar convention is not assumed for a published label unless documented.

## Overview of proposals

| Researcher | Birth date / range proposed | Departure date proposed | Method and source quality |
|---|---|---|---|
| B.V. Raman | Midnight 19/20 July 3228 BCE | 18 February 3102 BCE | Textual chronology then horoscope reconstruction; published chart in Notable Horoscopes |
| B. Suryanarain Rao | Śrīmukha cyclic year, Śrāvaṇa dark Aṣṭamī, Rohiṇī, midnight | Kali begins shortly after death, as reported by Raman; no separate exact date established here | Royal Horoscopes, quoted by Raman; traditional planetary configuration |
| Cyril Fagan | 4 July 3251 BCE | February 3125 BCE | Astronomical search 4000–2000 BCE, reported by Raman; original search tables unavailable |
| Arun K. Bansal | 21 July 3228 BCE | 18 February 3102 BCE, 14:00 reported | Leo Gold and Palm software, backward chronological anchor; Outlook interview (2004) |
| Swami Gyananand Saraswati | 21 July 3227 BCE | 18 February 3102 BCE, 14:27:30 reported | Scriptural chronology and astrology software; conference reported in Times of India (2004) |
| N.S. Rajaram | Life broadly within 3200–3000 BCE, not a precise birth date | Not precisely established | Literary, generational and seasonal-precessional arguments; author essay |

These proposals have different evidence types. The two 2004 press reports and the traditional 3102 BCE chronology are not independent empirical confirmations of one another. None supplies a contemporaneous observed birth chart.


### How the independent residual checks are scored

Every precise date below is evaluated at local apparent midnight in Mathurā with the frozen native Siddhānta kernel (table jyā, full manda and śīghra, inherited origin and ayana) under two explicit civil-label branches. They are separated by 26 days. No date is substituted into the epoch-free solver. A value marked “miss” is the minimum angular distance to the requested half-open interval; zero is inside or exactly on an excluded endpoint (the simultaneous-pass calculation uses strict half-open membership). The five gates are Sun 120–150°, Rohiṇī 40–53°20′, dark Aṣṭamī 264–276°, Harṣaṇa 173°20′–186°40′ and Vṛṣabha lagna 30–60°. Only the dark phase and season are direct narrative markers in the relevant narrative witnesses; Rohiṇī is an identification/apparatus gate, and yoga/lagna/Wednesday are separately tiered Garga gates. No author is presumed to have used those later constraints.

For sensitivity, 97 equally spaced one-minute evaluations from −48 to +48 min (±one muhūrta) show the smallest individual miss and count simultaneous angular hits. These are samples, not proof of continuous-time infeasibility between samples. Rise offsets are roots nearest apparent midnight searched across ±0.65 days, with separate geocentric, topocentric centre and upper limb definitions from the existing engine. Actual astronomical weekday is determined by the inherited sunrise day convention, not by midnight date text. A zero joint count is a model-comparison result, not a proof that Kṛṣṇa did not live in that year. Reproduce using `python scripts/audit_researcher_claims.py`; [all eight branches, individual angles and offsets](engine/derived/researcher_gate_diagnostics.csv).

## 1. B.V. Raman — 19/20 July 3228 BCE

<!-- AUTHOR_CHART Raman -->

Source: *Notable Horoscopes*, introduction and chapter I, printed pp. 1–5; [scan of the book](https://archive.org/download/NotableHoroscopesBVR/Notable%20Horoscopes.pdf). Raman regards the chart as speculative. He reads Bhāgavata 10.3 as Prajāpati's mansion (Rohiṇī), cites Viṣṇu Purāṇa and Harivaṃśa for the rainy-season dark eighth and rising Moon, uses the 125-year duration and traditional Kali epoch, and counts backwards to the 126th year. The birth is labelled Śrīmukha; his zodiac adjustment is 50°40′, conventionally subtracted from his nirayaṇa values to obtain his sāyana frame. The root texts and recensional alternatives are reviewed in the [Sanskrit register](#texts); these layers are not all equivalently authoritative.

| Graha | Raman's chart (nirayaṇa) | Native July 20 Julian diagnostic ° | Signed native minus Raman ° |
|---|---|---|---|
| Sun | 139°48′ | 149.2921 | +9.4921 |
| Moon | 47°42′ | 51.0945 | +3.3945 |
| Mercury | 152°48′ | 169.0391 | +16.2391 |
| Venus | 102°54′ | 186.1283 | +83.2283 |
| Mars | 91°06′ | 113.1922 | +22.0922 |
| Jupiter | 148°54′ | 150.5106 | +1.6106 |
| Saturn | 224°42′ | 256.7896 | +32.0896 |
| Rāhu | 106°24′ | 90.3606 | −16.0394 |
| Ketu | 286°24′ | 270.3606 | −16.0394 |
| Lagna | 50° | 75.7703 | +25.7703 |

Seven-classical-body raw RMS = 35.481753°. The native Moon lies in Rohiṇī, but dark Saptamī rather than Aṣṭamī, and lagna is Mithuna rather than Vṛṣabha at local apparent midnight on the assumed Julian date. Removing the Sun's shared rotational displacement leaves Venus +73.7361°, Saturn +22.5975°, Moon −6.0977°. Calendar conversion, ordinary rounding, jyā interpolation and the 48-minute natal-time margin do not explain these differences. Full correction-stage values and Gregorian-label sensitivity are in the [residual audit](#residuals). No bīja or sign reversal was introduced. A secondary chart catalog [Astro-Databank](https://www.astro.com/astro-databank/Krishna) separately notes that its chart is speculative and that its recomputation changes some placements; it is not a substitute for our native engine.

### Technical adjudication

The numerical disagreement is not a single ayanāṃśa mismatch: a common zodiac rotation shifts all longitudes together, but the Moon–Sun elongation and Venus–Sun separation are invariant. Raman's Venus–Sun separation is −36.9°; the native value is +36.836°, a change of side of the Sun. Their approximately 73.736° solar-relative difference cannot be eliminated by a uniform sign offset. The native Venus at 186.128° also conflicts with Raman's Cancer placement. Saturn differs by +32.090° raw; Jupiter's +1.611° is much smaller. The selected initial phase, epoch mapping, source horoscope algorithm or chart transcription would need an independently documented explanation; none is identified by simply moving the birth time. The reference chart's very-large imposed ayana and back-count from the Kali date are not direct text observations. The text's autumns are not a day-precise lifespan, and 3228 versus 3227 is a year-label disagreement sensitive to inclusive counting. Two civil calendar readings and the midnight margin are checked below; neither reproduces the chosen conjunction of gates.

Additional source check: Raman cites Matsya Purāṇa 271.51–52 as a same-day Kali-onset witness. The retrieved Yugala and Dharmasthan chapter 271 witnesses contain 30 verses; the cited numbering could not be authenticated. It is therefore excluded from computation pending the actual edition. Bhāgavata 12.2.33 and Viṣṇu 4.24.32 independently support the same-day relation, not its civil-year label.

**Disposition:** Retain Raman as an exceptionally useful published numerical benchmark, not a successful round trip of the native kernel. A future verification requires the original calculations or an independently justified historical model; don't tune constants to his chart.

| Constraint | Julian midnight ° / miss ° | Gregorian midnight ° / miss ° | Best miss within ±48 min J / G ° |
|---|---|---|---|
| Sun | 149.292 / 0.000 | 174.867 / 24.867 | 0.000 / 24.834 |
| Moon | 51.094 / 0.000 | 35.264 / 4.736 | 0.000 / 4.334 |
| Aṣṭamī | 261.802 / 2.198 | 220.397 / 43.603 | 1.823 / 43.234 |
| Harṣaṇa | 200.387 / 13.720 | 210.131 / 23.464 | 13.281 / 23.030 |
| Vṛṣabha lagna | 75.770 / 15.770 | 98.162 / 38.162 | 3.242 / 27.199 |

| Time/weekday | Julian | Gregorian |
|---|---|---|
| Sunrise reckoning | Saturday | Thursday |
| Geocentric Moonrise vs midnight (min) | -83.450 | -229.968 |
| Topocentric centre rise (min) | -79.454 | -226.148 |
| Upper-limb rise (min) | -80.644 | -227.286 |
| Simultaneous angular passes / 97 samples | 0 | 0 |

## 2. B. Suryanarain Rao — Śrīmukha

<!-- AUTHOR_CHART Rao -->

Raman, pp. 4–5, attributes to Rao's *Royal Horoscopes* the elapsed Dvāpara interval 863,874 years, 4 months and 22 days, and the natal descriptors Śrīmukha, dark Aṣṭamī of Śrāvaṇa, Rohiṇī and midnight. This is a traditional reckoning; a 60-year cyclic name repeats and is not by itself an absolute year.

| Graha | Rao's chart according to Raman | Fagan alternative reported in the same footnote |
|---|---|---|
| Sun | Siṃha | Siṃha |
| Moon | Vṛṣabha | Vṛṣabha |
| Mercury | Kanyā | Siṃha |
| Venus | Siṃha | Siṃha |
| Mars | Vṛścika | Meṣa |
| Jupiter | Kanyā | Kanyā |
| Saturn | Kumbha | Kumbha |
| Rāhu | Tulā | Tulā |
| Ketu (antipodal inference) | Meṣa | Meṣa |
| Lagna | Vṛṣabha | Vṛṣabha (reported configuration, exact time unknown) |

Raman explicitly considers Rao's assigned placements inconsistent with the reported natal date. The Fagan result was an attempt to find a year with the slow-planet and node configuration; it changes Mercury and Mars. Rao's original edition, calendar and complete numerical horoscope must be authenticated before assigning degree-level residuals. His phrase about Kali following death does not fix a duration or an exact departure day.

### Technical adjudication

Rao's reported sign constraints allow a Moon–Sun dark-quarter geometry, but a sign is 30° wide. Sun in Siṃha plus Moon in Vṛṣabha allows elongation 240°–300°; Aṣṭamī and Rohiṇī occupy only a subset. Mercury in Kanyā with Sun in Siṃha can satisfy the elongation limit only for a restricted boundary region; Venus in Siṃha need not violate proximity to the Sun. Jupiter in Kanyā and Saturn in Kumbha are different from a Karkaṭa/Tulā branch in the common-trajectory search; neither pair is stated by the core natal texts. The stated Śrīmukha year repeats every 60 years; without a separately observed phase or linked chronological anchor it does not identify a unique year. Rao's elapsed Dvāpara count itself depends on yuga chronology. The comparative Fagan sign list substitutes Siṃha for Mercury and Meṣa for Mars; differences are not an independent correction of Rao's entire chart.

**Disposition:** Sign-level conditional hypothesis, not a date residual calculation. No birth-date/clock, individual degrees, or original Royal Horoscopes computation were recovered here, so no precision or RMS is assigned. Assessing Fagan's reported date as if it were Rao's would be circular.

## 3. Cyril Fagan — 4 July 3251 BCE

<!-- AUTHOR_CHART Fagan -->

Raman's footnote reports a two-millennium search from 4000 to 2000 BCE for Sun in Leo, Jupiter in Virgo, Saturn in Aquarius, and Rāhu in Libra. The resulting birth date is stated as 4 July 3251 BCE; departure is placed in February 3125 BCE, 23 year-labels before the conventional Kali epoch. This is not the same endpoint as Raman's. Since Bhāgavata 12.2.33 and 1.15.36 relate departure and Kali onset on the same day, adopting Fagan's departure requires reconsidering the conventional civil epoch or treating the textual chronology differently.

At nominal Julian local apparent midnight, the unmodified native calculation matches 5 of 8 reported independent sign placements: Sun, Moon, Mercury, Venus, Jupiter. Mars, Saturn and Rāhu miss. Ketu is redundant with Rāhu. The Moon is 32.0816° in Kṛttikā, not Rohiṇī; phase 258.3703° is dark Saptamī. Exact source clock, planetary degrees, source zodiac/ayanāṃśa, and search algorithm were not established. Fagan's result is therefore sign-level evidence only, not a numeric RMS test or a validated unique epoch. See the [residual audit](#residuals) for complete per-body sign comparisons and manda/śīghra stages.

### Technical adjudication

Fagan's search is a fixed-date-window exercise (4000–2000 BCE reported) seeking a configuration, not a constraint solution across unknown epochs. The native forward date produces Sun 133.711°, Jupiter 164.034° (the reported Virgo); Saturn 339.941° is Pisces rather than Aquarius, 9.941° from the nearest boundary of Aquarius; Mars 44.064° is Taurus rather than Aries, 14.064° beyond the boundary; Rāhu 176.334° falls 3.666° short of Libra. The Moon is 7.918° short of Rohiṇī at midnight. A single offset could not simultaneously explain the miss directions and retain the high-agreement signs; a proper numerical comparison would require Fagan's degrees and his precise sidereal zero. His different terminal epoch is a second independent issue: the same-day departure/Kali root verses cannot fix both 3125 BCE and 3102 BCE as the same onset. The two dates are competing chronology conventions, not independent constraints to combine. February 3125 BCE is not dated to a precise day here.

**Disposition:** Promising partial categorical agreement (5/8 reported signs), but the lunar mansion, phase and slow/nodal ensemble do not reproduce under the frozen engine. Original Fagan publication and code are not authenticated; these are comparisons against Raman's report.

| Constraint | Julian midnight ° / miss ° | Gregorian midnight ° / miss ° | Best miss within ±48 min J / G ° |
|---|---|---|---|
| Sun | 133.711 / 0.000 | 159.034 / 9.034 | 0.000 / 9.001 |
| Moon | 32.082 / 7.918 | 13.167 / 26.833 | 7.453 / 26.359 |
| Aṣṭamī | 258.370 / 5.630 | 214.133 / 49.867 | 5.197 / 49.425 |
| Harṣaṇa | 165.793 / 7.540 | 172.200 / 1.133 | 7.043 / 0.626 |
| Vṛṣabha lagna | 59.602 / 0.000 | 84.783 / 24.783 | 0.000 / 12.963 |

| Time/weekday | Julian | Gregorian |
|---|---|---|
| Sunrise reckoning | Wednesday | Monday |
| Geocentric Moonrise vs midnight (min) | -83.481 | -245.530 |
| Topocentric centre rise (min) | -78.998 | -241.041 |
| Upper-limb rise (min) | -80.333 | -242.376 |
| Simultaneous angular passes / 97 samples | 0 | 0 |

## 4. Arun K. Bansal — 21 July 3228 BCE

<!-- AUTHOR_CHART Bansal -->

[Outlook India, September 2004, interview](https://www.outlookindia.com/society/krishna-b-july-21-3228-bc-news-225095). The report describes the Leo Gold and Palm programs, the Bhādrapada/Rohiṇī/dark Aṣṭamī/midnight descriptors, and a calculation starting from 18 February 3102 BCE at 14:00. The article also mentions 3327 BCE as an alternative during the back-count. The difference 3327 − 3102 = 225 year-labels, not 125; 3328 − 3102 = 226. Do not accept either 3327/3328 as a verified birth or departure date on that arithmetic. The headline is 3228, not 3328. The program's original constants, exact printed numerical chart, calendar and time convention remain missing.

Our July 21 Julian simulation at apparent midnight does return dark Aṣṭamī, but the Moon is 63.3856° (Mṛgaśiras), lagna 76.7016° (Mithuna), and Sun 150.2676° (Kanyā). The reported Rohiṇī and Taurus combination is not reproduced. The nominal midnight is a comparison assumption, not Bansal's recovered observation. A one-day difference from Raman advances the Moon substantially and does not repair Venus's discrepancy.

### Technical adjudication

The report supplies a backward chronology and proprietary software names, not a reproducible algorithm, planetary constants, time-zone convention, or original numerical horoscope. 125 years from 3102 BCE points broadly to 3227 BCE before inclusive/calendar adjustments, not a uniquely recovered planetary pattern. A date in 3327 BCE would change the arithmetic by roughly a century. The reported midnight next to a rising Moon is consistent with waning-quarter phase in principle; in this native forward evaluation the topocentric rise is within the chosen 48-minute window, but the Moon is already beyond Rohiṇī by 10.052° and lagna is 16.702° beyond Taurus. An apparent correction that moves the date backward to restore Rohiṇī also moves the tithi back—Raman's next-earlier July label demonstrates this directly. The Wednesday condition comes from Garga rather than the press report and should not be charged as a failure of a method that did not claim it. No claim about Bansal's exact Venus or Saturn is verifiable without his numerical output.

**Disposition:** Aṣṭamī and timing compatibility alone are insufficient. Source-date uncertainty and incomplete published data block independent reconstruction; this is a failure to reproduce full chosen natal evidence, not proof of a software bug.

| Constraint | Julian midnight ° / miss ° | Gregorian midnight ° / miss ° | Best miss within ±48 min J / G ° |
|---|---|---|---|
| Sun | 150.268 / 0.268 | 175.857 / 25.857 | 0.235 / 25.824 |
| Moon | 63.386 / 10.052 | 47.351 / 0.000 | 9.639 / 0.000 |
| Aṣṭamī | 273.118 / 0.000 | 231.494 / 32.506 | 0.000 / 32.135 |
| Harṣaṇa | 213.653 / 26.987 | 223.208 / 36.541 | 26.541 / 36.104 |
| Vṛṣabha lagna | 76.702 / 16.702 | 98.968 / 38.968 | 4.255 / 28.045 |

| Time/weekday | Julian | Gregorian |
|---|---|---|
| Sunrise reckoning | Sunday | Friday |
| Geocentric Moonrise vs midnight (min) | -46.007 | -197.104 |
| Topocentric centre rise (min) | -41.828 | -193.170 |
| Upper-limb rise (min) | -43.072 | -194.342 |
| Simultaneous angular passes / 97 samples | 0 | 0 |

## 5. Swami Gyananand Saraswati — 21 July 3227 BCE

<!-- AUTHOR_CHART Gyananand -->

[Times of India, 8 September 2004](https://timesofindia.indiatimes.com/articleshow/844211.cms) reports the conference result: 21 July 3227 BCE, departure 18 February 3102 BCE at 14:27:30. The study drew on scripture and software, reportedly using age at war, a 36-year following interval and the contemporary Kali-year count. These claims are not a fully available peer-reviewed numerical reconstruction and the report's precise scriptural attributions require independent verification. The elapsed-life figure stated in the article depends on the calendar/counting convention and should not be used as an exact independent equation.

The native diagnostic for the **reported July 21** label gives Moon 192.7888° (Svātī), elongation 42.7740° (bright Caturthī), and lagna Mithuna. That date is distinct from our archived **July 10 3227 BCE** moonrise diagnostic; the latter passes Rohiṇī and Aṣṭamī while having Thursday and Vajra rather than the Garga Wednesday/Harṣaṇa pair. Treat calendar ambiguity as a branch to test, not permission to change the date to force alignment.

### Technical adjudication

This date is one civil year after Bansal's stated date, not a minor timing variation. Lagadha's 366-day anniversary shifts the mean Moon by 10.8 nakṣatras (144°) modulo one circuit and tithi by 12 tithis modulo 30, so a repeated calendar label does not preserve the dark eighth. The native calendar branch confirms the phase mismatch numerically: Moon in Svātī and bright fourth instead of Rohiṇī/dark eighth at July 21 Julian midnight. The claimed age at war, post-war interval and Kali reckoning are a chain of textual assumptions, not independent sky observations; they require exact witness and calendar definitions. The 125-autumn verse does not independently fix a death clock to seconds; the publication does not supply numerical planetary positions or a complete reproducible calculation. The archived July 10 diagnostic in 3227 BCE is a different date; it must not be treated as successful verification of July 21.

**Disposition:** The reported exact label is strongly incompatible with the common lunar gates in both tested calendar branches. Do not move it to the July 10 candidate without marking a new hypothesis.

| Constraint | Julian midnight ° / miss ° | Gregorian midnight ° / miss ° | Best miss within ±48 min J / G ° |
|---|---|---|---|
| Sun | 150.015 / 0.015 | 175.601 / 25.601 | 0.000 / 25.568 |
| Moon | 192.789 / 139.455 | 174.303 / 120.969 | 138.990 / 120.514 |
| Aṣṭamī | 42.774 / 126.774 | 358.702 / 82.702 | 126.341 / 82.279 |
| Harṣaṇa | 342.804 / 156.137 | 349.904 / 163.237 | 155.639 / 162.749 |
| Vṛṣabha lagna | 76.460 / 16.460 | 98.757 / 38.757 | 3.994 / 27.824 |

| Time/weekday | Julian | Gregorian |
|---|---|---|
| Sunrise reckoning | Monday | Saturday |
| Geocentric Moonrise vs midnight (min) | 548.914 | 362.153 |
| Topocentric centre rise (min) | 553.416 | 366.554 |
| Upper-limb rise (min) | 552.074 | 365.243 |
| Simultaneous angular passes / 97 samples | 0 | 0 |

## 6. N.S. Rajaram — broad historical period

<!-- AUTHOR_CHART Rajaram -->

[A Search for the Historical Krishna, author essay reprint](https://hinduperspective.com/2013/12/01/a-search-for-the-historical-krishna-n-s-rajaram/). Rajaram argues for roughly 3200–3000 BCE as a period of life, not a birth date or a horoscope. His argument uses literature referring to Kṛṣṇa, seasonal/precessional reasoning (about 70 days × 72 years per day ≈ 5,040 years), and an interpretation of Greek accounts of generations (138 × 20 + 330 ≈ 3090 BCE). These are approximate calculations dependent on the identification of people and texts, rainfall/month convention, generation length and textual interpretation. For example, 18 vs 22 years per generation changes the illustrative generational estimate to 2814–3366 BCE. None restricts a single natal tithi, clock time or planetary longitude. The essay's archaeological and historical identifications are hypotheses, not independently established here. There is no exact chart to score against the native engine.

### Technical adjudication

The interval 3200–3000 BCE is a historical period estimate, not a proposed natal date. His seasonal argument scales a hypothesized displacement of 70 days by approximately 72 years per day; a ±10-day seasonal interpretation alone changes the result by ±720 years. Rainfall and monsoon onset are not precise solar longitudes, so the premise cannot be treated as a measured equinox. A generation interval of 20 years is a demographic assumption, not a clock constant; the essay's Greek genealogy interpretation and identities must be authenticated independently. 138 generations × 18, 20, 22 years plus the illustrative 330 BCE endpoint gives 2814, 3090, 3366 BCE respectively. The range is much wider than a native phase-family solution, and estimates may concern dynastic events other than births. Both the broad date band and a birth-chart hypothesis could coexist; lack of natal coordinates is not a failed planetary residual.

**Disposition:** Contextual historical hypothesis. Cannot test individual tithi, nāḍī, planet, star or weekday without an exact date and chart. No artificial residual assigned; no archaeological claim treated as independently verified.

## 7. Comparison with our epoch-independent common trajectory

The existing phase-family run used Lagadha's mean five-year cycle, the unchanged native Sūrya Siddhānta kernel, 371 sunrise crossings as an optional Balarāma–Kṛṣṇa branch, several textual tiers, and 48 minutes of midnight/moonrise latitude. It retained multiple phase families; literal Appendix I three-month offsets and the Garga phase pair cannot both be enforced under the exact tested month conventions. No candidate year or 125-year duration was imposed in that search. The absolute-date forward run uses the inherited conventional native epoch; it is not itself an independently anchored historical chronology.

| Diagnostic | 3227 BCE (Julian July 10) | 4533 BCE (Julian June 19) |
|---|---|---|
| Reference date label | 3227 BCE 07-10 | 4533 BCE 06-19 |
| Moonrise minus apparent midnight | −41.429 min | +4.015 min |
| Nakṣatra | Rohiṇī pāda 4 | Rohiṇī pāda 2 |
| Tithi | Kṛṣṇa Aṣṭamī | Kṛṣṇa Aṣṭamī |
| Yoga | Vajra | Harṣaṇa |
| Vāra before sunrise | Thursday | Wednesday |
| Lagna at moonrise | Vṛṣabha | Vṛṣabha |
| Closest of sampled 17 nominal phase seeds, seven-planet circular RMS | 32.0472° | 9.5423° |

The labels differ by 1,306 years and 477,037 native civil days (moonrise-to-moonrise elapsed 477,036.970497 days). A closer configuration is not proof of historicity or uniqueness; neither date establishes all seven natal skies or all Garga/apparatus combinations. Read the [dated comparison](#dates) and [common trajectory](#trajectory) for complete residuals and interval groups.

## 8. Reproducibility and epistemic boundaries

The original forward date table is generated by `python scripts/extend_birth_gallery.py` using the existing `Native` evaluator, its conventional date conversion and Mathurā horizon. All four exact published date labels are evaluated on an explicitly assumed proleptic Julian calendar at apparent local midnight; the author's actual calendar is unknown where not specified. Native midpoint and date diagnostic values are not copied from modern ephemerides. See [date diagnostic CSV](engine/derived/researcher_date_diagnostics.csv) and [original residual JSON](audit/residual_audit.json). Rao and Rajaram have no supplied exact civil birth date. Blank exact targets must remain unknown; no researcher is awarded a numeric agreement score without published numeric comparison values. This section is a research comparison, not a confirmation of any proposed historical year.

## 9. Consolidated researcher comparison — all evidence

<!-- AUTHOR_SUMMARY -->

The consolidated view uses a proper researcher overview, a single transposed degree-and-deviation table (grahas in rows; our common trajectory, six authors, two dated model hypotheses and exact Sanskrit references in columns), and readable full-width per-researcher tables. Each researcher column distinguishes published degrees or sign-only evidence from our native Julian/Gregorian forward calculations at the reported date; all values are absolute nirayaṇa longitudes. A status-count summary tabulates Pass, Fail, Partial and Not evaluable out of 19 independently for each of the six published views, eight native J/G branches, and three model configurations (17 evidence views). Coverage markers identify full-scope passes, scored-only published agreement, common native failures, all-model partials, and shared evidence gaps. Counts are unweighted and overlapping (e.g. the joint angular gate overlaps the five component gates), not historical rankings; alternative calendar branches are not separate researchers. All 19 textual and derived checks have dedicated rows in the very same table, including Aṣṭamī elongation and Harṣaṇa yoga sum. Every case has explicit Pass, Fail, Partial or Not evaluable status. Sign-only source evidence can establish a full-sign gate, but an overlapping sign alone cannot establish Rohiṇī. Native J/G checks are separate from published claims; joint passes at a stored instant are not the 97-sample native author-date scan. A Bava or weekday failure is conditional on the corresponding textual interpretation. Qualitative and linked-chronology claims without an adequate independent calculation are not scored. The chart-reading key explains Sanskrit abbreviations, sign numbering, gold Lagna, chart layouts and within-sign versus absolute degrees. On screens up to 1100 px the same consolidated table reflows into labeled vertical comparison groups, with exact Sanskrit references first, one column on phones and two on tablets, and no horizontal-scroll container. The row selector allows all 29 rows, 19 textual constraints or 10 planetary rows; the case selector narrows the comparison to the common reference and one chosen author/date while retaining the verse citations. Larger-screen comparisons retain the full matrix; the detailed author tables remain full-width. It shows all nine grahas and lagna, both calendar interpretations at apparent midnight, and the signed deviations against exact source positions and the common reference. Display direction is case minus Ref; the legacy common_residual column remains Ref minus source, with explicit source_minus_common_deg added. Colour thresholds (green <1°, amber 1–<10°, red ≥10°, grey unavailable) describe differences, not historical validity; sign-only categories and textual Pass/Miss are separate. Every independent textual criterion has edition-specific verse references and source-layer qualifications. The exact references are cross-checks, not evidence each author cited every passage. The Garga 4.5.20 Yugala bave and Wisdomlib vave readings are retained separately. Where only signs are reported, the unsigned distance to the sign boundary is identified as such. Where no horoscope was published, the source chart is an empty Vedic template (including Bansal; his reported Rohiṇī remains an evidence statement) and no source residual is invented. The author’s reported textual criteria, independent solar/lunar, phase, yoga, lagna, weekday, and moonrise gate outcomes, karaṇa classification, month-convention uncertainty and linked-chronology limits are explicitly separated. Download the [full consolidated table](engine/derived/researcher_consolidated_full.csv) for every comparison field.

The common trajectory is the same archived reference across every author, without a calendar anchor. The 3227 BCE and 4533 BCE dated rows are separate native forward diagnostics; a low residual is not evidence that a unique historical date has been found. For scholars with no dated horoscope, the comparison is categorical only. No source degrees are interpolated from sign centres.


### Matched evidence subset

The matched comparison compares the selected native reference (undated, 3227 BCE or 4533 BCE) to each published researcher view and each alternative native J/G date branch. Only common complete Pass/Fail tests among the five angular gates, weekday, karaṇa and upper-limb rise are retained. The undated reference has only a partial rise diagnostic; the dated references use the upper-limb root in `engine/reproduce.py`, so the archived minute offsets can be compared to the author-date upper-limb offsets. The composite joint gate is excluded because snapshot vs 97-sample scan differs and because it repeats component gates. Other linked or qualitative constraints lack shared binary evidence. Signed circular angle deviations are case minus selected model, and unsigned gate-boundary misses are distinguished from those deviations. Reported signs supply only a minimum separation, not an invented longitude. Weekday displacement is cyclic; karaṇa is categorical. Each pair has its own denominator (zero when no common evaluated evidence); counts do not rank researchers with different coverage. All citations and gate-tier caveats remain visible.
