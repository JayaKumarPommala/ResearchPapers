# Testing 2230 BCE and 5828 BCE against two Kali templates

2230 BCE is closer in both models. Neither year reproduces the recorded geometry. These are mean-motion tests using the same starting phases as Kali_Mean_Longitudes_Two_Siddhantas.zip. The calculation uses no ancient reference date to set the phases. It does not reconstruct a true observed sky.

## Results in degrees

Each cell gives the smallest possible worst angular error from the selected template, measured relative to the Sun, among exact mean Sun–Moon conjunctions. Zero would be an exact relative fit. The two columns for each year are optimized separately.

| Model | 2230 BCE, seven | 2230 BCE, ten | 5828 BCE, seven | 5828 BCE, ten |
|---|---:|---:|---:|---:|
| Sūrya Siddhānta | 95.09 | 95.09 | 130.67 | 138.49 |
| Bhāskara, supplied table | 99.37 | 135.10 | 136.07 | 136.07 |
| Bhāskara, treating the given node as westward | 99.37 | 112.20 | 136.07 | 136.07 |

The seven comprise the Sun, Moon, Mars, Mercury's śīghrocca, Jupiter, Venus's śīghrocca and Saturn. The ten add the solar and lunar apogees and ascending lunar node. The Sun sets the angular origin. The strict search imposes the mean Moon's coincidence. Only the remaining arguments discriminate among those events. In 5828 BCE the best Sūrya seven-point event is on 27 December and adding all three other arguments moves the optimum to 28 November.

The complete 8,000-Julian-year search covers 98,949 exact mean conjunctions per model. The best seven-point events remain 5,127.789722 and 5,127.788699 Julian years before 16 December 2026 at 00:00 UTC. Their maximum errors are 8.83° and 18.31°. These best fits do not establish a historical starting date.

## Date and method

BCE labels use astronomical year 1 minus the BCE year. Dates are proleptic Julian calendar labels in terrestrial time (TT), with a parallel Gregorian check. They are not reconstructed Ujjain civil dates. Both systems select the same strict winning instants for each score despite different year boundaries. The Julian calendar windows each contain 13 conjunctions per model.

For each argument take today's mean phase, subtract its rate times elapsed days and subtract the corresponding Sun position and target. Wrap the error into the range from −180° to +180°. Rates use each model's signed revolution count and civil days per kalpa. The largest absolute error is minimized. The time offset field years_from_original_fit is positive for later events and negative for earlier ones. The reference is each model's best seven-argument event from the previous 6,000-year search.

For the relaxed test, remove the conjunction constraint and include the Moon in the error. Evaluate every slope change and pairwise crossing of the absolute wrapped errors and both time limits. The new year boundary is excluded by using a point 10⁻⁸ day inside the year where needed. The minimum ten-point Sūrya errors are 88.67° and 133.30°.

## Files

- inputs.json contains the previous modern mean phases, revolution counts and supplied angular targets. Mercury and Venus label the śīghrocca arguments.
- events.csv lists all exact conjunctions in the requested calendar windows with signed angular errors in degrees.
- results.json contains the best results, all of the requested years' events, and sensitivity tests. Dates use month-day order following the BCE year.
- Run python3 compare.py with NumPy and Skyfield installed, then python3 verify.py. The latter independently verifies all strict Julian-window scores with rational arithmetic and a separate calendar formula.
