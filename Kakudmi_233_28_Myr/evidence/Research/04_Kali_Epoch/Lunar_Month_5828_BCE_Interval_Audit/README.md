# Why the 5828 BCE interval falls close to a whole number of days

The 5828 BCE event and the earlier research's best Kali-pattern fit are both selected at mean Sun–Moon conjunctions. They are separated by 33,706 mean lunar months. The Sūrya Siddhānta counts give 995,357.9973102934 uniform model days. This is 232.390656 seconds short of the nearest whole number of days. The two events could have any starting time. The difference alone does not establish a midnight event or an observed local time at Ujjain.

## Derivation

Sūrya Siddhānta 1.29–30, 1.35 and 1.37 give a difference of 57,753,336 minus 4,320,000, or 53,433,336 mean lunations per 1,577,917,828 days. One month therefore measures 394,479,457 / 13,358,334 days after reducing the fraction. Multiplying by 33,706 gives the exact fraction 6,648,162,288,821 / 6,679,167 days. Subtract 995,358 and multiply by 86,400 to obtain the signed timing residual. The smallest exact whole-day recurrence of this mean month requires 13,358,334 months, by coprimality. It is a recurrence of mean lunar phase and day fraction only.

Bhāskara's Bhagaṇādhyāya 8–9 supplies 1,602,999,000,000 lunar days and 1,577,916,450,000 civil days per kalpa. Divide the former by 30 for the lunation count. The resulting month is shorter by 0.5091817 seconds. Over the same number of lunations the timing residual is −17,394.86949 seconds. The result is sensitive to the chosen rates. An increase of just 0.006895 seconds per Sūrya month would erase its 232-second shortfall.

## Selection and controls

The input file carries forward the mean phases at 16 December 2026 00:00 UTC and the targets from the previous two-year comparison. No historical calendar date selects the reference event. In each model, the audit enumerates mean conjunctions in the last 8,000 Julian years. For the Sun, Moon, Mars, Mercury śīghrocca, Jupiter, Venus śīghrocca and Saturn, minimize the largest circular error relative to the Sun and the respective targets. The seven-point criterion sets no threshold on the fractional day. The earlier candidate is selected by applying the same criterion within the proleptic Julian year 5828 BCE. Both models select the same integer separation from their respective best fits.

1. Among elapsed counts of 1 through 33,706 Sūrya months, 183 shorter intervals get closer. Including the candidate, 184 of 33,706 are at least this close. This is a descriptive rank, not a probability of deliberate design.
2. Selecting one seven-point winner for each complete Julian calendar year from 5828 BCE up to the reference year, excluding the partial reference year, gives 2,726 events. Fourteen have smaller clock residuals. The best, in 5072 BCE, leaves 1.254767 seconds after 719,247 days. Its worst angular error against the Kali target is 126.56°. Even the smallest seven-point error among these 15 near-whole-day cases is about 86.71°.
3. Adding the two apsides and the ascending lunar node to the Sūrya scoring function selects another event in 5828 BCE, 33,707 months away, with a clock residual about 11 h 19 min 50 s short of the nearest day. The reference event remains unchanged.
4. From the earlier seven-point event to the later reference the two mean luminaries each move 27.48° beyond whole turns. Saturn changes by 136.60° relative to the Sun. No common planetary configuration repeats.

## Files and verification

Run python3 audit.py using the Python standard library. The recurrence calculations use exact fractions and integer arithmetic. Run python3 verify.py with NumPy and Skyfield for an independent date and ranking check. The CSV columns use degrees, 86,400-second uniform model days, or seconds as labelled. The offset is signed, with negative indicating short of the nearest day.

- summary.json contains both systems' numerical results.
- annual_winners.csv lists the Sūrya seven-point choices by year.
- as_close_or_closer.csv ranks all qualifying month counts. record_returns.csv lists successive records.
- The 5828 tables list all candidate conjunctions in that year. The phase tables compare the winning event and later reference.
- verification.txt records the cross-checks.

## Textual basis

- [Sūrya Siddhānta, chapter 1](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१)
- [Siddhānta Śiromaṇi, Madhyamādhikāra, Bhagaṇādhyāya](https://sa.wikisource.org/wiki/सिद्धान्तशिरोमणिः.pdf)
