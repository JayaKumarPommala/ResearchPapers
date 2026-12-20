"""Check the reconstruction against independent identities.

Fieldbook chapters 07  |  Kali_Jya

Use the stored Horizons replies, ranked minima and position tables. Residuals must
be evaluated modulo one revolution. The checks validate the numerical
reconstruction with those inputs, without establishing an ancient observation.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

from jya import *
from alternatives import alt
import zipfile

with open(P / 'ranks.csv') as f:
    runs = list(csv.DictReader(f))
assert len(runs) == 70
for r in runs:
    model = r['model']
    w = alt if model.startswith('Mean') else obs
    t = float(r['lookback_days'])
    h = float(r['zero_deg'])
    assert 0 < t < 432000 * year
    use = np.arange(7 if model.endswith('7') else 9)
    if model.startswith('omit_'):
        use = np.delete(use, names.index(model[5:]))
    # Recompute using exact integer reduction of the binary elapsed time,
    # then recover the angle by a Jyā and Koṭijyā rotation.
    num, den = t.as_integer_ratio()
    da = np.array([360 * ((int(n) * num) % (days * den)) / (days * den) for n in revs])
    theta = np.radians(w - h - target)
    delta = np.radians(da)
    a = np.sin(theta) * np.cos(delta) - np.cos(theta) * np.sin(delta)
    b = np.cos(theta) * np.cos(delta) + np.sin(theta) * np.sin(delta)
    # atan2 of sine and cosine returns the short signed difference even when the two
    # inputs straddle zero.
    residual = np.degrees(np.arctan2(a, b))
    for i in range(9):
        assert abs(residual[i] - float(r['resid_' + names[i]])) < 1.0e-6
    assert abs(np.sqrt(np.mean(residual[use] ** 2)) - float(r['rms_deg'])) < 1.0e-6
    if model == 'Horizons9' and r['rank'] == '1':
        print('Mean origin, recovered days, RMS', h, t, r['rms_deg'])
        print(
            'Normalized chord RMS expressed in degrees',
            np.sqrt(np.mean(a * a + (1 - b) ** 2)) * 180 / math.pi,
        )
        print('Solar apogee in SS', 387 * 360 * 1955880000 / 4320000000 % 360)
        print('Earth J2000 model', (calc(target + residual, True)[-1] + h) % 360)
assert len(list((P / 'NASA').glob('*.txt'))) == 9
assert all(
    '2026-Dec-15 12:00:00.0000' in p.read_text()
    for p in (P / 'NASA').glob('*.txt')
    if p.name != 'requests.txt'
)
print('All', len(runs), 'rows verified')
