# Can the Sun's Galactic orbit date the Kali boundary?

Vedic Discovery • 16 December 2026 • Independent dynamics test

The earlier planetary date, its elapsed duration, and every angle inferred from it are absent from the calculation. All lookbacks start at the present solar state. The sign of the angle is chosen positive into the past. Dates in the results are elapsed intervals, measured in Julian years or millions of Julian years (Myr).

## What the hypothesis predicts

[Bhāgavata Purāṇa 9.3.32](https://vedabase.io/en/library/sb/9/3/32/) gives 27 four-age cycles. [Sūrya Siddhānta I.15–17](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१) supplies the time scale. We use 4.32 Myr per mahāyuga and the entire 0.432 Myr Kali span as a search window. The assumption that 27 cycles map to 180° is a research hypothesis. The cited texts do not identify a Galactocentric direction at Kali's start.

- Uniform motion over 233.28 Myr implies 5.55556 milliarcseconds per year. The observed magnitude of Sgr A*'s apparent motion along Galactic longitude is 6.391 ± 0.005 milliarcseconds per year, dominated by solar motion. Uniform motion at the proposed rate fails this test. Neither constant rate should be assumed across a real Galactic orbit.
- An average turn takes 233.05271 Myr in the planar rotation-curve model. The model travels 277.33264° during one radial oscillation of 179.53645 Myr. Multiplying the oscillation duration by 360/277.33264 gives the long-run azimuthal period. This is 53.94739 mahāyugas, 0.09743% below 54. This comparison uses no fitted age.
- A different question asks when the Sun last reached its present azimuth. The model gives 231.77369 Myr. Its radius then need not equal the present radius. At the 233.28 Myr mark the radial difference is 1.077 kpc.
- Sweeping a 116.64 Myr interval ending anywhere within the last 432,000 years yields 170.590–170.718° in the planar baseline. Both 3D runs also stay short of 180°. Even when a change to the rotation curve forces an average of exactly 54 cycles per turn, the 27-cycle sweep is 170.39–170.52°. A noncircular orbit need not divide its azimuth equally in equal times.

## Tests of whether a date can be inferred

Take φ(t) as the unwrapped backward azimuth for lookback t. For each possible end time t between zero and 432,000 years, test φ(t+116.64 Myr) − φ(t) = 180° and φ(t+233.28 Myr) − φ(t) = 360°. This hypothesizes that the episode ends at the candidate epoch solely to test whether the proposal could supply a date. The end of the episode is not independently synchronized with the Kali boundary.

Each uniform orbit of period 233.28 Myr satisfies both equations for every t. None of the three baseline dynamical models satisfies either equation anywhere in the window. A free initial phase can be chosen for every date. The maximum swept angle over this window is about 0.767°. Neither the previous plane crossing (about 2.11 Myr ago in both 3D models) nor the previous radial turning point (more than 70 Myr ago) occurs in the window. These are diagnostic checks only.

The input data have limited precision. The five trials in fit_to_arbitrary_endpoints.csv show how adjusting a single speed offset can force a match at widely different dates. An offset near +3.92 km/s makes the 27-cycle sweep 180°, but the 54-cycle sweep is about 374.6°. Fitting the full turn instead requires an offset near −0.66 km/s and gives about 169.2° at 27 cycles. Fitting the two separately cannot establish a shared physical prediction.

Tuning the mean period to 53, 54, or 55 cycles needs offsets of +1.59, −0.087 or −1.72 km/s, respectively. These coherent shifts are sensitivity experiments on the circular-speed curve, not probability distributions. The published systematic scale is around 6 km/s in the region traversed. No exact integer ratio follows.

## Physical inputs and assumptions

- [GRAVITY Collaboration 2019](https://www.aanda.org/articles/aa/pdf/2019/05/aa35656-19.pdf) supplies 8.178 kpc. [Oyama et al. 2024](https://arxiv.org/abs/2401.02312) supplies the angular velocity 30.30 km/s/kpc, giving tangential speed 247.7934 km/s.
- [Zavada and Píška 2026](https://doi.org/10.3390/galaxies14060101) supplies the inward speed 10.5 km/s, vertical speed 7.33 km/s and Table 4 circular speeds. The planar model linearly interpolates these speeds. The code checks the tabulated radius range throughout. It uses the independently measured angular velocity for the initial tangential speed.
- Both 3D models use height +0.016 kpc, with the same position and velocity. [Solar context study](https://academic.oup.com/mnras/article/541/4/3043/8202815) motivates the height and 236 km/s local circular speed for rescaling the MWPotential2014 shape to 8.178 kpc. [galpy models](https://docs.galpy.org/en/latest/reference/potential.html) and [McMillan 2017](https://academic.oup.com/mnras/article/465/1/76/2417479) supply the 3D potentials. McMillan17 is used with its galpy internal scales 8.21 kpc and 233.1 km/s. The internal scales set the force law. They do not replace the chosen solar state.
- Static axisymmetric approximations omit time-dependent evolution, spiral structure, the rotating bar, the Sun's migration and most perturbations. A long-run average inside such a model cannot measure an exact historical orbital period. Treat the model differences as sensitivity, not confidence bounds.

## Reproduce offline

Use Python 3 and the packages in requirements.txt. In the extracted directory run:

    python3 orbit_test.py
    python3 recurrence.py
    python3 identifiability.py

The scripts require no ephemeris or prior files. The first import of McMillan17 can take some time. The output captures in log.txt, recurrence_log.txt and fit_log.txt show the reference run.

| Output | Meaning |
| --- | --- |
| models.csv | First crossings, angular sweeps, finite-window trends, full sliding-window extrema and conservation checks. The trend is the inverse slope of a linear fit to 1,200 Myr of unwrapped azimuth. Use recurrence.csv for the planar long-run average over a complete radial oscillation. Missing planar vertical crossings are marked nan. |
| recurrence.csv | Planar radial-cycle averages, perturbations and separately tuned cases |
| steps.csv | Zero through 54 mahāyugas, with normalized Jyā, Koṭijyā, angle and position |
| window.csv | 433 samples per model every thousand years. Extrema in models.csv use the continuous cubic interpolants, including stationary points between samples. |
| fit_to_arbitrary_endpoints.csv | Five candidate endpoints with the two constraints fitted separately |

In the planar run the acceleration is −v_c(R)²/R. Angular momentum gives v_phi = R_today v_phi,today / R. The Cartesian check integrates the two components directly and uses consecutive apocentres to get a second estimate of the mean period. The two planar estimates agree within 0.00001 Myr. Halving the 3D output step from 0.1 to 0.05 Myr reproduces both angular checkpoints to within 0.00001°. These checks address numerical precision only.
