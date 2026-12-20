# Can a nonuniform Solar orbit average 54 mahāyugas?
Vedic Discovery · 16 December 2026

**A mean close to 54 mahāyugas is dynamically plausible. The calculations cannot establish exact equality.** The model constructed from the observed Cepheid rotation curve gives a mean azimuthal period of 232.43 million Julian years. Adding an illustrative vertical field gives 232.62 million. A full turn starting today takes about 226 million years in these models. Changing the Galactic force can shift these times substantially.

No traditional chronology, epoch of the Sūrya Siddhānta or modern planetary phase alignment enters the orbit calculation. I used the proposed period for comparison and for separately marked inverse tests. The initial states and native gravitational forces were set independently of that period. The calculations here are my own applications of published data.

## What the period means

The positive angular coordinate follows the Sun around the Galactic centre. One turn is an increase of 2π in the unwrapped azimuth. Radial and vertical motions continue throughout. Even after an exact turn the Sun can have a different radius, height and velocity. The inverse instantaneous rate, the time for one turn from a given point, and the period from the mean frequency answer different questions.

The conversion follows [Sūrya Siddhānta 1.29–39](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१). The convention assigns 86,400 seconds to a mean civil day. One mahāyuga spans 4,320,000 classical solar years or 1,577,917,828 days. I report modern periods in million Julian years (Myr), each Julian year 365.25 days. This gives 54 mahāyugas = 233,280,000 classical solar years = 233.285593 Myr. The differing year lengths account for about 5,593 years of the conversion.

## Initial state

| Quantity | Adopted value | Basis |
|---|---:|---|
| Cylindrical radius | 8.2759 kpc | [GRAVITY, table B.1](https://arxiv.org/pdf/2409.12261#page=10), distance approximated as the planar radius |
| Height | 0.0208 kpc | [Bennett and Bovy](https://arxiv.org/abs/1809.03507) |
| Radial speed, outward positive | −11.1 km/s | [Schönrich, Binney and Dehnen](https://academic.oup.com/mnras/article/403/4/1829/1054839), assuming zero mean radial drift of the local standard of rest |
| Vertical speed | +7.25 km/s | Same local approximation, also tested 9.02 km/s |
| Azimuthal rate | 6.391 ± 0.005 mas/Julian year | [Oyama et al. (2024)](https://academic.oup.com/pasj/article/76/2/163/7590550), magnitude of the reflex motion in Galactic longitude |
| Tangential speed | 250.73 km/s | Radius multiplied by the measured angular speed |

The last figure already includes the Sun’s motion relative to a circular orbit. No peculiar velocity is added a second time. A circular speed is the speed that would balance gravity at that particular radius. It need not equal the Sun’s actual tangential speed. The values are modern estimates treated as a single state. No live observation on the report date is implied.

## Forward models and tests

| Force model | Circular speed at start (km/s) | Previous turn (Myr) | Next turn (Myr) | Mean (Myr) | Mean in mahāyugas |
|---|---:|---:|---:|---:|---:|
| Cepheid rotation curve, planar | 237.16 | 231.41 | 226.30 | 232.43 | 53.80 |
| Cepheid + illustrative vertical dynamics | 237.16 | — | 226.45 | 232.62 | 53.85 |
| Irrgang model I | 242.16 | 220.47 | 214.73 | 218.92 | 50.67 |
| McMillan 2017 | 233.20 | 237.64 | 231.04 | 236.80 | 54.81 |
| Cautun 2020 | 229.90 | 245.79 | 239.18 | 246.64 | 57.09 |
| MWPotential2014 | 219.23 | 276.84 | 269.84 | 283.32 | 65.58 |

The last four are published potential implementations from [galpy](https://docs.galpy.org/en/v1.12.1/tutorials/potentials/milky_way_potentials.html), kept at their native force scales while giving them the same modern Solar state. This tests sensitivity to the force rather than reproducing each paper’s originally assumed Solar orbit. In particular the older 220 km/s normalization at 8 kpc in MWPotential2014 leaves the adopted Sun moving unusually fast relative to circular motion. The spread is a set of scenarios, not a confidence interval or an equally weighted average.

**Cepheid reconstruction.** I used the twelve radial bins of [Feng et al. (2026)](https://doi.org/10.1093/mnras/stag011), [Table 1](https://arxiv.org/pdf/2512.21780#page=5). A shape-preserving cubic interpolation gives 237.16 km/s at the adopted radius. The authors report 236.8 km/s from a different averaged fit. My use of the binned curve as an axisymmetric force is an approximation. Structure traced by young stars can include streaming motions. The authors used solar kinematic assumptions related to those here. The rotation curve and initial conditions therefore have shared systematics.

With consistent units and constant specific angular momentum L = R² dφ/dt, the planar equations are

    d²R/dt² = L²/R³ − v_c(R)²/R
    dφ/dt   = L/R²

The radial period is 178.20 Myr. Measuring Δφ between consecutive periapses gives the mean azimuthal period 2π × 178.20 Myr / Δφ. At present the inverse instantaneous rate is 202.79 Myr per turn. After 12.26 Myr the model reaches its minimum radius of 8.205 kpc. At 101.36 Myr the radius reaches 9.543 kpc. The rate changes from a maximum of 6.503 to a minimum of 4.806 mas/yr. At the next 360° crossing the radius is 8.717 kpc. At the 54-mahāyuga benchmark the accumulated angle is 370.98°, about 11° beyond a full turn. A constant-rate clock with the same mean as a variable-rate orbit does not follow its instantaneous phase.

**Vertical extension.** I added the difference Φ_Bovy(R,z) − Φ_Bovy(R,0) to the reconstructed planar potential, using MWPotential2014 as the vertical template. This preserves the measured midplane radial acceleration. The orbit reaches about 115 pc above or below the midplane. Multiplying the added potential by 0.75 and 1.25 gives 232.617 and 232.620 Myr. The matched planar and 3D frequency fits over the same 3 Gyr differ by 0.173 Myr. This construction tests sensitivity to vertical motion and is not an independently fitted Milky Way mass distribution.

**Numerical checks.** The four published potentials use DOP853 integration over 6 Gyr with an unwrapped-angle slope and a repeat fit to the first 3 Gyr. These long horizons estimate frequencies in a frozen force field. They are not predictions of the Galaxy’s evolution. The largest discrepancy between fits was about 0.112 Myr. Repeating the first crossing on a fourfold finer time grid changed it by less than 0.0001 Myr. Energy and axial angular momentum checks are recorded in the JSON. A separate velocity-Verlet code recovered the planar period and first crossing to within 0.001 Myr. Linear interpolation of the Cepheid data gives 232.40 Myr. A flat 236.8 km/s curve instead gives 228.37 Myr. The linear trend of [Põder et al.](https://www.aanda.org/articles/aa/pdf/2023/08/aa46474-23.pdf) applied locally gives 235.84 Myr. The slope matters.

## Uncertainty and inverse tests

For 4,096 sensitivity draws I perturbed the twelve binned circular speeds by their published bootstrap errors, the distance by its 0.0086 kpc formal fit error, the angular rate by 0.005 mas/yr, and the radial speed by an assumed 1.25 km/s. Independent Gaussian errors are a convenience. The draws omit correlations, common errors, spiral structure, the bar, time evolution and vertical uncertainties. The middle 95% of the draws gave 228.51–236.62 Myr for the mean and 223.04–230.07 Myr for the next turn. These sampling ranges apply only to the planar assumptions. They cannot quantify the probability of a particular integer count.

Changing the Galactic gravity normalization AFTER the independent calculations shows what equality would require. Uniformly subtracting 0.34 km/s from the tabulated Cepheid circular speeds makes the mean equal 54 mahāyugas. Subtracting 3.15 km/s instead makes the next turn equal the same duration. Those are different fits. Neither is an observation. Rescaling all forces in each published model (retaining that model’s length scale) requires local circular speeds of roughly 234.8–236.4 km/s for the mean. [Gaia EDR3 acceleration](https://arxiv.org/abs/2012.02036) provides a broad additional check. Treating the measured acceleration of 2.32 ± 0.16 × 10⁻¹⁰ m/s² as purely Galactocentric gives about 243.4 km/s at this radius with a propagated uncertainty around 8.4 km/s. This check alone cannot pick a precise orbital period.

## Consequences for a short phase interval

Over the earlier 5,127.786 classical solar years the backward solutions give 32.7722 arcseconds. The straight-line projection of 6.391 mas per Julian year gives 32.7725 arcseconds. A variable speed over millions of years has negligible impact on this short interval. If a real independent marker were 28.4877 arcseconds behind the present direction, the planar model would put that marker about 4,457.5 Julian years earlier. No such marker has been established. This does not date Kali Yuga.

## Reproduction

Run python integrate.py, python rotation.py, python vertical.py, python reverse.py and python chart.py in this order. Python 3.12 and the versions in requirements.txt were used. The native galpy potential initialization can take a minute or more. The raw outputs contain additional sensitivities. All times are in Myr unless specified. In the four native files the sampled tracks are [unwrapped radians, R in kpc, z in kpc, radial km/s] at integer Myr. Cepheid.json uses [R in kpc, radial kpc/Myr, unwrapped radians]. The image plots the nominal planar result. The VERA-only check uses the 6.365998 mas/yr refit from the prior archive in this project.
