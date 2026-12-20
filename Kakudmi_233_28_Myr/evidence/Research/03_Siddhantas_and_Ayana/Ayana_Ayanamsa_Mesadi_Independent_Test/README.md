# Ayana, ayanāṃśa and Meṣādi

## Result

The original planetary midpoint is 23.151834° in the J2000 ecliptic reference. Its independent identification with Meṣādi remains unproved. The principal stellar reference in the commentary, Revatī, gives about 20.13° when its listed polar longitude is applied at J2000. The alternative Citrā reference yields 23.02119°. Replacing the actual obliquity by the text's nominal 24° gives 23.11000° in a mixed calculation. The 2′31″ gap in this last test is numerically small, but the modern and classical coordinate choices differ. Neither the text nor the two reference stars select that mixed method uniquely.

## What the Sanskrit says

These short readings use digital editions. They have not been collated across manuscripts. The calculations and English explanations are my own.

- [Sūrya Siddhānta XIV.7–10](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१४) uses ayana for the two half-year solar courses. In III the issue is the changing location of the equinoctial and solstitial reference points.
- [I.27–28, 45–47, 57–58](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१) places the completion of a revolution at पौष्णान्ते. The [Sanskrit commentary on I.27](https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p24.html) places the boundary just beyond the junction star of Revatī. A star and the end of its division are separate positions. [The gloss on I.57](https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p39.html) explains मेषादौ as the start of Aries for the computed mean positions and excludes nodes and apsides. The named occasion in I.57 is the end of Kṛta. The further half-mahāyuga to the Kali boundary adds integer turns to the seven mean arguments and 300 full ayana phases under the 600-cycle reading.
- [III.9–12](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_३) gives तद्दोस्त्रिघ्ना दशाप्तांशा विज्ञेया अयनाभिधाः. The [Lucknow Sanskrit commentary](https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p85.html) reads त्रिंशत्कृत्यः as 30 times 20, expressly discusses a divergent reading, and takes three tenths of the quadrant-reduced arc. Its explanation of III.11 compares a solar position inferred from a shadow, referred to the current equinox, with the calculated solar position reckoned from near Revatī. This is an observational way of determining a difference between origins. No historical shadow measurement is supplied here.
- [Bhāskara II, Golādhyāya 17–19](https://sa.wikisource.org/wiki/पृष्ठम्:सिद्धान्तशिरोमणिः.djvu/439) defines the krāntipāta at the intersection of celestial equator and ecliptic. [The following bhāṣya](https://sa.wikisource.org/wiki/पृष्ठम्:सिद्धान्तशिरोमणिः.djvu/440) says नहि तयोर्मेषादावेव संपातः and gives priority to what expert observation establishes. Verse 17 reports a different solar count of 30,000 per kalpa. Verse 18 attributes 199,669 per kalpa to Muñjāla and others, equivalent to 59.9007″ per year in magnitude. A rate by itself leaves the zero of phase undetermined. These alternatives are not interchangeable with the 600-cycle prescription.

## Tests independent of the planetary fit

The script origins.py takes no planetary data, fitted angle or reconstructed event time. It treats J2000 as the comparison frame because [JPL's mean elements](https://ssd.jpl.nasa.gov/planets/approx_pos.html) use that frame and the prior calculation also removed precession from the modern lunar argument. The result is an angle relative to the J2000 equinox. An ayanāṃśa for another date would have to be transformed consistently before comparison.

### 1. Ayana time rule

With 4,320,000 years per mahāyuga the 600-phase interpretation gives 7,200 years per cycle. Fold the uniform phase into a signed quadrant and multiply by 3/10. The maximum excursion is 27°, the speed magnitude on each branch is 54″ per model year, and the initial sign depends on how the difference is defined. The eastern branch is used for the positive offset after the chosen crossing. No absolute date follows from these rates alone.

As a labelled comparison the [historical discussion of the 499 CE zero](https://classicalastrologer.com/wp-content/uploads/2018/04/surya_siddhanta_english.pdf#page=35) supplies a conventional crossing. The approximate 1,501-year interval to J2000 yields 22.515°. Counting that interval in Julian years then converting to the classical year gives 22.51446°. The crossing belongs to an era convention and does not independently date Kali. If instead the mean equinox of Julian epoch 499.0 is held inertially fixed and transformed by modern long-term precession, its J2000 ecliptic longitude is about 20.898°. This last check tests a different rule. No 2026 correction was subtracted from J2000 angles.

### 2. Star references

[Sūrya Siddhānta VIII.1–6 and 12](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_८) gives coded positions with steps of 10 arcminutes. Using 800′ per division, Citrā gives 13 × 800′ + 40 × 10′ = 10,800′ or 180°. Revatī gives 26 × 800′ + 79 × 10′ = 21,590′ or 359°50′. This is the 27-division grid with Abhijit treated separately. [Burgess and the accompanying notes on VIII](https://classicalastrologer.com/wp-content/uploads/2018/04/surya_siddhanta_english.pdf#page=256) interpret dhruvaka as polar longitude. The chapter's 10′ grid cannot by itself establish a unique offset accurate to a few arcminutes.

Adopt Spica (α Virginis) for Citrā and ζ Piscium A (HIP 5737) for Revatī. These identifications and the use of the old entries at J2000 are hypotheses. Positions are from the Swiss Ephemeris 2.10.03 fixed-star data distributed with pyswisseph 2.10.3.2, entries alVir and zePscA. See [Spica in SIMBAD](https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=spica) and [Revatī identification](https://sky-map.org/starview?locale=EN&object_id=2335&object_name=Revati&object_type=1). The program uses ICRS positions at J2000, applies frame bias and a mean ecliptic rotation with ERFA. It does not assign modern stellar coordinates to an ancient observation.

For right ascension α and obliquity ε the hour circle through the celestial pole and star intersects the ecliptic at polar longitude p = atan2(sin α, cos α cos ε). This follows by projecting an ecliptic unit vector (cos p, sin p cos ε, sin p sin ε) onto the equator. Subtract the listed stellar coordinate and reduce modulo 360°. Ordinary ecliptic longitude uses the full star vector projected to the ecliptic plane, a different operation. The polar position depends on the chosen equator and epoch.

| Method | Citrā origin | Revatī origin |
|---|---:|---:|
| J2000 polar using 23.439279° | 23.02119° | 20.13119° |
| J2000 ordinary ecliptic | 23.84136° | 20.04422° |
| J2000 right ascension with classical 24° | 23.11000° | 20.21039° |
| J2000 right ascension with arcsin(1397/3438) | 23.10601° | 20.20683° |

[II.22 and 28](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_२) supply the radius 3438 and maximum declination sine 1397. [The Sanskrit gloss](https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p53.html) identifies this with 24°. A modern inverse sine of the tabulated ratio returns 23.97518°. The last two rows deliberately test mixed conventions. The 24° tilt is a parameter in the projection, not itself an ayanāṃśa. The 2.89° conflict between the polar anchors is much larger than the difference between the midpoint and the Citrā estimates.

## Reconstructing the comparison value separately

The earlier mean phases are read by compare.py from planetary_inputs.json, copied from the saved two-year comparison. It reverses the rates and searches an 8,000-Julian-year interval with no input date for Kali and no input target direction. Mercury and Venus denote the śīghrocca proxies. With constant mean motions the cyclic order is fixed between pairwise coincidences. Circular gaps are affine there, so the maximum gap over each interval occurs at an endpoint. The calculation checks 787,728 pair events and endpoints. The minimum containing arc appears 1,872,924.745107 model days before the modern endpoint, 16 December 2026 00:00 UTC.

The endpoints are Venus at 16.127124° and the Moon and Saturn at 30.176544°. Their midpoint, 23.151834°, minimizes the worst deviation. The circular mean is 23.712894° and the median on that same arc is 24.679151°. At the same time, omitting Venus gives a midpoint of 24.704286°. The grouping therefore supplies no unique external zodiac zero. The computation is about the seven mean arguments, not a physical alignment of observed planets.

Every tested shift leaves a 14.049420° spread. Even the optimal common shift leaves a worst error of 7.024710°. An independent way to narrow the choice would require a securely dated measurement that ties the moving equinox to the stellar origin, with an explicit coordinate convention.

## Reproduction

Run python3 origins.py and then python3 compare.py using NumPy and pyerfa. The first calculation writes origins.json independently. The second searches for the planetary pattern before reading those results, then writes comparison.json and offsets.csv. Signs in the CSV use midpoint minus proposed origin, followed by the seven signed residuals in degrees. Machine precision is retained for checking the arithmetic only.
