# Kakudmī’s 27 cycles and the Dasa–Yuga Framework

**Vedic Discovery · Source check and numerical test · 15 December 2026**

## Main finding

The numerical overlap with S. Swaminathan’s 2025 [Dasa–Yuga Framework](https://www.ijfmr.com/papers/2025/5/57979.pdf) extends further than the previously identified 233.28 million years. The paper gives a common unit of 10,800 years, 400 such units per classical mahāyuga and 21,600 per proposed Galactic orbit. It also explicitly mentions the number of arcminutes in a circle. Its figures therefore imply 54 classical mahāyugas per turn and 27 per half-turn. This narrows the case for originality. The paper’s own limitations on page 14 describe its physical interpretation as unconfirmed.

The strongest defensible contribution for this project is to specify the Kakudmī interpretation, distinguish ordinary cycles from manvantara boundaries, and test the resulting hypothesis against alternatives. I found no explicit Kakudmī identification in the paper. A search of one text cannot establish priority.

## How the two derivations meet

| Source or operation | Result | Role |
|---|---:|---|
| [Bhāgavata 3.11.19](https://vedabase.io/en/library/sb/3/11/19/) | 12,000 divine years × 360 = 4,320,000 human years | Classical length of a complete mahāyuga |
| [Bhāgavata 9.3.32](https://vedabase.io/en/library/sb/9/3/32/) | 27 cycles | Narrative interval without an assigned angle |
| [Swaminathan, pp. 2–3](https://www.ijfmr.com/papers/2025/5/57979.pdf#page=3) | LC = 30 × 360 = 10,800 years | Author’s chosen time unit |
| [Swaminathan, p. 6](https://www.ijfmr.com/papers/2025/5/57979.pdf#page=6) | 21,600 LC per proposed revolution | Also draws attention to 21,600 arcminutes |
| [Swaminathan, p. 7](https://www.ijfmr.com/papers/2025/5/57979.pdf#page=7) | 40 LC for classical Kali, 400 LC for the classical mahāyuga | This passage compares classical totals with the author’s other time scales |
| Vedic Discovery calculation | 21,600 / 400 = 54 | Whole cycles per proposed revolution |
| Kakudmī calculation | 27 × 400 = 10,800 LC | Exactly half of the assumed 21,600 LC turn |

The two occurrences of 10,800 have different units. One is years per LC, the other is the number of LCs in 27 mahāyugas. Assigning 1 LC to 1 arcminute converts time to angle by definition. The paper mentions the arcminute correspondence and gives the numerical ingredients. This distinction matters when attributing the explicit 400′ mapping.

A second way to see the dependency is to express the paper’s unadjusted 259.2 million years as 60 classical mahāyugas. Its chosen 0.9 multiplier converts 60 to 54. Reversing the operation gives 2 × 27 / 60 = 0.9. The equality is algebraic. Neither route supplies a measured Galactic period.

## What to keep in the design

1. **Store classical durations separately from each scaling hypothesis.** Use Earth years for arithmetic. Treat the 10,800-year LC as an optional display unit. It works exactly for the four complete ages. The smallest dawn of 36,000 years spans 3⅓ LC, so rounding all transitions to whole LCs would introduce an error. For these traditional durations a 3,600-year unit also works, with three units per LC.
2. **Keep the classical sandhi rule.** [Sūrya Siddhānta 1.16–20](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१) counts the internal twilights in a mahāyuga, gives 71 mahāyugas per manvantara and supplies a Kṛta-length sandhi and an initial dawn. In LC units a classical sandhi is 160. Thus 14 × (71 × 400 + 160) + 160 = 400,000 LC = 4.32 billion years. The classical total has zero residual.
3. **Separate counts from angles.** The number of pairs of actual cycles 27 positions apart is 14 × (71 − 27) = 616 within a Manu and 13 × 27 = 351 across a boundary. These counts hold without any Galactic assumption. In the uniform 54-cycle model their same-phase time gaps translate to 180° and 182°40′. The latter includes one sandhi. It does not apply to the proposed first-to-28th-cycle comparison within Vaivasvata.
4. **Define the quantity to test before choosing a period.** For a candidate of N cycles, the uniform time-to-angle rule is 360° × elapsed years / (N × 4,320,000). Keep this angle distinct from the azimuth obtained by integrating the orbit. Sine, cosine and Jyā evaluated at a prescribed angle cannot independently validate the duration.

## Two numerical cautions

**The π analogy.** Swaminathan’s p. 6 arithmetic leaves 12,000 − 14 × 854 = 44 LC. Dividing this residual over 14 blocks gives 22/7 LC per block, close to π numerically. Page 7 discusses this as an interpretation. The remainder depends on the paper’s 854-LC block and 12,000-LC target. In the classical count the initial dawn already closes the total. An added π term would change it.

**The age totals.** Page 7 prints 1,200 + 2,800 + 3,600 + 4,800 and reports 14,400. The printed values sum to 12,400. [Bhāgavata 3.11.19](https://vedabase.io/en/library/sb/3/11/19/) gives 2,400 for Dvāpara, bringing the total to 12,000. The paper separately constructs 14,400 as 120 × 120. That is a different premise.

A small correction to the supplied review also matters. With a 210–260 million year window, the integer arcminute screen admits 54 and 60. The 48-cycle period is 207.36 million years, outside the window. The screen was identified after considering 54 and hence is exploratory.

## Model comparison

I implemented the three-dimensional axisymmetric force law using the shape of [Bovy’s MWPotential2014 as documented by galpy](https://docs.galpy.org/en/v1.12.1/tutorials/potentials/milky_way_potentials.html). The default galpy scale is 8 kpc and 220 km/s. I rescaled the length and velocity units to 8.23 kpc and 236 km/s following the inputs adopted by [Gonzalez (2025), Table 1 and the discussion around Fig. 21](https://doi.org/10.1093/mnras/staf1149). Initial height is 16 pc, inward velocity 10 km/s, azimuthal velocity 247 km/s and vertical velocity 7.3 km/s. The code implements these assumptions directly. The period and scores below are my calculations.

I measured accumulated unwrapped azimuth around the Galactic center in a fixed, non-rotating frame. I divided the time from 500 million years before to 500 million years after the present by the total number of azimuthal turns. The resulting finite-window mean period is 228.3035 million years. The past and future halves separately give 228.38 and 228.23 million years. The orbit has eccentricity 0.0611 and maximum absolute height 103.47 pc, consistent with the published rounded 0.061 and 103 pc. The checks support the numerical implementation. They do not measure a billion years of the Sun’s motion.

| Candidate | Proposed period in million years | Absolute gap in million years | Backward angle over the proposed period |
|---|---:|---:|---:|
| 53 | 228.96 | 0.66 | 361.55° |
| 54 | 233.28 | 4.98 | 367.65° |
| 55 | 237.60 | 9.30 | 373.72° |

The last column is a separate calculation from the nominal 3202 BCE reference used in the project. At 27 cycles the backward angle is 176.48°, short of 180° by 3.52°. The nominal reference date is an assumption. Time spent traveling or in conversation has no independently measured duration here.

**Sensitivity.** Holding the other inputs fixed and varying the Sun’s peculiar velocity along rotation from 11 to 13 km/s increases the mean period to 231.31 million years, making 54 the closest candidate. At 9 km/s it falls to 225.45 million years and 53 is closest of the three tested. The 53–54 midpoint is 231.12 million years. These changes are sensitivity examples. They provide no statistical confidence level or estimate of the probability of each candidate. The static model omits the bar, spiral structure and Galactic evolution.

**Verdict.** The default comparison in this experiment favors 53. The ranking can change within plausible input variation. Treat the physical period as unresolved and the construction as a mathematical hypothesis with explicit prior work. A stronger follow-up would fix the candidate set, comparison metric, external datasets and full covariance treatment in advance, then test on independent Galactic models.

### Reproduction

Run `python compare.py` with NumPy and SciPy installed. The script creates `model_results.csv` beside itself. The first row is the central calculation. The next eight vary one input at a time. The script checks conservation of angular momentum, reruns the central case with a smaller maximum time step and checks the cycle arithmetic.
