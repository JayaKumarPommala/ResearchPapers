# Time, angular position and motion in Sanskrit astronomy

Vedic Discovery · 16 December 2026

## What the texts establish

The clearest deliberate correspondence occurs in the Āryabhaṭīya, Kālakriyāpāda 2, 5 and 11–14. Verse 2 explicitly puts the divisions of time and angular space in parallel. Verse 11 says that time is determined through planets and stars in the celestial sphere. Bhāskara I glosses kṣetra as the celestial sphere and explains how a configuration can mark a starting point. The wording supports a general method. The three terms in this study are a way of describing it, without claiming they form a named doctrine.

- [Āryabhaṭīya III, Sanskrit](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya.3) and [Bhāskara I’s Sanskrit commentary](https://vishvasa.github.io/jyotiSham/observation/history/hindu/AryabhaTaH/AryabhaTIyam_saTIkam/). Look under Kālakriyāpāda 2, 11 and 12. The verse 2 comparison starts with a year and a full circle. Bhāskara I goes from the circle to signs, degrees, minutes and finer subdivisions. In III.12 he explains divyena as a yuga in the calculation of the sky circumference. He interprets the sixty-year statement as distance covered on each planet’s own path.
- [Sūrya Siddhānta I.10–17, 20, 25–34, 40 and 53–54](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१) separates enumerable time, specifies the units and computes mean angular advances from elapsed days and revolution counts. [XII.45–50, 73–90](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१२) relates the Sun’s yearly circuit to the divine day and night, and applies proportional motion to different circles. [XIV.1–2, 9–21](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१४) lists nine measures, distinguishes four for ordinary use and specifies the individual reference motions.
- [Bhāgavata Purāṇa 3.11.3–4](https://vedabase.io/en/library/sb/3/11/3/) discusses fine and coarse time measures. [3.11.11–13](https://vedabase.io/en/library/sb/3/11/11/) links months and years to different time scales. [5.22.2](https://vedabase.io/en/library/sb/5/22/2/) distinguishes the shared motion of a wheel from that of ants walking on it. The text uses Meru, Dhruva and the zodiac as reference points. It does not equate them to the Galactic centre. [9.3.32](https://vedabase.io/en/library/sb/9/3/32/) states elapsed time for Kakudmī without assigning an angular displacement.

## Which quantities transfer?

For a uniform mean motion with period P, time t corresponds to 360° × t/P of unwrapped angle. A reading modulo 360° also requires a reference direction, a starting phase and a count of completed turns to recover an absolute date. This is a modern restatement. The texts distinguish multiple clocks.

| Measure | Reference |
| --- | --- |
| Sidereal day | One revolution of the stellar circle |
| Tithi | Change of 12° in Moon–Sun elongation |
| Synodic month and ancestral day-night | 30 tithis, a 360° change in relative longitude |
| Solar year and divine day-night | One full solar zodiacal circuit |
| Kalpa in the Sūrya Siddhānta | 1,000 mahāyugas, the daylight of Brahmā, with an equal night |

Thus the full cycle is divided in analogous ways. Elapsed time per arcsecond depends on the motion used. The daily relationship between prāṇa and arcminute is specific to the daily circle. The [Sanskrit commentary on III.9–10](https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p85.html) describes a signed correction based on a repeating auxiliary phase. That phase is a separate calculation.

## Numerical reconstruction

The following figures use only the Sūrya Siddhānta system. Its XII.81–82 defines a reference distance D, the ākāśakakṣā, in yojanas. Multiply the lunar path by the lunar turns in a kalpa. Divide D by a given motion’s kalpa revolution count to recover its path circumference. Use magnitudes for distances. The period and circumference are proportional under this model’s assumption of equal mean linear travel. This is historical mathematical astronomy, without a claim that actual planets share one physical speed.

D = 324,000 × 57,753,336 × 1,000 = 18,712,080,864,000,000 yojanas.

The Moon is an input. Of eight other entries calculated by division, seven agree with the text at the nearest whole yojana. XII.80 treats the stellar circumference separately. Multiplying the unrounded solar circumference of 4,331,500.2 by 60 gives 259,890,012, matching that ninth entry. The multiplier applies to distance. The Sanskrit commentary on XII.89 explains the twelve-yojana difference that would result from prematurely rounding the solar figure.

Mercury’s śīghra gives 1,043,207.798 before rounding, compared with 1,043,209 in XII.85. The original 17,937,060 turns are retained. [Burgess’s notes on XII.85–90, printed pp. 295–296](https://classicalastrologer.com/wp-content/uploads/2018/04/surya_siddhanta_english.pdf#page=348) discuss the discrepancy. The [Sanskrit and Hindi commentary on XII.80–89](https://jainqq.org/booktext/Surya_Siddhant/034621) also helps with the malformed parenthetical digits in the electronic Sanskrit transcription. The verbal numbers and commentary support 324,000 and 259,890,012. No manuscript collation is claimed.

## Test of the proposed Galactic orbit

The proposed revolution is one circuit of the Sun around the Milky Way’s centre. The classical solar year is measured against the zodiac. The two require separate reference directions and periods.

Let a conjectured extra circle have period m mahāyugas. Its advance during 27 mahāyugas is 360° × 27/m. A half-turn follows exactly at m = 54. Assigning that half-turn first would give the same equation in reverse. The text supplies no such angle for Kakudmī.

If the common linear-distance rule is extended to that extra circle, its circumference would have to be m/1,000 times D. Taking m = 54 yields 27/500 of D, or 1,010,452,366,656,000 textual yojanas. This is a conditional consequence of two assumptions. It is not a measurement of the Milky Way. A separate textual identification of that path and ratio, or an independently dated angular displacement in the same frame, would supply additional evidence. The examined passages provide neither. The calculations cannot identify a Kali epoch on their own.

Run `python3 reproduce.py` with Python 3.9 or later to regenerate both CSV tables offline. All ratios are exact fractions. The decimal column displays six places. hypotheses.csv shows what changes when the additional period changes. No outside orbital constants, traditional epoch or modern astronomical comparisons were used.
