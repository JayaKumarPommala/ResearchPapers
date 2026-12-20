"""Measure exact recurrence periods and test the 32,400-cycle proposal.

Fieldbook chapters 05, 13  |  Ayana_32400_Independent_Test

Reduce each signed count against the complete cycle denominator. A simultaneous
return uses the least common multiple of individual periods. Compare groups.csv
with phase_tests.csv. The rate sweep changes a separate assumption, so a fitted
result is conditional.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 test_cycles.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Check whether a proposed count is a fundamental period, Python 3.9+.

Run python3 test_cycles.py to regenerate the outputs. All calculations are
rational, using mean rates and sampling every whole auxiliary Ayana turn.
This test does not assume that the stellar sphere physically makes those turns.

Textual inputs
I.13-17, I.20, I.28-33 and I.40-44
https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१
II.64
https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_२
III.9-10 with 600 phases per Mahayuga
https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_३
https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p85.html
XIV.9, XIV.20 for the distinction between the solar half-year and the divine day
https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१४
Kakudmi's 27 elapsed caturyugas, without assigning an angle
https://vedabase.io/en/library/sb/9/3/32/
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import csv


def save(filename, head, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(filename).open('w', encoding='utf-8', newline='') as out:
        table = csv.writer(out)
        table.writerow(head)
        table.writerows(rows)


divine = 6 * 60
M = 12000 * divine
K = 1000
C = 30 * 20
A = F(M, C)
S = 12 * 30 * 60 * 60
# Each kalpa contains K mahāyugas with C auxiliary cycles apiece. The product supplies the
# modular denominator.
L = K * C
assert A == 7200 and A / divine == 20
# In units of turns per kalpa. Identical rates appear only once.
mean = {
    'Sun group': 4320000,
    'Moon': 57753336,
    'Mars': 2296832,
    'Mercury sighra': 17937060,
    'Jupiter': 364220,
    'Venus sighra': 7022376,
    'Saturn': 146568,
}
lunar = {'Moon apogee': 488203, 'Moon ascending node': -232238}
slow = {
    'Sun apse': 387,
    'Mars apse': 204,
    'Mercury apse': 368,
    'Jupiter apse': 900,
    'Venus apse': 535,
    'Saturn apse': 39,
    'Mars node': -214,
    'Mercury node': -488,
    'Jupiter node': -174,
    'Venus node': -903,
    'Saturn node': -662,
}
rates = {k: v * K for k, v in {**mean, **lunar}.items()}
rates['Ayana phase'] = L
rates.update(slow)
assert len(set(rates.values())) == len(rates) == 21


def period(k):
    """Reduce the integer rate against the full cycle count. The denominator is the least
    exact sampling interval."""
    p = L // gcd(L, abs(k))
    assert F(k, L).denominator == p and (k * p) % L == 0
    return p


def group(selected):
    """Find the first interval at which all selected rates return to their original
    phases."""
    p = lcm(*(period(rates[k]) for k in selected))
    assert p == L // gcd(L, *(rates[k] for k in selected))
    return p


sets = [
    ('Mean planetary groups', list(mean)),
    ('Add lunar node', list(mean) + ['Moon ascending node']),
    ('Add lunar node and apogee', list(mean) + list(lunar)),
    ('All rates including slow motions', list(rates)),
]
periods = [group(g) for name, g in sets]
assert periods == [150, 300, 600, 600000]
save(
    'groups.csv',
    ['Cumulative selection', 'First return in Ayana periods', 'Solar years', 'Mahayugas'],
    [[name, t, t * A, F(t, C)] for (name, _), t in zip(sets, periods)],
)

# Introduce the user's hypothesis only after computing the intrinsic periods.
H = 54
target = H * C
test = [('single', k, v) for k, v in rates.items()]
test += [
    ('difference', a + ' minus ' + b, rates[a] - rates[b])
    for a, b in combinations(rates, 2)
]
rows = []
for kind, name, k in test:
    p = period(k)
    rows.append([kind, name, k, p, F(k * target, L) % 1, target % p == 0, p == target])
assert len(rows) == 231
assert not any(row[-1] for row in rows)
assert all(L % row[3] == 0 for row in rows)
save(
    'phase_tests.csv',
    [
        'Type',
        'Phase or difference',
        'Signed turns per kalpa',
        'Least whole Ayana periods for return',
        'Residual turns after proposed interval (mod 1)',
        'Returns at proposed interval',
        'First returns at proposed interval',
    ],
    rows,
)
# Compare with the full set of possible integer multiples of one mahayuga.
save(
    'multiples.csv',
    [
        'Mahayugas',
        'Ayana periods',
        'Solar years',
        'Returns among 11 slow phases',
        'Returns among 210 pair differences',
    ],
    [
        [
            j,
            j * C,
            j * M,
            sum(j * C % period(k) == 0 for k in slow.values()),
            sum(j * C % r[3] == 0 for r in rows if r[0] == 'difference'),
        ]
        for j in range(1, K + 1)
    ],
)


# A separate proposed uniform motion at b arcseconds per divine year.
# Changing b does not change any textual input or the 231 preceding tests.
def assumed(b):
    """Evaluate the proposed conversion factor b and the resulting half-turn angle. Treat
    b as an input."""
    years = F(S * divine, b)
    return [
        b,
        F(b * A, divine),
        F(12000 * b, 60),
        years / A,
        years / M,
        years,
        F(27 * M * 360, years),
    ]


sweep = [assumed(b) for b in [1, 2, 4]]
save(
    'rate_assumptions.csv',
    [
        'Assumed arcseconds per divine year',
        'Arcseconds per Ayana period',
        'Arcminutes per Mahayuga',
        'Ayana periods per turn',
        'Mahayugas per turn',
        'Solar years per turn',
        'Unwrapped degrees in 27 Mahayugas',
    ],
    sweep,
)
assert sweep[1] == [2, 40, 400, 32400, 54, 233280000, 180]
assert F(S, 12000 * H) == 2 and F(L, target) == F(500, 27)
assert gcd(800, S // 120) == 400
assert F(M, 2) / A == 300
# Calibrate b from the 400 arcminute step only under a timing assumption.
step = gcd(800, S // 120)
assert F(step * 60, 12000) == 2
assert F(S // 60, step) == H
print('Minimum group returns:', periods)
print(
    'Returns at proposed interval:',
    sum(r[-2] for r in rows[:21]),
    'of 21 rates and',
    sum(r[-2] for r in rows[21:]),
    'of 210 differences.',
)
print('First returns there:', sum(r[-1] for r in rows))
print('Counts for assumed 1, 2, 4 arcseconds per divine year:', [int(z[3]) for z in sweep])
# Second check by enumerating all divisors and an independent scan at 1 M intervals.
divisors = [j for j in range(1, L + 1) if L % j == 0]
for entry in rows:
    k = entry[2]
    assert next(j for j in divisors if j * k % L == 0) == entry[3]
    assert (k * H % K == 0) == entry[-2]
    assert entry[3] != 27 * C
    assert (k * H % K == 0) == (k * 27 % K == 0)
assert sum(all(k * j % K == 0 for k in rates.values()) for j in range(1, K + 1)) == 1
print('All divisor, 27 vs 54 and kalpa boundary checks passed.')
