"""Validate event counts and lunar remainders by an independent route.

Fieldbook chapters 08  |  Lunar_Month_5828_BCE_Interval_Audit

Rebuild the Julian year limits and compare the vectorized residuals with the saved
exact arithmetic. Preserve the sign when converting a small day remainder to
seconds. Agreement tests both the candidate selection and the units.

Study packages: numpy skyfield
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Independent floating-point check of annual selections and integer check of timing ranks."""

from pathlib import Path
import numpy as np
from skyfield.timelib import julian_day
import json, csv

p = Path(__file__).resolve().parent
r = json.loads((p / 'summary.json').read_text())
a = json.loads((p / 'inputs.json').read_text())
m = a['models']['Surya']
names = list(a['phases'])
u = np.array(list(a['phases'].values()))[:7]
rates = np.array(m['rev'][:7]) * 360.0 / m['days']
d = (u[1] - u[0] + np.arange(98949) * 360) / (rates[1] - rates[0])
v = u[None, :] - d[:, None] * rates
score = abs((v - v[:, 0, None] + 180) % 360 - 180).max(axis=1)
b = score.argmin()
rows = list(csv.DictReader((p / 'annual_winners.csv').open()))
diffs = []
for row in rows:
    y = 1 - int(row['year_BCE'])
    bounds = a['jdtt'] + 0.5 - np.array([julian_day(t, 1, 1, 2299161) for t in [y + 1, y]])
    lo, hi = d.searchsorted(bounds, side='right')
    i = lo + np.argmin(score[lo:hi])
    assert i == int(row['conjunction_index'])
    assert abs(score[i] - float(row['max7_deg'])) < 1e-6
    diffs.append(abs((d[i] - d[b] + 0.5) % 1 - 0.5) * 86400)
assert len(rows) == 2726 and sum(g < diffs[0] for g in diffs) == 14
assert rows[np.argmin(diffs)]['year_BCE'] == '5072'
print('Skyfield independent Julian-year check passed for all', len(rows), 'annual winners.')
for key, D, N in [
    ('Surya', 1577917828, 53433336),
    ('Bhaskara', 1577916450000, 53433300000),
]:

    # Rebuild the residuals directly from the supplied periods rather than the rounded
    # dates in the table.
    def residual(k):
        """Recompute the angular discrepancy for the selected conjunction indices for
        comparison with the audit."""
        x = D * k % N
        return x if 2 * x < N else x - N

    gap = residual(33706)
    assert abs(gap * 86400 / N - r[key]['earlier']['offset_s']) < 1e-8
    if key == 'Surya':
        assert sum(abs(residual(j)) < abs(gap) for j in range(1, 33706)) == 183
        assert min(range(1, 33707), key=lambda j: abs(residual(j))) == 24356
    print(
        key, 'integer arithmetic verified, seconds from whole-day interval', gap * 86400 / N
    )
