# Karṇa Māgha birth/age claims and Yudhiṣṭhira tithi — independent audit

## Evidence
- The circulated [K. N. S. Patnaik chronology](https://spiritual-minds.com/easternrelgions/mahabharata/Mahabharat-Timeline.pdf) and [parallel reproduction](https://sushmajee.com/mahaabhaarat/mbh-notes/mbh-notes-mbh/mbh-dates-1.htm) give Māgha bright first and a reported 16-year seniority. These are reproductions of one reconstruction, not separate root-text attestations. It assumes a Kali date and assigns Y Āśvina bright fifth. No original Sanskrit for Karṇa's month or age was located there. The proposed 12 years 8 months remains unverified, not a textual gate.
- [MB CE 1.104.10–11](https://ambuda.org/texts/mahabharatam/1.104) gives Karṇa's natural kavaca and kuṇḍala, no month/tithi. [CE 3.292.4–9, 23–26](https://ambuda.org/texts/mahabharatam/3.292) gives birth, chest, Aśvā release, niśīthe abandonment episode, Aśvā → Carmaṇvatī → Yamunā → Gaṅgā → Campā. Midnight is not independently specified for birth; no precise birth-release interval. Preserve prior Karṇa-before-Y gate.
- [MB CE 1.114.4](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm): aindre candrasamāyukte muhūrte 'bhijite 'ṣṭame / divā madhyagate sūrye tithau puṇye 'bhipūjite. Indra's Jyeṣṭhā, eighth Abhijit muhūrta and midday, unspecified auspicious tithi. No explicit month or Pañcamī. Eighth modifies muhūrta, not day; aindre is nakṣatra, not Jyeṣṭha month.
- [Kumbhakonam vulgate 1.129.22](https://itihasa.io/mahabharata/1/129) reads tithau pūrṇe hi pūjite. If interpreted by [Muhūrtacintāmaṇi 1.4 tithi classes](https://learning.astro-fusion.com/hi/books/muhurta-chintamani/chapter/1/verse/4), Pūrṇā is 5, 10, 15 in each fortnight, not uniquely bright fifth. Separate conditional reading, not a CE gate.
- [Ganguli 1.123](https://www.wisdomlib.org/hinduism/book/the-mahabharata-mohan/d/doc4116.html) specifies Kārttika bright fifth in translation. Do not import these details as explicit CE Sanskrit; no commentary used in computation.
- Śukla Pañcamī elongation [48,60), Jyeṣṭhā [226 2/3,240): Sun envelope (166 2/3,192) (endpoints unattained). The following full moon—not solar sign—specifies lunar month convention. Neither literal Jyeṣṭha month nor solar sign can be inferred from the mansion alone.

## Existing B2/B3 replay
Exact prior archive SHA verified, 192 retained fixed48_local_day_native_varana cells. No calendar epoch, no constants or kernels edited. Native SS B2 phase 158.234053–158.720398 (Śukla Caturdaśī); VJ 162.466228–162.974407 same. Native SS B3 phase 128.512481–128.994088 (Śukla Ekādaśī); VJ 131.793289–132.301545 (Ekādaśī/Dvādaśī boundary). Both fail bright fifth and broader conditional Pūrṇā class. Both meet primary Jyeṣṭhā & midday. If mandatory Pañcamī were established, both retained branches would need reopening, not selection.

## Conditional Karṇa audit
Mean year clocks 366 and 365.258756; age hypotheses exact 16 years or completed-age [16,17), and 12 years 8 months with synodic/civil/solar months exact vs completed-month interval. For waxing Pratipadā, both amānta and pūrṇimānta name the lunation by upcoming full moon, so not distinct here. Strict Maghā full-moon mansion [120,133 1/3), broad ±one mansion [106 2/3,146 2/3), and separate Makara Sun proxy [270,300). These are explicit test choices, not definitive calendar rules. Exact age evaluated at Y-gap; completed-age tests analytically intersect tithi and calendar windows in the existing native model and VJ. All 9216 cell/scenario/month tests completed.

| Hypothesis | SS B2/B3 | VJ B2/B3 | Joint B2/B3 |
|---|---|---|---|
| Exact 16 years + Māgha bright first (all bands and year clocks) | 0/0 | 0/0 | 0/0 |
| Completed 16 years, strict Maghā | 0/0 | 96/96 | 0/0 |
| Completed 16 years, broad full moon band or solar proxy | 96/96 | 96/96 | 0/0 |
| 12y8m (all three month lengths, exact/completed-month, all bands) | 0/0 | 0/0 | 0/0 |

No simultaneous solution in either branch. Joint failure reflects fixed relative phase origins and model differences; not an observation, independent dating proof, or a reason to adjust constants. Primary Sanskrit constraints unchanged. Scope is the retained 192 cells, not a fresh search across every possible phase family.

Run: `cd engine && python karna_magha_audit.py`. See [results](../engine/derived/karna_magha_audit/results.json); complete cells.csv and audit.log generated locally.
