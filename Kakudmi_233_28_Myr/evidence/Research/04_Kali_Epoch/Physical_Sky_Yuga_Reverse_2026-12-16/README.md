# Reversing the present sky toward the recorded yuga readings

Reference instant 16 December 2026, 00:00 UTC (05:30 IST). The calculation uses elapsed dynamical days. No ancient date, historical start longitude, or completed year count selects the best planetary fit. The saved 28.4877″ is tested separately. No modern measurement establishes a Galactic longitude for any yuga boundary.

## Three independent questions

1. **Where is the closest relative pattern using classical mean motions?** At 1,872,924.745 days back, or 5,127.78849 Julian years. The smallest arc after correcting the nine phases for their target offsets is 14.04942°. An exact pattern would have zero width. Changing to a chord-based fit shifts the result by 0.542 day. These are fitted values with many displayed digits for replication only. The classical constants can encode earlier astronomical conventions even when the search receives no calendar origin.
2. **When does the modern Sun cover 28.4877″ in Galactic azimuth?** About 4,457.50 Julian years back, conditional on that angular offset. Varying only the observed reflex rate by one standard error gives 4,454.01 to 4,460.99 years. The initial offset has no measured uncertainty because it is a hypothesis. At the best mean pattern the Galactic model instead gives 32.77147″. The difference in lookback times is about 670.29 years.
3. **How closely do the physical bodies line up?** At the best classical fit the direct Newtonian reconstruction puts Saturn at 347.05° and Jupiter at 28.00°, a separation of about 40.95° across zero. These two bodies alone exclude a tight physical conjunction in this calculation. The Moon is poorly constrained in the gravity calculation. At the conditional Galactic crossing the independent Moshier model places the seven bodies across 207.71°. Over the rate-only time interval its narrowest sampled grouping is about 33.04°. These checks are separate from the mean-phase criterion.

## Reference frames and scoring

The saved 54-sector map measures increments from an arbitrary Kṛta zero. Its 28th Kali marker at 186° has no assigned physical azimuth. The file conditional_crossings.json gives the most recent crossing of each of the 216 angular markers if today's phase is assigned 186° plus 28.4877″. The angle map assumes 54 sectors. The Galactic equation of motion takes no 54-sector period. The resulting ages describe a hypothetical angular map in a static planar force model. Their intervals need not obey the stipulated uniform yuga durations.

The independently saved yuga templates contain relative mean configurations. For Kali we seek the same direction for the seven mean arguments, a lunar apogee 90° ahead and an ascending node 180° ahead. The descending node duplicates the ascending-node information. This test allows any common longitude. It cannot select a numbered mahāyuga. The seven alone have the same target for Tretā and Kali. The lunar apogee breaks that degeneracy. We omit Ayana because no unique observable present phase of the classical trepidation was supplied. Other slow apsides and nodes are propagated for inspection and have no specified target in this test.

Today's mean phases use JPL Table 1 elements for the planets, the Earth–Moon barycentre plus 180° for the Sun, and ERFA lunar arguments reduced to the J2000 reference. Mercury and Venus are represented by their heliocentric mean arguments corresponding to the śīghras. Mars, Jupiter and Saturn also use heliocentric means. The short-range JPL coefficients are used only to initialize today's values. The physical sky uses geometric geocentric ecliptic J2000 longitudes, without light time or atmospheric refraction. Earth location within India changes the civil clock and topocentric view. It does not change these geocentric directions.

For each phase, subtract the target angle and subtract 360° × signed revolution count × days back / interval in days. Reduce modulo 360°. The minimum common containing arc is 360° minus the largest gap. Between successive pair coincidences the cyclic order is fixed. Every gap is affine, so the maximum gap over that interval occurs at an endpoint. The nine-phase search evaluates 840,155 pair events and endpoints for Kali over 6,000 Julian years. The search interval is an analysis choice, with no historical date used for selection. The alternative score minimizes the mean squared chord distance to the best common direction by refining promising two-day grid minima.

| Saved template | Best nine-phase match in Julian years ago | Residual arc |
|---|---:|---:|
| Kṛta | 1,667.10 | 57.00° |
| Tretā | 2,984.05 | 52.83° |
| Dvāpara | 4,558.94 | 48.96° |
| Kali | 5,127.79 | 14.05° |

These are separate nearest matches in the same short window. They do not represent a historical sequence. At the nominal Galactic crossing the Kali mean residual is 271.42°. Its minimum across the rate-only interval is 110.96°.

The earlier uniform estimate 5,127.786 is 1,872,923.8365 days if interpreted in Julian years of 365.25 days. The classical year of 1,577,917,828 / 4,320,000 days instead gives 1,872,968.7379 days. The fitted interval is 0.909 day longer than the first or 43.993 days shorter than the second. The coincidence in rounded year counts is sensitive to units and scoring.

## Physical checks and limits

The Solar Galactic integration uses a radius of 8.2759 kpc, current outward radial speed −11.1 km/s and magnitude 6.391 ± 0.005 mas per Julian year of the Sgr A* longitudinal reflex motion. It assumes negligible intrinsic longitudinal drift of Sgr A*. It integrates radial acceleration L²/r³ − v_c(r)²/r with angular momentum L fixed and a shape-preserving interpolation of the Cepheid rotation curve. No Galactic effect on relative planetary positions is inferred.

The present Moshier and JPL DE421 longitudes agree within 0.41″. The Moshier cross-check uses its own analytical series and loses precision in early centuries. The 4,900-year exploratory search screens every ten days for Jupiter and Saturn within 48° of the Sun, then evaluates nearby days, refining groups narrower than 32°. The best sampled seven-body arc was 11.12° about 840.21 Julian years ago. This is a search for sky groupings only. Its coverage is shorter than the classical search and it does not reach the classical candidate.

The longer direct calculation starts with all DE421 barycentric positions and velocities at the modern instant. REBOUND IAS15 integrates Newtonian point masses for the Sun, Mercury, Venus, Earth, Moon and the Mars-through-Pluto systems. Only the requested seven longitudes are scored. Relativity, figure effects, tides and minor asteroids are omitted. At the overlapping 4,457.50-year point the direct model differs from Moshier by at most 0.105° for the Sun and five planets, but by 22.25° for the Moon. That check gives no rigorous bound at the older point. Do not use the direct model to date an ancient lunar event. The two numerical tolerances test integration convergence only.

## Reproduction and provenance

The file input.json includes the present data and constants from Classical_Modern_Motions_2026-12-16.zip, Surya_Siddhanta_Yuga_Motions_and_Ayana.zip, Galactic_Phase_54_Mahayugas.zip and Solar_Orbit_54_Mahayugas_Test.zip. No earlier fitted age is used in the classical search. The current JPL kernel SHA-256 is checked by gravity.py. Run the following commands within this folder using the dependencies in requirements.txt. For the Swiss Ephemeris calls the original run used the 2.10.03 C library built from pyswisseph 2.10.3.2, with SWE_LIB set to the shared library path. The Python binding is an alternative. The archive contains neither ephemeris binaries nor third-party library code.

    python physical.py
    python check.py
    python gravity.py 1e-9
    python gravity.py 1e-11
    python verify.py

The scripts write physical_scan.json, conditional_crossings.json, results.json, sensitivity.json, the gravity results and verification.json. All output is included. Inputs and results retain machine precision for auditing.

- [Classical counts, chapter 1](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१)
- [JPL element table](https://ssd.jpl.nasa.gov/planets/approx_pos.html) and [DE421 gravitational parameters in NASA report](https://ntrs.nasa.gov/api/citations/20120001988/downloads/20120001988.pdf#page=120)
- [Oyama et al., Sgr A*](https://arxiv.org/abs/2401.02312), [Feng et al., Table 1](https://arxiv.org/pdf/2512.21780#page=5), [GRAVITY, Table B.1](https://arxiv.org/pdf/2409.12261#page=10) and [solar radial velocity](https://academic.oup.com/mnras/article/403/4/1829/1054839)
- [Moshier coverage and accuracy](https://www.astro.com/swisseph/swisseph.htm) and [REBOUND](https://rebound.readthedocs.io/)
