"""Verify candidate-year day numbers independently.

Fieldbook chapters 07, 08  |  Kali_Comparison_2230_and_5828_BCE

Use integer calendar arithmetic and rational rates to check the selected results.
The Julian year begins at midnight while Julian day numbers turn over at noon. Do
not drop the half-day offset or insert a civil year zero.

Study packages: numpy skyfield
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Independent whole-number Julian calendar and rational-arithmetic cross-check."""

import json
from fractions import Fraction as F
from pathlib import Path

p = Path(__file__).parent
a = json.loads((p / 'inputs.json').read_text())
results = json.loads((p / 'results.json').read_text())
T = F(24613905, 10) + F(69184, 86400000)


# January 1, Julian calendar, expressed as a midnight Julian date.
# Keep the midnight offset until both calendar bounds have been formed. Rounding
# individual dates can move a boundary event.
def jan1(y):
    """Compute the Julian calendar year boundary from an astronomical year number, where
    0 denotes 1 BCE."""
    return 365 * (y + 4799) + (y + 4799) // 4 + (153 * 10 + 2) // 5 + 1 - 32083 - F(1, 2)


u = list(map(lambda x: F(str(x)), a['phases'].values()))
for name, j in results.items():
    m = a['models'][name.split('_')[0]]
    r = [F(360 * i, m['days']) for i in m['rev']]
    targets = [F(d) + F(b, 60) + F(c, 3600) for d, b, c in m['table']]
    if name.endswith('westward'):
        targets[-1] = 360 - targets[-1]
    for yr in [2230, 5828]:
        row = j['Julian'][str(yr)]
        a0 = T - jan1(2 - yr)
        a1 = T - jan1(1 - yr)
        cycle = F(360) / (r[1] - r[0])
        d = (u[1] - u[0]) / (r[1] - r[0])
        d += ((a0 - d) // cycle + 1) * cycle
        cand = []
        while d <= a1:
            err = [
                abs((x - u[0] - d * (v - r[0]) - h + 180) % 360 - 180)
                for x, v, h in zip(u, r, targets)
            ]
            assert err[1] == 0
            cand.append((d, err))
            d += cycle
        assert len(cand) == row['count']
        for n in [7, 10]:
            arc, t = min((max(e[:n]), d) for d, e in cand)
            best = row['strict_' + str(n)]
            assert abs(float(arc) - best['max_' + str(n)]) < 1.0e-6
            assert abs(float(t) - best['days_back']) < 1.0e-7
            assert 0 <= float(t - a0) <= float(a1 - a0)
            print(name, yr, n, len(cand), round(float(arc), 6), 'verified')
