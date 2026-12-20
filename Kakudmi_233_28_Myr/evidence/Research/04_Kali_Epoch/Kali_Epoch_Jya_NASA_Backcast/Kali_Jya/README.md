# Reversing Sūrya Siddhānta phases from NASA/JPL Horizons

**Reference instant** 15 December 2026 at 12:00 TDB, JD 2461390.0. The calculation uses no ancient calendar target or historical ephemeris query. It tests whether the classical phase pattern can be recovered, not whether a yuga is a physically observable event.

## Result

The nine-angle fit returns a lookback of 1,872,924.583 model days, about 5,128 Julian years. Its root mean square (RMS) angular mismatch is 4.90°. Digits in the files identify the numerical solution and carry no claim of calendar precision. The free longitude origin is 22.870° east of the J2000 equinox.

The Sun-to-Earth direction in the orbit plane at the selected solution is approximately **206.46°** from that equinox. The alternative modern mean inputs give **206.24°**. These estimates combine a fitted angle with a classical correction. They are not observations of the ancient Earth. NASA's geometric Earth longitude at the modern reference instant is 83.145°. Longitude alone does not give a 3D position or distance.

## Run

With Python 3, NumPy and pyerfa installed, run these commands from the extracted folder. The archived NASA replies are sufficient for an offline run.

    python3 results.py
    python3 jya.py
    python3 sensitivity.py
    python3 verify.py

The reference environment used NumPy 2.3.5 and pyerfa 2.0.1.5. The optional get_data.py uses curl to retrieve missing Horizons replies at the modern reference instant. NASA/requests.txt records each URL.

## Evidence and method

1. [Sūrya Siddhānta I.15–17, 29–41, 45–47 and 57–58](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१). The reference alignment is at the end of Kṛta. The subsequent Tretā and Dvāpara span 5/10 of the 4,320,000-year cycle. An even revolution count returns to its starting direction after that interval. An odd count moves 180°. The seven mean directions return to 0°. The Moon's ascending node stays at 180°, and the lunar apogee goes from 270° to 90°. Mercury and Venus use their śīghra phases. The node has a signed count of −232,238. Ketu is opposite the node and adds no independent constraint.
2. [NASA/JPL Horizons](https://ssd.jpl.nasa.gov/horizons/manual.html) supplied DE441 elements at one instant in the J2000 ecliptic frame. For each orbit use ascending node + argument of periapsis + mean anomaly. For the mean Sun reverse the heliocentric Earth–Moon barycenter direction. Use the Moon relative to Earth. Earth center is queried separately to give the present geometric longitude. An osculating mean anomaly is only a proxy for a long-term mean angle. The nine angular constraints are equally weighted, and the three lunar quantities share the same lunar state.
3. The comparison model uses [JPL approximate elements, table 1](https://ssd.jpl.nasa.gov/planets/approx_pos.html) only at the modern instant and ERFA IERS 2003 lunar arguments. Lunar longitude is F + Ω and apogee is F + Ω − l + 180°. The mean directions are rotated into the J2000 frame. The lunar apogee changes by about 11° between input methods.
4. Each reverse angular rate is based on 360° times the signed cycle count divided by 1,577,917,828 days. For each trial number of elapsed days subtract rate times elapsed days and the ideal target from today's direction. Fit one common angular origin to these residuals and minimize their wrapped RMS. Allow the entire 432,000 Sūrya Siddhānta years of Kali. Model days are taken as uniform days for the comparison. A Julian year means 365.25 days.
5. The search enumerates relative windings of the fastest and slowest angles, including the limits. Each crossing defines a local unwrapping. Least squares then gives the continuous time offset. A solution with all pairwise errors below 90° can be recovered on its crossing branch because the shift to that crossing changes every difference by less than 90°. The nine-angle winner has a pairwise spread under 15°. The CSV lists separated minima at least one model year apart. The age is the fitted duration, not a date supplied by a calendar.
6. [Sūrya Siddhānta II.15–22, 29–45](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_२) supplies the Jyā interpolation and corrections. The main calculation uses the project’s 24-step quadrant table with radius 3,438 and step 225 arcminutes. The explicit array in jya.py avoids digit transcription issues in online texts. A continuous sine calculation checks interpolation. For interpreting the inner planets and the four correction steps see [Burgess translation and notes](https://upload.wikimedia.org/wikipedia/commons/2/2b/Translation_of_the_S%C3%BBrya-Siddh%C3%A2nta%2C_A_Text-Book_of_Hindu_Astronomy%3B_With_Notes%2C_and_an_Appendix_%28IA_jstor-592174%29.pdf).
7. The elapsed solar years since the start of motions at the Kali boundary are 1,953,720,000 + 2,160,000. The solar apogee is therefore 387 × 360° × 1,955,880,000 / 4,320,000,000 modulo 360°, or 77.13°. At the recovered mean Sun of 1.478° in the fitted frame, use the Jyā of the apogee minus this mean. Its normalized magnitude reduces the 14° epicycle by up to 20 arcminutes. Invert the resulting scaled Jyā to add 2.108° to the mean Sun. Reverse by 180° to obtain Earth's direction. The fitted origin then takes 183.586° to 206.456° in the J2000 frame. Imposing an exact zero mean Sun instead gives 182.121° in the classical frame. These are different questions.
8. A separate estimate of the Solar System's displacement follows only after adopting the elapsed time. [NASA's rounded Galactic period](https://science.nasa.gov/sun/facts/) gives 0.00803° by uniform scaling. The local [Sgr A* apparent proper motion](https://arxiv.org/abs/2401.02312) gives 32.77 arcseconds, about 0.00910°. At [8,178 pc](https://www.aanda.org/articles/aa/pdf/2019/05/aa35656-19.pdf) this is approximately 4.24 light-years behind the present position along Galactic rotation. This local estimate omits radial and vertical motion. It does not enter the epoch search.

## Sensitivity and limitations

- Changing to modern mean inputs gives 1,872,924.786 days and 4.44° RMS. A small numerical time difference between two input choices is not a confidence interval.
- With the seven main phases and a free origin, a different recurrence around 367,028 years ago ranks first. The 5,128-year candidate ranks second. With the node and apogee included the 5,128-year candidate is first and the next separated candidate is about 292,317 years ago with 7.34° RMS.
- With a free origin, only three of nine single omissions preserve the leading 5,128-year solution. The fixed-origin tests at 20°, 22° and 24° are illustrative sensitivity cases chosen after the fit. All three recover the short interval with both seven and nine phases.
- These tests recover a model epoch. Modern rates, ancient mean-motion constants and a uniform day scale are imperfectly compatible. Long-run drift, unknown longitude origins, different lunar conventions and repeated solutions preclude a unique physical or historical identification.

## Files

- phases.csv gives the inputs, signed motions, ideal targets, recovered angles and residuals in degrees.
- ranks.csv gives the five leading separated solutions for each test. The residual column for an omitted or unused direction is a prediction, excluded from its score. The EMB residual represents the Sun proxy.
- positions.csv gives geocentric classical longitudes, plus the heliocentric Earth. The ideal rows impose the exact classical targets. The backfit rows retain the angular residuals of the inverse fit. J2000 proxy columns rotate the classical numbers by the inferred origin.
- origins.csv records the fixed-origin stress tests. sensitivity.txt includes today's Earth position.
- verify.py checks all 70 rows by independent angle rotation with Jyā and Koṭijyā and integer modular reduction. check.txt records the results. This verifies the numerical work only.
