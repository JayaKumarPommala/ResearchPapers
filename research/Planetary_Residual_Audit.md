# Venus, Saturn and Moon — native planetary residual audit

**Planetory Software / Krishna Birth Research** · 25 December 2026

## 1. Scope and verdict

Existing engine: `Native_SS_Birth_Trajectory/native_model.py`, with its phase modules. Read-only audit; no bīja, new fitting constants, modern ephemeris, birth-year assumption, or commentarial computation. Raman's and Fagan's stated dates are used solely as test coordinates, not as birth-year priors. The core uses its existing conventional Kali calendar mapping for the forward diagnostic; that is a model epoch, not an independently established historical event.

**Result:** the three active longitude routines agree with a separately coded root-text reconstruction within floating-point roundoff. This rules out the tested arithmetic, stage ordering, and sign defects as explanations of the residuals in **this version**. It does not prove that the chosen textual interpretation, epoch/ayanāṃśa conventions, or planetary theory are historically accurate. One unused helper is genuinely defective. Raman's chart is not reproduced; Fagan's exact degrees were unavailable, so only a sign-level test is justified.

## 2. Source provenance

- B.V. Raman, *Notable Horoscopes*, introduction pp. xv, xviii and chapter I, pp. 1–5. [Published source citation](https://archive.org/download/NotableHoroscopesBVR/Notable%20Horoscopes.pdf). The chart is expressly speculative. Chart label: midnight of 19/20 July 3228 BCE; ayanāṃśa 50°40′. Exact Raman chart values transcribed in the JSON, not rounded to signs.
- Cyril Fagan's result is reported second-hand in Raman pp. 4–5: 4 July 3251 BCE, with the sign placements discussed below. Fagan's original computational tables, exact coordinates, time of day, and calendar convention were not established. No degree-level residual is asserted for him.
- [Sūrya Siddhānta root Sanskrit](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_sUryasiddhAnta.htm), 1.29–54, 57–62 (rates, elapsed days, phases and meridian); 2.15–45 (jyā, epicycle sizes, quadrants, four-stage correction); 2.46–51 (bhujāntara and motion); 3.9–10 (ayana). Tabular jyā entries follow Sanskrit numeric words, not an erroneous electronic number in an explanatory parenthesis.
- Lagadha, [Ārcajyotiṣa root](https://indike.org/pramana/in.vedanga.jyotisa.rk). Independent five-year mean time model, not a substitute for Venus or Saturn theory.

## 3. Calendar and epoch integrity

Astronomical year y = 1 − BCE year; 3228 BCE is −3227, not −3228. Julian civil date 3228 BCE July 20 has JDN 542597; existing Kali reference JDN 588466 (Julian 3102 BCE February 18); difference −45,869. Fagan 3251 BCE July 4: JDN 534180, difference −54,286. JDN here labels the civil date; the engine evaluates its midnight convention, solving local apparent midnight relative to the native time coordinate, not treating the integer JDN noon as the birth time.

For the same written BCE date, the proleptic Gregorian branch is **26 days later** than the proleptic Julian branch in these cases. This is an alternative interpretation of labels, not a change of time at a known event. Actual source calendars have to be confirmed before choosing one.

The native phase is derived from 1,955,880,000 creation-to-Kali years under its textual cosmological count; 714,402,296,627 civil days from the creation coordinate to the existing Kali zero. The independent rational evaluation and active modular evaluator agree. The Moon's apogee is already 90° at Kali zero; treating it as zero is incorrect within this convention.

Mathurā native horizon parameters use latitude 27.49° N, existing meridian correction 1.89°, native obliquity arcsin(1397/3438) ≈23.97518°. At the nominal Raman and Fagan Julian dates the solved apparent midnight time offsets are −6.741 and −4.694 min respectively from the native integer day. They are not asserted historical clock readings.

## 4. Raman — quantitative comparison

Signed circular residual r = wrap(native − Raman) in [−180°,180°). Column 4 removes the solar residual: r_rel = wrap((λbody−λSun)_native − (λbody−λSun)_Raman). This cancels any common coordinate rotation, but not a difference in date or underlying planetary theory.

| Body | Published nirayaṇa ° | Native nirayaṇa ° | Raw residual ° | Solar-relative residual ° |
|---|---:|---:|---:|---:|
| Sun | 139.800000 | 149.292147 | +9.492147 | 0.000000 |
| Moon | 47.700000 | 51.094474 | +3.394474 | −6.097673 |
| Mercury | 152.800000 | 169.039135 | +16.239135 | +6.746988 |
| **Venus** | **102.900000** | **186.128284** | **+83.228284** | **+73.736138** |
| Mars | 91.100000 | 113.192205 | +22.092205 | +12.600059 |
| Jupiter | 148.900000 | 150.510577 | +1.610577 | −7.881570 |
| **Saturn** | **224.700000** | **256.789621** | **+32.089621** | **+22.597474** |
| Rāhu | 106.400000 | 90.360605 | −16.039395 | −25.531542 |
| Ketu | 286.400000 | 270.360605 | −16.039395 | −25.531542 |

Seven-classical-body raw RMS: 35.481753°. This is not a fit; target Moon is in Rohiṇī and native Moon also in Rohiṇī at this instant, but Raman elongation 267.900° is dark Aṣṭamī while native 261.802327° is Saptamī. Native lagna 75.770273° is Gemini; Raman 50° is Taurus. Native ayana correction at this time −1.883692° is not Raman's zodiac offset of 50°40′ (his convention subtracts this from nirayaṇa to get sāyana). Converting both to their respective tropical labels does not resolve the solar-relative residuals.

### 4.1 Calendar sensitivity (solar-relative residuals)

| Branch | Moon ° | Venus ° | Saturn ° | 7-body raw RMS ° |
|---|---:|---:|---:|---:|
| Julian July 20 | −6.097673 | +73.736138 | +22.597474 | 35.481753 |
| Gregorian July 20 (= Julian Aug 15) | −47.503036 | +43.959067 | −2.338478 | 41.914847 |
| Julian July 19 | −17.268319 | +74.355024 | +23.567947 | 35.298594 |
| Julian July 21 | +5.218013 | +73.058414 | +21.626521 | 36.254930 |
| Wrong BCE signed-year convention (negative control; not a valid conversion) | −128.791290 | +11.303181 | +11.391436 | 64.841079 |

The Gregorian interpretation nearly cancels the Saturn error relative to the Sun, but makes the Moon worse and leaves Venus very far off. Do not select a different calendar, date or ayana per planet. No shared conversion tested reproduces Raman.

### 4.2 Root-text correction trace (Julian diagnostic)

Starting with the signed mean longitudes (creation phases, modular reduced day products); variable circle p = p_even + (p_odd−p_even)|sin κ|; manda = inverse-jyā((p/360)sin κ). The śīghra equation uses its triangle: longitude correction equals inverse-jyā of the signed perpendicular divided by hypotenuse of perpendicular and (1 + ρ cos κ). Both use the same native table. Anomaly is apogee or śīghrocca minus the current mean/stage longitude. For inner planets use independently revolving śīghrocca; for outer planets use mean Sun. The four-stage sequence follows SS 2.41–45, not a simultaneous additive pair of final corrections.

| Quantity ° | Moon | Venus | Saturn |
|---|---:|---:|---:|
| Mean longitude | 53.841709 | 151.387223 | 266.172232 |
| Mandocca | 20.976763 | 79.644401 | 236.609592 |
| Śīghrocca | — | 311.139500 | 151.387223 |
| Half śīghra | — | +19.102449 | −3.011998 |
| Half manda | — | −0.875051 | −1.726286 |
| Intermediate | — | 169.614620 | 261.433948 |
| Full manda (luminary: only manda) | −2.747235 | −1.750808 | −3.243347 |
| Longitude after manda | 51.094474 | 149.636415 | 262.928885 |
| Full śīghra | — | +36.491869 | −6.139264 |
| **True longitude** | **51.094474** | **186.128284** | **256.789621** |

**Venus:** the mean longitude is already distinct from Raman's geocentric position; the principal divergence is a positive final śīghra (+36.491869°). Final anomaly 161.503085° lies in the positive sine half. Counterfactual only: reversing the final sign would yield 113.144546°, solar-relative residual +0.752399°, and would look attractive, but contradicts the signed triangle under this interpretation and still would not reproduce the whole chart. It is not a bug fix; do not adopt it or calibrate the phase.

**Saturn:** active manda and śīghra total approximately −9.382611°. The 32.09° raw mismatch is not caused by erroneously omitting them. Check original source calendar and the adopted historical orbital phase, rather than changing Saturn's rate.

**Moon:** starting apogee and its advance must be included; native correction −2.747235° is correctly applied. The Moon's residual after subtracting the solar shift is −6.097673°. It is sensitive to the time convention but cannot explain the other two planetary mismatches.

### 4.3 Timing, rounding, and repeated correction

| Effect (Raman instant) | Moon ° | Venus ° | Saturn ° |
|---|---:|---:|---:|
| Maximum native change over ±48 min | 0.406724 | 0.010334 | 0.000149 |
| Maximum native change over ±24 h | 12.292897 | 0.356071 | 0.004519 |
| Smooth trigonometry minus native table | −0.001945 | −0.011198 | −0.003612 |
| Bhujāntara, if evaluated (arcminutes) | −4.258619′ | −0.002836′ | +0.001927′ |

An additional bhujāntara must not be stacked onto a coordinate already converted to mean time. In particular even its magnitude is far too small to repair the major differences. The sampled maximum smooth/table difference across the 257 test instants was 0.011394° Moon, 0.088276° Venus, 0.027816° Saturn (not a proof of a global maximum). Numerical rounding does not explain 74° Venus or 23° Saturn relative discrepancies.

## 5. Fagan — sign-level audit only

Fagan's reported signs, not a numerical ephemeris, are the reference. The date-only test below uses the engine's local apparent midnight on the nominal Julian date; the actual source time is unknown.

| Body | Fagan reported | Native longitude ° | Native sign | Match |
|---|---|---:|---|---|
| Sun | Leo | 133.711360 | Leo | Yes |
| Moon | Taurus | 32.081621 | Taurus | Yes (not Rohiṇī at midnight) |
| Mercury | Leo | 137.445902 | Leo | Yes |
| Venus | Leo | 139.039147 | Leo | Yes |
| Mars | Aries | 44.064381 | Taurus | No |
| Jupiter | Virgo | 164.034050 | Virgo | Yes |
| Saturn | Aquarius | 339.941374 | Pisces | No |
| Rāhu | Libra | 176.333695 | Virgo | No |

Ketu is opposite Rāhu, native 356.333695° (Pisces), not the reported Aries; counting it would double-weight the same node axis. Score 5/8 nonredundant sign placements only. Native Venus lies in the reported sign; this does not establish accurate longitude. Saturn also lies in Pisces in the Gregorian same-label branch (337.84°). Moon can reach Rohiṇī later in the nominal day, but the source does not establish a specific clock time. Thus neither full chart nor exact Fagan residual is verified.

| Trace ° | Moon | Venus | Saturn |
|---|---:|---:|---:|
| Mean | 28.504421 | 135.571080 | 344.713625 |
| Mandocca | 163.466965 | 79.643374 | 236.609517 |
| Śīghrocca | — | 145.875569 | 135.571080 |
| Full manda | +3.577200 | −1.494837 | −7.356431 |
| Full śīghra | — | +4.962904 | +2.584180 |
| True longitude | 32.081621 | 139.039147 | 339.941374 |

Fagan's original publication with numeric table, calendar/time, and zodiac reference is the missing evidence. Do not label a comparison against Fagan's qualitative signs as an exact angular residual.

## 6. Lagadha — independent chronology layer

| Three-month convention | Civil days | Mean lunar displacement (nakṣatras mod 27) | Tithi displacement |
|---|---:|---:|---:|
| Synodic | 88.548387 | 6.532258 | 0 |
| Civil | 90 | 7.967213 | 1.475410 |
| Solar quarter | 91.5 | 9.450000 | 3 |

The sequence in Appendix I 67.61–62 explicitly gives two three-month age differences. These do not simultaneously support Garga's bright Ṣaṣṭhī to dark Aṣṭamī phase change under these exact mean conversions. A 371-sunrise bridge is a separate optional same-weekday solution with extra lunations, not a textual replacement for the two offsets. Do not apply Lagadha rates to Venus, Saturn or other planets not parameterized by that text. No absolute birth date derived in this audit.

## 7. Verified code issues and regression results

| Check | Result |
|---|---|
| Separately coded root-text rational phase and scalar four-stage algorithm | 257 instants × 9 grahas = 2,313 evaluations; max circular difference 2.274 × 10⁻¹³° |
| Proleptic Julian conversion and weekday roundtrip | 500 checks passed |
| Dated vs phase-family paths | Six checks, max <2 × 10⁻⁸° |
| Unused helper `mean_exact` | **FAIL:** truncates fractional days and omits creation phase for non-node bodies |
| Planetary constants/active kernel | No change; input and output SHA-256 identical |

`mean_exact(0, 'MoonA')` outputs 0° instead of 90°; `mean_exact(0.5, 'Sun')` outputs 0° instead of 0.4928013273°. These demonstrate actual bugs, but active `Native.mean` uses the correctly originated and fraction-preserving `modular_phase`, not this helper. Proposed correction (not applied):

```python
def mean_exact(a, k):
    # Preserve input fractions; reconstruct the same creation-origin phase.
    day = Fraction(a)
    origin = Fraction(360 * KALI_START_YEARS * REV[k], YUGA_YEARS)
    return float((origin + Fraction(360 * REV[k], D) * day) % 360)
```

If integrated later, add unit tests for positive/negative fractions, MoonA, nodes, and consistency with Native.mean; support explicit scalar input and keep array path separate. Do not claim fixing this dormant helper resolves published-chart disagreements.

**Engine SHA-256:** `15d6b80027a5f5c0de2b6ba830eb7350899dea329e2fbf1c4955508eccfbb637`.

Scope of validation: this tests the implemented longitude stages under the independently coded interpretation, not every native time/horizon, inverse solver, planetary latitude, or historical epoch equation. The exact circle interpolation and stage arithmetic may match and still differ from modern orbital positions. A phase error in historical epoch mapping independent of the tested conventional Kali mapping, or a different source edition, is not excluded. No unique common trajectory can be claimed from these comparisons.

## 8. Reproduction and next steps

Files:
- `Birth_Text_Constraint_Register.md`: chronological Sanskrit source and tier register.
- `audit_residuals.py`: read-only independent auditor, with reproducible deterministic sampling and logging.
- `residual_audit.json`: all tested date branches, per-body longitudes, circular residuals, correction-stage traces, sensitivity and phase tests.
- `residual_audit.log`: run trace.

Requires Python 3, NumPy, SciPy, and the existing engine folder containing `native_model.py`, `phase_model.py`, `variable_phase.py`. Run (no external ephemeris):

```bash
python audit_residuals.py --engine /path/to/Native_SS_Birth_Trajectory --out ./audit_output
```

Next gates: (1) authenticate Raman's civil calendar and Fagan's complete original data, (2) explicit coordinate-frame and epoch contract, with no per-body offset, (3) fix/retire dormant helper in a separately versioned change, (4) test original root-text details on time conversion and mean versus true latitude/horizon independently, (5) rerun the birth solver only with coherent text tiers and open age intervals. Keep modern observational validation separate if ever authorized. Do not choose the date or flip a sign because it happens to fit a single published body.
