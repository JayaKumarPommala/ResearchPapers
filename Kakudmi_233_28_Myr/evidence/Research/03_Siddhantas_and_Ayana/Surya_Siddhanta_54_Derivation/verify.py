"""Construct the 54-direction grid and check phase closure.

Fieldbook chapters 05, 13  |  Surya_Siddhanta_54_Derivation

Merge 27 boundaries with their antipodes. The greatest common divisor determines
the spacing. Compare this angular construction with signed slow-phase returns in
recurrence.csv. Only the final block assigns one mahāyuga to each interval.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Exact checks, Python 3.8+. Run in a writable directory. No external inputs."""

from fractions import Fraction as F
from math import gcd
import csv
from pathlib import Path


def save(name, header, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(name).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


M = 12_000 * (6 * 60)  # solar years, I.13-16
signs = 12
circle = signs * 30 * 60  # arcminutes, I.28
half = circle // 2
nak = 800  # arcminutes, II.64
assert circle % nak == 0
# Construction: require each boundary and its opposite on the same grid.
bounds = set(range(0, circle, nak))
opposites = {(a + half) % circle for a in bounds}
# A half-turn advances 13 whole stations and one half station. The common grid must
# therefore accommodate the midpoint as well.
step = gcd(nak, half)
grid = sorted(bounds | opposites)
assert grid == list(range(0, circle, step))
assert half % nak == nak // 2 and not bounds & opposites
N = len(grid)
with_signs = circle // gcd(step, circle // signs)
save(
    'grid.csv',
    [
        'index',
        'arcminutes',
        'degrees',
        'minutes_remainder',
        'point_type',
        'opposite_index',
        'hypothetical_years',
    ],
    [
        (
            i,
            a,
            a // 60,
            a % 60,
            'boundary' if a in bounds else 'opposite of boundary',
            ((a + half) % circle) // step,
            i * M,
        )
        for i, a in enumerate(grid)
    ],
)

# III.9-10. A signed folded quadrant has vertices at four quarter-turns.
quarter_deg = F(circle, 60 * 4)
factor = F(3, 10)
vertices = [i * quarter_deg * factor for i in (0, 1, 0, -1, 0)]
span = max(vertices) - min(vertices)
path = sum(abs(b - a) for a, b in zip(vertices, vertices[1:]))
assert vertices[-1] - vertices[0] == 0


def ayana(cycles):
    """Derive period, displacement range, total path and mean absolute rate from the
    chosen cycle count."""
    duration = F(M, cycles)
    travel = path * 3600 * cycles
    return [
        cycles,
        duration,
        span,
        path,
        travel / M,
        travel / 2,
        travel,
        travel / (circle * 60),
    ]


main = ayana(30 * 20)
variant = ayana(30)
save(
    'ayana.csv',
    [
        'cycles_per_M',
        'years_per_cycle',
        'span_deg',
        'path_deg_per_cycle',
        'abs_arcsec_per_year',
        'distance_arcsec_half_M',
        'distance_arcsec_M',
        'circle_equivalents_M',
    ],
    [main, variant],
)

# I.40-44. Signed turns per kalpa. Minimum integer M for phase return.
slow = [
    ('Sun apse', 387),
    ('Mars apse', 204),
    ('Mercury apse', 368),
    ('Jupiter apse', 900),
    ('Venus apse', 535),
    ('Saturn apse', 39),
    ('Mars node', -214),
    ('Mercury node', -488),
    ('Jupiter node', -174),
    ('Venus node', -903),
    ('Saturn node', -662),
]
K = 1000
rows = []
for label, k in slow:
    t = F(N * k, K)
    period = K // gcd(abs(k), K)
    assert period == next(i for i in range(1, K + 1) if (k * i) % K == 0)
    rows.append([label, k, t, (t % 1) * 360, period, t.denominator == 1])
save(
    'recurrence.csv',
    [
        'phase',
        'signed_turns_per_kalpa',
        'turns_at_grid_count_M',
        'residual_deg_mod_360',
        'least_positive_integer_M_for_return',
        'returns_at_grid_count_M',
    ],
    rows,
)

# Separate added assumption: one mahayuga per grid step.
T = M * N
per_arcsec = F(T, circle * 60)
assert (N, step, with_signs) == (54, 400, 108)
assert main == [600, 7200, 54, 108, 54, 116640000, 233280000, 180]
assert variant[4] == F(27, 10)
assert rows[0][2] == F(20898, 1000) and rows[0][4] == K
assert (T, T // 2, per_arcsec) == (233280000, 116640000, 180)
print('All checks passed. M =', M, 'solar years.')
print(
    'Grid directions:',
    N,
    '  Step (arcminutes):',
    step,
    '  Including sign boundaries:',
    with_signs,
)
print('Computed ayana distance (arcseconds) over one M:', main[6])
print(
    'Assuming one M per direction step, years per turn:',
    T,
    '  Years per arcsecond:',
    per_arcsec,
)
print(
    'Solar apse turns at',
    N,
    'M:',
    rows[0][2],
    '  Minimum integer M for return:',
    rows[0][4],
)
