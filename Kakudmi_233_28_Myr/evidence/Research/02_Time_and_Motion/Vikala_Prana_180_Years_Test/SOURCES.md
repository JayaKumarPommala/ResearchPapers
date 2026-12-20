# What does one vikalā measure?

Vedic Discovery · 16 December 2026

## Result

One vikalā is an angular second here. The time needed to traverse it depends on the motion. The passages examined establish a direct rule for the daily circle. I found no corresponding rule assigning one vikalā to 180 solar years of a Galactic motion. This is a textual and mathematical check of selected passages, without a manuscript collation or a physical orbit estimate.

## Daily rotation

[Sūrya Siddhānta I.11–12 and I.28](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१) give 6 × 60 × 60 = 21,600 prāṇas per sidereal day and 12 × 30 × 60 = 21,600 kalās per circle. Sixty vikalās make one kalā. [XIV.15](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१४) identifies the relevant rotation, “भचक्रभ्रमणं नित्यम् नाक्षत्रं दिनं उच्यते”. The [Sanskrit commentary on XIV.15](https://jainqq.org/booktext/Surya_Siddhant/034621) glosses it as the daily revolution of the stellar circle.

[Āryabhaṭīya, Gītikāpāda 6](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya.1.6) states “प्राणेनैति कलां भम्” in normalized Devanagari. The celestial circle advances an arcminute in a prāṇa. [Bhāskara I](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya!bhaskara1.139) and [Sūryadeva, 1.6.2](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya!suryadeva) explain the equal counts and use them in jyā calculations. The time for one angular second is 1/60 of a prāṇa of this rotation. [Sūryadeva on III.1](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya!suryadeva.3.1) distinguishes the time measures. The source reading here is bham, following those commentaries.

## The several occurrences of 180

1. I.13–15 and XIV.20 give a divine day and night as a solar year, and a divine year as 360 solar years. Half a divine year is 180 solar years. The seasonal ayanas in XIV.9 each last six solar months. A half-divine-year duration by itself assigns no arc.
2. [III.9–10](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_३) and the [Sanskrit commentary](https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p85.html) give 600 cycles in 4,320,000 years under the reading used here. A uniform phase turns once in 7,200 years. It advances 180 arcseconds per year and takes 1/180 year per arcsecond.
3. The signed quadrant correction goes from zero to one extreme, through zero to the other extreme and back. Its path is 4 × 27° = 108° in one cycle. In 600 cycles that is 64,800° = 3,888,000 arcminutes = 233,280,000 arcseconds. The path equals 180 circumferences and its net displacement is zero. Daily rotation covers the same angular distance in 180 sidereal days. The mean Sun in I.29 covers it in 180 solar years. This comparison is for the entire path.
4. The proposed additional motion takes 180 solar years per arcsecond. Its rate is 1/180 arcsecond per year. Giving it this rate already fixes the period at 233,280,000 solar years, or 54 mahāyugas.

## Why the factor of 60 matters

The first three ages occupy (4 + 3 + 2)/10 of a mahāyuga under I.17. Assigning this span of 3,888,000 years to a turn is a test assumption. It gives 180 years per arcminute or 3 years per arcsecond. Multiplying the duration by 60 gives the proposed period. This would require a separate instruction to use 60 such spans.

[Sūrya Siddhānta XII.80](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१२) and the [commentary on XII.80](https://jainqq.org/booktext/Surya_Siddhant/034621) apply 60 to the solar circumference in yojanas to compute the stellar circumference. [Bhāskara I on Gītikāpāda 6](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya!bhaskara1.141) explains a corresponding ratio of circumferences. [Āryabhaṭīya III.12](https://indike.org/pramana/in.astro.siddhanta.early.aryabhatiya.3.12) discusses a distance covered in sixty solar years. None of these passages identifies the first three ages as the duration to multiply by 60.

[Kakudmī’s narrative, Bhāgavata 9.3.30](https://vedabase.io/en/library/sb/9/3/30/) and [9.3.32](https://vedabase.io/en/library/sb/9/3/32/) reports elapsed time without an angle relative to a Galactic reference. An independent calibration would require an angular displacement and an elapsed time for that same motion.

## Reproduction

Run `python3 verify.py` in the extracted folder. The script uses exact fractions and regenerates rates.csv and distance.csv. These sheets distinguish reference motions, angular units and assumptions. No external packages or dates are used.
