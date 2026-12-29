# Yudhiṣṭhira: independent natal weekday and royal-rite audit

## Finding

The royal-event passages consulted do not identify a repeated natal tithi or natal mansion. A separate Sanskrit retelling does, however, state a natal weekday not present in the previously used core: Devaprabhasūri's thirteenth-century Jain Pāṇḍavacarita 2.26–27. This is a conditional later-literary witness, not an independently dated historical observation or proof of the birth epoch.

### Pāṇḍavacarita, sarga 2, 26–27

> अथ ज्येष्ठायुते चन्द्रे वारे मङ्गलनामनि ।  
> वृश्चिकाख्ये शुभे राशावुच्चस्थेषु ग्रहेष्वपि ॥२६॥  
> अजायत सुतस्तस्या मुहूर्ते तत्र कुत्रचित् ।  
> आक्रान्तचतुराशान्ता जायन्ते यत्र चक्रिणः ॥२७॥

The Moon was associated with Jyeṣṭhā, the weekday was named Maṅgala, the auspicious sign was Vṛścika, and planets were exalted; a son was born to her at a muhūrta of the kind in which world rulers are born. Verse 2.35 describes the celebration on that occasion and 2.37 names him Yudhiṣṭhira. This is the birth celebration, not a later anniversary.

Grammar: *jyeṣṭhā-yute candre* is a locative construction, *vāre maṅgala-nāmani* explicitly names Tuesday; *vṛścikākhye śubhe rāśau* identifies a sign but does not print *lagne*, so a separate ascendant gate is only a sensitivity test. Jyeṣṭhā already lies within Vṛścika. *Uccastheṣu graheṣu* is plural with no identities, number or exaltation degrees specified. *Muhūrte tatra kutracit* does not say an eighth muhūrta, noon, a lunar month, a tithi or a pāda.

- [2012 printing, p. 51 / scan 66](https://jainqq.org/explore/023200/66)
- [Separate older edition, scan 49](https://jainqq.org/explore/090445/49) (OCR degraded, particularly in second pāda; do not infer a textual variant from OCR alone).
- [Simon Winant, The Auspicious Dreams of Kuntī and Mādrī, pp. 128, 133–134](https://doi.org/10.5771/9783987401602-119) establishes the work's thirteenth-century literary setting and records the passage; p. 134 notes wording shared with the epic. The printed Sanskrit, not the modern translation/commentary, is the computational input. The retelling is not demonstrated to be independent historical testimony.

### Royal passages checked

| Source | Exact operative expression | Assessment |
|---|---|---|
| Sabhā CE 2.30.43 | yathākālaṃ ... dīkṣayāṃ cakrire viprā rājasūyāya | Appropriate time of initiation; no natal date. |
| Sabhā apparatus 2.30.43d *0337_01–02 | jyeṣṭhāmūle amāvasyāṃ mahājanasamāvṛtaḥ | New-moon ritual reading; no statement that it is the king's birthday. Do not equate the ambiguous jyeṣṭhāmūle with his birth month. |
| Kumbhakonam 2.36.46 | jyeṣṭhāmūle amāvasyāṃ mṛgājinasamāvṛtaḥ | Parallel ritual witness, not natal. |
| Śānti CE 12.40.15 | abhyaṣiñcat patiṃ pṛthvyāḥ kuntīputraṃ yudhiṣṭhiram | Actual consecration; no month, tithi, natal mansion or age. |
| Aśvamedha CE 14.71.4 | Caitra full-moon initiation prescription | Ritual schedule only. |
| Aśvamedha CE 14.86.4 | dvādaśīṃ māghapākṣikīm / iṣṭaṃ gṛhītvā nakṣatram | Preferred/selected mansion, not explicitly natal and not named. |
| Aśvamedha apparatus IV at 14.96.15d, 2129–31 | ārdrāyāṃ janmanakṣatre viṣuve śravaṇe tathā | Generic list of observance days, not Yudhiṣṭhira's personal horoscope. |
| Bhāgavata 10.74.16, 51 | rājasūyena vidhivat; rājasūyāvabhṛthyena | Sacrifice and completion bath; no birthday link. |
| Pāṇḍavacarita 5.478–504 | abhiṣeka narrative, 5.492–493 consecration | Coronation; no explicit link to 2.26. 5.494 rainy-cloud comparison is a simile, not a season marker. |

Source links: [Sabhā CE and apparatus](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_02_u.htm); [Śānti 12.40](https://ambuda.org/texts/mahabharatam/12.40); [Aśvamedha 14.71](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c071.htm); [14.86](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/sas/b14/b14c086.htm); [Aśvamedha CE and apparatus](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_14_u.htm); [Bhāgavata 10.74](https://vedabase.io/en/library/sb/10/74/); [Pāṇḍavacarita printed witness](https://www.jainqq.org/booktext/Pandav_Charitra_Mahakavyam/023200).

Search scope: exact stems janmanakṣ, janmarkṣ, janmadin, janmadivas, janmatith in GRETIL Sabhā and Aśvamedha root/apparatus; local contextual readings above. Only the generic janmanakṣatra observance hit, not a natal link. This is not a claim of exhaustive manuscript or whole-Sanskrit-literature collation.

## Existing engine replay

The prior frozen 192 witness cells (96 per branch) were passed through the original phase model, with sunrise weekday labels checked at each natal noon. Relative day indices use the previously retained Krishna birth and Wednesday weekday phase, not a Gregorian or Julian year. Tuesday = Maṅgalavāra. No constants, age offsets, historical year or ephemeris substitution.

| Check | B2 (96) | B3 (96) | B1 reopened at 31°N,80°E |
|---|---|---|---|
| Birth day index | -423 | -396 | -478 |
| Weekday | Monday | Sunday | Tuesday |
| Jyeṣṭhā Moon | 96/96 | 96/96 | pass |
| Vṛścika Moon | 96/96 | 96/96 | pass |
| Multiple classical grahas in exaltation signs | Mars, Jupiter, Saturn | Mars, Jupiter, Saturn | Sun, Mars, Saturn |
| Vṛścika ascendant, if separately hypothesized | fail: 166.97–169.97° | fail: 190.70–191.91° | fail: 125.27° |
| Original preferred late gates | pass | pass | fail at representative site |

All 11 previously retained phase families were replayed at 31°N,80°E. 306 base cells; 106 Tuesday base cells; 50 Tuesday same-night; 6 Tuesday elapsed-muhūrta; 2 Tuesday elapsed-muhūrta + exact Arjuna boundary cells. Both are family 5, branch 1, two age conventions. Both fail the late local seventeenth-day/age/season intersections even when the later star gate is removed. Accordingly no full Tuesday solution was found in this replay, which is not a global geographic or phase-space exclusion. Representative B1 Y→B 105.944389–105.992837 d; Y→K 477.496153 d; Y→Bhīma 510.996619 d; Y→Arjuna 1004.106561 d. Earlier B2/B3 remain as conditional baseline results, not historically selected. Branch2 and 3 differ in Y natal time alone by about 27 days; adding non-natal shared events cannot discriminate.

The weekday gate relies on accepted relative Wednesday birth constraints for the two Yādava brothers. Dropping those changes the phase constraint and is not an allowed silent workaround. A named weekday is absent from the Lagadha clock; native SS plus inherited sunrise labels provide weekday checks; both unchanged SS and VJ calculations are used for the downstream gates.

## Reproduction

```sh
cd engine
python yudhisthira_royal_rite_weekday_audit.py
```

Outputs: [retained cells](../engine/derived/yudhisthira_royal_rite_weekday_audit/retained_cells.csv), [11-family replay](../engine/derived/yudhisthira_royal_rite_weekday_audit/reopened_families.csv), [two Tuesday cells](../engine/derived/yudhisthira_royal_rite_weekday_audit/Tuesday_exactA_cells.csv), [machine results + hashes](../engine/derived/yudhisthira_royal_rite_weekday_audit/results.json), [trace](../engine/derived/yudhisthira_royal_rite_weekday_audit/audit.log). No modern ephemeris or commentary-derived computed gate.
