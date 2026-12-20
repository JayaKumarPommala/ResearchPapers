"""Cross-check ephemeris values through direct kernel segments.

Fieldbook chapters 03, 11  |  Classical_Modern_Motions_2026-12-16

Use jplephem to read DE421 independently of Skyfield’s high-level calls. Combine
segment displacements before changing the frame. The kernel is shared, so
agreement tests the implementation rather than the physical ephemeris.

Study packages: numpy pyerfa skyfield skyfield-data jplephem
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Check DE421 results by reconstructing Earth and planet vectors from raw segments."""

from jplephem.spk import SPK
from pathlib import Path
from importlib.resources import files
from math import sin, cos, radians, degrees, atan2, hypot
import json, hashlib
import erfa

root = Path(__file__).resolve().parent
d = json.loads((root / 'results.json').read_text())
p = Path(str(files('skyfield_data'))) / 'data' / 'de421.bsp'
assert d['sha256'] == hashlib.sha256(p.read_bytes()).hexdigest()
k = SPK.open(str(p))
eps = radians(84381.448 / 3600)
jd = d['tt']
tdb = jd + erfa.dtdb(jd, 0.0, 0.0, 0.0, 0.0, 0.0) / 86400


# An SPK segment gives the target relative to its centre. Chain segments in the correct
# direction before subtracting the observer.
def seg(i, j):
    """Evaluate a DE421 segment from centre i to target j, preserving the sign of the
    displacement."""
    return k[i, j].compute(tdb)


E = seg(0, 3) + seg(3, 399)
mx = 0
for a in d['sky']:
    assert abs(a['displacement_error'] - (a['error_deg'] - a['start_error'])) < 1e-6
    assert abs(a['displacement_error'] - (a['SS_net'] - a['modern_net'])) < 1e-6
    p = a['body']
    if p in ('Ketu', 'Rahu'):
        continue
    j = dict(Sun=10, Moon=301, Mars=4, Jupiter=5, Saturn=6, Venus=2, Mercury=1)[p]
    v = seg(3, 301) - seg(3, 399) if p == 'Moon' else seg(0, j) - E
    if j in [1, 2, 4]:
        v += seg(j, 100 * j + 99)
    x, y, z = v
    y, z = cos(eps) * y + sin(eps) * z, -sin(eps) * y + cos(eps) * z
    lon = degrees(atan2(y, x)) % 360
    lat = degrees(atan2(z, hypot(x, y)))
    mx = max(mx, abs(a['modern_deg'] - lon) * 3600, abs(a['modern_lat'] - lat) * 3600)
k.close()
print('Max angular coordinate difference from direct raw-segment calculation (arcsec):', mx)
assert mx < 0.1
for a in d['mean']:
    assert abs(a['SS_advance'] - a['rev'] * 360 * d['elapsed'] / a['interval_days']) < 1e-8
assert len(d['sky']) == 9 and len(d['mean']) == 21
print('All checks passed.')
