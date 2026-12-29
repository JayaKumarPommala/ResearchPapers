# Constraint-only common trajectory rerun — 2026-12-25
No named calendar year, no lifespan prior, no modern ephemeris, no constant calibration.
The existing phase family, jyā table, manda/śīghra, solar events and lunar-limb geometry are reused. Native epsilon = arcsin(1397/3438) = 23.975181903708638°; Mathura latitude as previously used (27.49° N). ±48 min is a sensitivity allowance, not a literal Sanskrit tolerance. The previously fixed 371-sunrise gap and Rahu/Ketu exaltation are removed. Weekday convention: inherited reference weekday residue 3, sunrise-to-sunrise, not a dated weekday inference.
 
Run: python constraint_rerun.py; python verify_constraint_rerun.py. Dependencies: numpy, scipy, pyarrow, C++ DBM shared library (included; rebuild using dbm.cpp on other platforms). The original kernel is frozen except the logging file open mode in family_vector.py (append instead of truncation). The initial import did open inverse.log in truncate mode, so its prior contents could not be retained; new rerun logs are separate. The reference B/K month conventions are the inherited 40° full-moon windows (amanta/purnimanta), and an explicit solar-longitude proxy for the third branch, not three equally attested calendar systems.
 
## Results
- 2,000,000 deterministic independent phase samples; 285,393 reference Wednesday; 84 K geometry candidates.
- Additional 250 sampled archive K candidates and one old regression seed. All 335 evaluated. Archive sample is pre-screened on the old 371/node/exaltation assumptions, so independent and archive results must not be pooled for frequency estimates.
- 38,018 sampled feasible order/age representatives; 2,570 additional nominal-year representatives; 41 distinct phase seeds at the weaker tier, 17 at nominal-year tier. 240 grouped representatives all independently verified (0 failed).
- All sampled witnesses have 371 sunrise boundaries. Analytic enumeration of all inherited VJ B/K windows within the age envelope (0–740 sunrise intervals, a conservative elapsed-time bracket of g+0.25..g+0.75 day) also retains only 371 among multiples of seven.
- Three-month Appendix I offsets remain a separate inconsistent branch: 3 synodic/civil/solar months produce 0°, 17.704918°, 36° mean elongation advances, incompatible with B-to-K phase difference [192°,216°]. Literal one-year Pāṇḍava intervals are also incompatible with the user-prescribed K<H<A sequence and K→A=3 months. No text is emended.
- Five exalted planets and Bava on Krishna Ashtami are NOT met. Near-midnight geometric fits still do not establish simultaneous exact solar midnight and moonrise. No unique epoch or unique birth trajectory claimed.
- B time sampled at 17 points per central-day interval; A intervals and DBM bounds solved continuously. Sampled phase-space search is not exhaustive. Results do not imply uniqueness. Nakula and Sahadeva deferred.
- constraint_rerun_results.json: 240 groups, ranges of sampled witnesses plus representative and projected A interval.
- constraint_rerun_witnesses.jsonl.gz: all 40,588 representatives. These are not 40,588 distinct phase trajectories.
- constraint_rerun_verification.json: independent group replay and exact rational three-month gate.
