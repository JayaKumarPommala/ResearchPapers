# Native Sūrya Siddhānta–Lagadha birth chronology
Reproducible research code, archived numerical results, and graha/nakṣatra alignments.

## Scope and limitations
- The native planetary kernel is the identical file used in the preceding experiments (SHA-256 15d6b80027a5f5c0de2b6ba830eb7350899dea329e2fbf1c4955508eccfbb637). No constants have been adjusted.
- The undated birth-order solver preserves Yudhiṣṭhira → Balarāma → Kṛṣṇa → Bhīma → Arjuna, leaving Nakula and Sahadeva deferred.
- Native obliquity is arcsin(1397/3438) ≈ 23.975181903708638°. Location for inherited horizon calculation: Mathura, latitude 27.49° N, longitude offset +1.89° from the reference meridian. Both dates use the same +ayana branch and upper-limb moonrise without refraction. ±48 minutes is a research allowance, not a literal textual tolerance.
- The 371 sunrise boundaries are recovered under the adopted Lagadha and weekday/month gates, not universally independent of those gates.
- Absolute-date comparison uses the conventional native Kali reference date, 18 February 3102 BCE (proleptic Julian); undated phase-family indices are NOT absolute historical dates. 3227 BCE and 4533 BCE are inputs only to the diagnostic comparison, not to the undated search.
- The search is sampled, not exhaustive; 41 distinct phase seeds at the weaker tier and 17 at the nominal-year tier. The 40,588 stored witnesses are interval representatives, not independent astronomical solutions. No unique date or historical identity has been proved.
- Five exaltations, literal three-month Appendix I offsets, and exact moonrise/midnight simultaneity are not all satisfied. See CONSTRAINT_RERUN_README.md for full caveats.
- "Star alignment" means the computed 27 equal nirayaṇa nakṣatra sectors and 108 pādas. The engine has not reconstructed observations of individual fixed stars, their RA/Dec, proper motion, or physical conjunctions. The source constraints are inherited from preceding research, not a new collation of Sanskrit editions.

> Repository note: from the repository root, run `python scripts/restore_archives.py` once to reconstruct the exact original witness archive. Then run the engine commands below in `engine/`.

## 1. Environment
Python 3.11–3.13 recommended, pip, and a C++17 compiler for the interval solver.
Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, PyArrow 25.0.1 on Linux.
Linux/macOS/Windows via WSL: unpack the ZIP into a new folder, then open a terminal there.
For WSL Ubuntu/Debian install python3, python3-venv and g++ with the system package manager.
For macOS install Xcode Command Line Tools if c++ is missing.

    cd Native_SS_Birth_Trajectory
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

## 2. Quick reproduction (no compilation or full scan)
Run against included archived witnesses:

    python reproduce.py
    python test_reproduction.py

Expected rounded results:
- 3227 BCE: minimum seven-graha angular RMS = 32.047234°.
- 4533 BCE: minimum seven-graha angular RMS = 9.542290°.
- 17 distinct nominal-year seeds compared.
- This compares circular longitude differences (not absolute date residuals or observational goodness of fit).
- Reference relative days [0, 105.938041, 477.489682, 510.996619, 1003.178792].

Outputs are in derived/. The test validates main numerical results, table sizes and kernel checksum.

## 3. Independently validate archived intervals
Compile the included C++ solver on your machine (no architecture-specific binary required):

    sh build_dbm.sh
    python verify_constraint_rerun.py

Expected: 240 grouped representatives verified, zero failed. This verifies the model and archived gates, not historicity.

## 4. Re-run the undated phase search
This step enumerates the deterministic seed sample and archive regression pool; allow time and memory.

    OPENBLAS_NUM_THREADS=1 python constraint_rerun.py
    python verify_constraint_rerun.py
    python reproduce.py
    python test_reproduction.py

The independent sample contains two million phase seeds. Solver uses six processes and preserves RNG seed 74187; numerical boundary comparisons may vary with library versions. This overwrites the working results JSON, witness GZIP and log in the extracted copy. Keep the original ZIP as a checkpoint. The original sampled pool angular_seeds_table.npy is included.

## 5. Optional full dated inversion
The original pin_date.py scans the bounded 5000–3100 BCE reference interval (code may examine edge nights beyond labelled range) and tests variable obliquity. It uses native Jyā and a separate smooth sensitivity branch. Not required for quick reproduction.

    python pin_date.py

Outputs in working directory: all_roots.csv, feasible_22_25_core.csv, feasible_22_25_full.csv, fixed_tilt_sensitivity.csv, results.json, pin.log. Archived results remain in archived_date_scan/. No modern ephemeris is substituted.

## 6. Derived alignments
| File (under derived/) | Contents |
|---|---|
| reference_birth_chart_alignments.csv | 50 rows: 9 grahas and lagna for each of 5 births; longitude, rāśi, nakṣatra, pāda and angular boundaries |
| reference_birth_timing_and_lunar_details.csv | Native and Lagadha lunar phase and nakṣatra, tithi, yoga, birth times and relative days |
| all_nominal_seed_alignments.csv | 850 rows: one representative five-person chart for each of 17 distinct nominal-year phases |
| all_nominal_seed_birth_summaries.csv | 85 individual birth summaries |
| dated_candidate_alignments.csv | Both dated Kṛṣṇa charts at upper-limb moonrise (20 rows) |
| dated_candidate_constraints.csv | Exact reference dates, moonrise timing, weekday, phase, lunar/lagna details, sampled 371-boundary Balarāma checks |
| angular_residuals.csv | Dated planetary longitudes versus one undated common representative, plus pairwise absolute circular differences |
| dated_candidate_RMS.csv | Minimum seven-classical-graha angular RMS against 17 distinct archived nominal-year seeds |
| nakshatra_sectors.csv | Equal 27-sector boundaries, 13°20′ each; pāda spans 3°20′ |
| constraint_register.csv | Active inherited source layers, operational constraints and caveats |
| comparison_summary.json | Selected numerical results and kernel checksum |

CSVs are UTF-8 with BOM for spreadsheet compatibility. Longitudes are degrees; relative times are civil days (Yudhiṣṭhira = 0 for undated charts); local apparent solar time is decimal hours. Phase-seed IDs are model-state identifiers; do not translate them directly into a BCE year. Rāhu–Ketu are antipodal; not independent bodies and excluded from the seven-graha RMS.

## 7. Code map
native_model.py — unchanged original native longitude kernel, solar/lunar geometry and calendar arithmetic.
phase_model.py, variable_phase.py, family_vector.py — undated phase family and vectorized geometry.
vj.py — Lagadha solar/lunar rates and phase windows.
chronology.py, solver_guards.py, dbm.py, dbm.cpp — continuous constraints and interval feasibility.
constraint_rerun.py — sampled common-trajectory search.
verify_constraint_rerun.py — independent grouped witness verification and analytic phase/weekday enumeration.
pin_date.py — original conditional absolute-date/obliquity inversion.
reproduce.py — new comparison/export wrapper; no planetary formula changes.
test_reproduction.py — numerical regression checks for exports.
