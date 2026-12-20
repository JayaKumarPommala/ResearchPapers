"""Repeat the six-concept comparison with an explicit time-unit audit.

Fieldbook chapters 03, 04, 11  |  Sun_and_Planets_Six_Concepts_Revised_Audit

Carry the number of stellar rotations and civil days as separate integers. Use
time_unit_check.csv to see where replacing one kind of day with another changes
the inferred speed. The revised results coexist with the earlier audit.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 reproduce.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Run python3 reproduce.py. No outside data, fitted dates or candidate Galactic period.
Exact ratios use the received Surya Siddhanta constants. See README.md for sources.
"""

from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal, localcontext
import csv


def write(filename, head, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(filename).open('w', newline='', encoding='utf8') as file:
        w = csv.writer(file)
        w.writerow(head)
        w.writerows(rows)


def decimal(x):
    """Convert an exact quantity for reporting. Keep the original fraction for identity
    checks."""
    with localcontext() as ctx:
        ctx.prec = 40
        return format(Decimal(x.numerator) / Decimal(x.denominator), '.12f')


# SS I.11–20, 28–41. All years below are in the text's mean solar scale.
M = 12_000 * 360
K = 1_000 * M
star = 1_582_237_828
civil = 1_577_917_828
sun = 4_320_000
moon = 57_753_336
solar_apse = 387
minutes = 12 * 30 * 60
arcsec = minutes * 60
assert star - sun == civil and minutes == 60 * 60 * 6 and arcsec == 1296000
sid_day = F(civil, star)
assert F(1, sid_day) - F(sun, civil) == 1
out = []


# A unit and a source belong to every row. Numbers with the same digits can still
# represent different quantities.
def add(q, val, unit, ref, meaning):
    """Keep the quantity, unit and interpretation together so later comparisons can
    identify the underlying convention."""
    x = F(val)
    out.append([q, x, decimal(x), unit, ref, meaning])


add(
    'Shared stellar rotation',
    sid_day,
    'mean civil day',
    'SS I.34,37,39 and XII.73, XIV.15',
    'One sidereal day',
)
add(
    'Shared stellar rotation on a 24-hour clock',
    sid_day * 86400,
    'seconds',
    'SS I.34,37',
    '86400 seconds per mean civil day by convention',
)
add(
    'Mean solar circuit relative to zodiac',
    F(civil, sun),
    'mean civil days',
    'SS I.29,37',
    'One mean solar year',
)
add(
    'Rise to rise in the mean model',
    F(civil, star - sun),
    'mean civil day',
    'SS I.39, XIV.18',
    'Relative turn of the two rates',
)
add(
    'Motion of the solar apse',
    F(K, solar_apse),
    'solar years',
    'SS I.41',
    'A direction of the solar model, not the Sun and planets as a group',
)

# SS XII.80–90. A distance divided by a speed is only an orbital period if the
# path and the speed belong to the same body making that very circuit.
D = moon * 1000 * 324_000
v = F(D, K)
Csun = F(D, sun * 1000)
Cstar = Csun * 60
assert D == 18_712_080_864_000_000 and Cstar == 259_890_012
assert Csun / v == 1
add(
    'Solar circumference before rounding',
    Csun,
    'yojanas',
    'SS XII.81–86',
    'Mean solar path',
)
add(
    'Stellar circumference',
    Cstar,
    'yojanas',
    'SS XII.80,89',
    'Different from the solar path',
)
add(
    'Reference circumference',
    D,
    'yojanas',
    'SS XII.81–82,90',
    'Also the accumulated mean distance in a kalpa',
)
add(
    'Common linear rate under the SS convention',
    v,
    'yojanas per year',
    'SS XII.81–82',
    'Model rate on each separate path',
)
add(
    'Stellar length divided by model rate',
    Cstar / v,
    'solar years',
    'SS XII.80–82',
    'Distance equivalent along separate paths',
)
add(
    'Reference distance divided by model rate',
    D / v,
    'solar years',
    'SS XII.81–82',
    'Recovers input kalpa by construction',
)

# SS III.9–10 under the commentary's interpretation
cycles = 30 * 20
amplitude = F(3, 10) * 90
period = F(M, cycles)
path = cycles * 4 * amplitude
add('Auxiliary phase period', period, 'solar years', 'SS III.9–10', 'Repeating correction')
add('Auxiliary phase turns', cycles, 'turns per mahayuga', 'SS III.9–10', 'Phase parameter')
add(
    'Accumulated correction',
    path / 360,
    'circle equivalents per mahayuga',
    'SS III.9–10',
    'Sum of absolute changes',
)
add(
    'Net correction after all cycles',
    0,
    'degrees',
    'SS III.9–10',
    'Returns to starting correction',
)
assert period == 7200 and path / 360 == 180 and path * 3600 == 233280000

# Bhagavata numbers are kept separate from the Surya Siddhanta distance system.
ghatis = 4 * 15
circ = 9 * 10_000_000 + 51 * 100_000
per_muhurta = 34 * 100_000 + 800
count = F(ghatis, 2)
add(
    'Four station time',
    ghatis,
    'ghatikas',
    'BhP V.21.7–11',
    'Four quarters of the local day',
)
add(
    'Duration in muhurtas',
    count,
    'muhurtas',
    'BhP III.11.8 and V.21.10–11',
    'Two nadikas per muhurta',
)
add('Manasottara circumference', circ, 'Puranic yojanas', 'BhP V.21.7', 'Quoted length')
add(
    'Rate times day under uniform-rate reading',
    per_muhurta * count,
    'Puranic yojanas',
    'BhP V.21.12',
    'Check against V.21.7',
)
add(
    'Unreconciled difference',
    per_muhurta * count - circ,
    'Puranic yojanas',
    'BhP V.21.7,12',
    'No input was adjusted',
)
assert per_muhurta * count - circ == 6924000
write(
    'calculations.csv',
    ['Quantity', 'Exact', 'Decimal', 'Unit', 'Source', 'Interpretation'],
    out,
)


# Symbolic identity in each Cartesian component, treating R(t), local body offset
# and local observer offset as independent symbols. There is no Galactocentric
# term in an internal difference. This makes no assertion about external data.
def subtract(u, v):
    """Compute the relative motion by removing the reference contribution with its sign
    intact."""
    return tuple(a - b for a, b in zip(u, v))


body = (1, 1, 0)
observer = (1, 0, 1)
assert subtract(body, observer) == (0, 1, -1)
print('Shared rotation in civil days:', decimal(sid_day))
print('Mean solar circuit in civil days:', decimal(F(civil, sun)))
print('Solar apsidal period in solar years:', decimal(F(K, solar_apse)))
print('Distance equivalents:', Cstar / v, D / v, 'solar years')
print('All tests passed. Additional solar-system orbital period remains unconstrained.')

# Separate time-unit check of SS I.17-20. No input to the orbital tests.
kali = F(M, 10)
transition = 4 * kali
intervals = 14 + 1
assert 14 * 71 * M + intervals * transition == K
assert transition == 1728000 and intervals * transition == 25920000
assert intervals * transition / kali == 60
write(
    'time_unit_check.csv',
    ['Scope', 'Solar years', 'Kali-yuga durations'],
    [
        ['One transition', transition, transition / kali],
        [
            'All transitions including initial interval',
            intervals * transition,
            intervals * transition / kali,
        ],
    ],
)
