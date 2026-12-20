"""Test whether one angular second requires 180 years.

Fieldbook chapters 03, 05, 13  |  Vikala_Prana_180_Years_Test

Start with 1,296,000 arcseconds per turn. Apply each motion’s own period before
dividing to get time per angular second. Inspect rates.csv and distance.csv
separately. A matching unit count cannot specify an orbit.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Time per arcsecond, with rates and time bases kept separate.
Use Python 3.9+. All calculations are exact. See SOURCES.md for the textual inputs.
"""

from fractions import Fraction as F
from pathlib import Path
import csv


def output(name, header, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(name).open('w', encoding='utf8', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# I.11-17, 28-29, 34, 37. One year means a mean solar year in this model.
pranas = 6 * 60 * 60
minutes = 12 * 30 * 60
seconds = minutes * 60
divine_year = 6 * 60
M = 12000 * divine_year
sidereal_days = 1582237828
civil_days = 1577917828
sun_turns = 4320000
assert sidereal_days - civil_days == sun_turns == M
assert F(pranas, minutes) == 1 and F(pranas, seconds) == F(1, 60)
# III.9-10, the 600-cycle interpretation. Absolute travel differs from net change.
phases = 30 * 20
period = F(M, phases)
amplitude = F(3, 10) * 90
phase_rate = F(seconds, period)
path_cycle = amplitude * 4 * 3600
speed = path_cycle / period
path = path_cycle * phases
turn_equivalents = path / seconds
sun_rate = F(sun_turns * seconds, M)
assert phase_rate == 180 and 1 / phase_rate == F(1, 180)
assert speed == 54 and 1 / speed == F(1, 54)
assert path == 233280000 and turn_equivalents == 180
assert path / sun_rate == 180
assert path / 60 == 3888000 and (path / 60) / pranas == 180
# Count each rate in the appropriate native time unit.
rows = []


# Converting time per arcsecond to time per arcminute multiplies by 60. Converting angular
# speed uses the reciprocal.
def rate_row(name, rate, unit, scope):
    """Keep the quantity, unit and interpretation together so later comparisons can
    identify the underlying convention."""
    r = F(rate)
    rows.append([name, unit, r, 60 / r, 1 / r, scope])


rate_row('Daily stellar rotation', F(seconds, pranas), 'prana', 'I.11-12, I.28, XIV.15')
rate_row('Daily stellar rotation', F(seconds * sidereal_days, M), 'mean solar year', 'I.34')
rate_row('Mean Sun', sun_rate, 'mean solar year', 'I.29')
rate_row(
    'Uniform auxiliary phase',
    phase_rate,
    'mean solar year',
    'III.9-10 under 600-cycle reading',
)
rate_row(
    'Ayana correction, absolute speed',
    speed,
    'mean solar year',
    'Signed speed reverses at the two extremes',
)
# I.17. Test a hypothetical allocation of the first three ages to one circle.
ages = [F(i * M, 10) for i in (4, 3, 2, 1)]
before = sum(ages[:3])
assert before == 3888000 and before / seconds == 3 and before / minutes == 180
rate_row(
    'First three ages per circle',
    F(seconds, before),
    'mean solar year',
    'Test assumption only',
)
# This is an extra factor applied to time. XII.80 applies 60 to a circumference.
trial = before * 60
rate_row(
    'Sixty first-three-age spans per circle',
    F(seconds, trial),
    'mean solar year',
    'Additional time rule required',
)
assert trial / seconds == 180 and trial / M == 54
output(
    'rates.csv',
    [
        'Motion or timing assumption',
        'Time unit',
        'Arcseconds per unit',
        'Time units per arcminute',
        'Time units per arcsecond',
        'Meaning',
    ],
    rows,
)
# Directly require the desired rate and solve for the implied period.
target = 180
T = target * seconds
assert T == trial and T / period == 32400 and F(T, M) == 54
assert F(target, divine_year) == F(1, 2)
# Compute angular distance subtended by one mahayuga for the proposed independent motion.
assert F(M, target * 60) == 400
# Do not turn angular travel into elapsed years by dropping a unit.
output(
    'distance.csv',
    ['Quantity', 'Value', 'Unit or qualification'],
    [
        ['Ayana phase period', period, 'solar years'],
        ['Maximum correction', amplitude, 'degrees'],
        ['Absolute correction path per cycle', path_cycle / 3600, 'degrees'],
        ['Absolute correction path per mahayuga', path, 'arcseconds'],
        ['Same path', path / 60, 'arcminutes'],
        ['Same path', turn_equivalents, 'whole-circle equivalents'],
        ['Net correction over one mahayuga', 0, 'arcseconds'],
        [
            'Time to cover same distance by daily rotation',
            turn_equivalents,
            'sidereal days',
        ],
        ['Time to cover same distance at mean solar rate', path / sun_rate, 'solar years'],
        ['Duration for one arcsecond at mean solar rate', 1 / sun_rate, 'solar years'],
        ['Period implied by assumed 180 solar years per arcsecond', T, 'solar years'],
    ],
)
print(
    'All checks passed. Stellar rotation uses', F(pranas, seconds), 'prana per arcsecond.'
)
print(
    'Total absolute correction:',
    path,
    'arcseconds, equivalent to',
    turn_equivalents,
    'turns.',
)
print('Proposed time per arcsecond requires', F(T, M), 'mahayugas per turn.')
