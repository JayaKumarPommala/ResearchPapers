"""Recover classical circumferences and conditional timescales.

Fieldbook chapters 03, 04, 05  |  Kala_Ksetra_Gati_Sanskrit_and_Calculations

Calibrate a total path with the lunar circuit and lunar revolution count. Divide
by the turns of each argument. Compare the rounded values in
classical_circumferences.csv, including the one-yojana Mercury discrepancy. The
lengths in hypotheses.csv assume a common linear speed.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 reproduce.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Exact-rational checks for the classical scaling rule. Run with Python 3.9+.
Verse references and assumptions are in README.md. No live data or fitted epoch.
"""

from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal, localcontext
import csv


def dec(f):
    """Convert an exact quantity for reporting. Keep the original fraction for identity
    checks."""
    with localcontext() as ctx:
        ctx.prec = 36
        return format(Decimal(f.numerator) / Decimal(f.denominator), '.6f')


def save(name, headers, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(name).open('w', encoding='utf8', newline='') as out:
        w = csv.writer(out)
        w.writerow(headers)
        w.writerows(rows)


# Surya Siddhanta I.13-20, 28-40 and XII.80-90.
M = 12000 * 360
K = 1000
seconds = 12 * 30 * 60 * 60
moon = 57753336
moon_path = 324000
D = moon * moon_path * K
assert D == 18712080864000000
# Nodes use magnitude for circumference. Equal mean rates form one entry.
given = [
    ('Moon', moon, moon_path, 'XII.85'),
    ('Mercury sighra', 17937060, 1043209, 'XII.85'),
    ('Venus sighra', 7022376, 2664637, 'XII.86'),
    ('Mean Sun group', 4320000, 4331500, 'XII.86'),
    ('Mars', 2296832, 8146909, 'XII.87'),
    ('Lunar apogee', 488203, 38328484, 'XII.87'),
    ('Jupiter', 364220, 51375764, 'XII.88'),
    ('Lunar node', 232238, 80572864, 'XII.88'),
    ('Saturn', 146568, 127668255, 'XII.89'),
]
rows = []
for name, n, c, ref in given:
    C = F(D, K * n)
    period = F(M, n)
    assert C / period == F(D, M * K)
    status = (
        'calibration input' if name == 'Moon' else 'agrees' if round(C) == c else 'differs'
    )
    rows.append([name, ref, n, c, C, dec(C), round(C), round(C) - c, status])
# Divide a kalpa path by the number of solar revolutions during that same kalpa.
sun = F(D, 4320000 * K)
stellar = sun * 60
assert stellar == 259890012
rows.append(
    [
        'Stellar circumference',
        'XII.80,89',
        'separate rule',
        259890012,
        stellar,
        dec(stellar),
        round(stellar),
        0,
        'agrees',
    ]
)
save(
    'classical_circumferences.csv',
    [
        'Motion',
        'Text',
        'Turns per mahayuga (magnitude)',
        'Text yojanas',
        'Calculated exact',
        'Calculated decimal',
        'Nearest integer',
        'Rounded minus text',
        'Result',
    ],
    rows,
)
assert [r[0] for r in rows if r[-1] == 'differs'] == ['Mercury sighra']
assert sum(r[-1] == 'agrees' for r in rows) == 8
# Time and angle, keeping the type of day distinct.
prana = 6 * 60 * 60
assert F(prana, seconds) == F(1, 60)
assert F(360, 30) == 12
assert F(M, 4320000) == 1
assert F(M, 600) == 7200
# Angular and distance consequences of proposed extra periods only.
# C/D = P/(KM) requires extending the same yojana speed to the new motion.
out = []
for m in [27, 53, 54, 55, 108]:
    P = m * M
    q = F(K, m)
    fraction = F(m, K)
    c = fraction * D
    dt = F(P, seconds)
    angle = F(27 * 360, m)
    assert c / P == sun and c * q == D and angle == F(27 * M, dt * 3600)
    out.append([m, P, dt, angle, F(seconds, m * 60), q, fraction, c])
save(
    'hypotheses.csv',
    [
        'Assumed period in mahayugas',
        'Solar years',
        'Years per arcsecond',
        'Unwrapped degrees in 27 mahayugas',
        'Arcminutes per mahayuga',
        'Turns per kalpa',
        'Conditional fraction of akasakaksa',
        'Conditional circumference in text yojanas',
    ],
    out,
)
assert out[2][1:] == [233280000, 180, 180, 400, F(500, 27), F(27, 500), 1010452366656000]
assert all(F(D, r[3]) != F(500, 27) for r in rows)
print(
    'Calibration input: Moon. Derived entries matching the text:',
    sum(r[-1] == 'agrees' for r in rows),
    'of',
    len(rows) - 1,
)
print('Independent rule for stellar circumference:', stellar, 'yojanas')
print('54-mahayuga assumption:', out[2])
