"""Reconcile stored numerical and classical search results.

Fieldbook chapters 07, 09  |  Physical_Sky_Yuga_Reverse_2026-12-16

Use the archived JSON snapshots, including both gravitational tolerances. Compare
angular residuals after wrapping. An assertion failure can reflect a different
solver version or input set, so inspect the quantities before changing any
threshold.

Study packages: numpy scipy skyfield skyfield-data rebound pyswisseph
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 verify.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

import json
from pathlib import Path

base = Path(__file__).resolve().parent


def load(f):
    """Read a stored JSON result relative to this script, keeping runs from different
    studies separate."""
    return json.loads((base / (f + '.json')).read_text())


def diff(a, b):
    """Return the wrapped angular difference for the two inputs, using the same reference
    direction."""
    return abs((a - b + 180) % 360 - 180)


g, h = [load('gravity_' + eps) for eps in ['1e-09', '1e-11']]
s = load('sensitivity')
z = load('results')
assert len(load('conditional_crossings')) == 216
assert (
    abs(load('conditional_crossings')[111]['conditional_years'] - z['galactic_years'])
    < 1e-6
)
assert abs(z['conditional']['galactic_arcsec'] - z['anchor_arcsec']) < 1e-9
assert abs(s['best_arc']['days'] - g['blind_mean_candidate']['days']) < 1e-6
assert abs(z['physical_at_nominal']['days'] - h['conditional']['days']) < 1e-6
assert 11 < load('physical_scan')['best_sampled_clusters'][0]['width_deg'] < 12
check = {}
# Compare the same observable at matching epochs. The tolerance comparison estimates
# numerical sensitivity, not observational error.
for k in ('now', 'conditional', 'blind_mean_candidate', 'uniform_model'):
    x, y = g[k]['lon_deg'], h[k]['lon_deg']
    check[k] = dict(
        max_change_deg=max(diff(x[i], y[i]) for i in x),
        Jupiter_Saturn_deg=diff(y['Jupiter'], y['Saturn']),
    )
    assert check[k]['max_change_deg'] < 0.05
check['nonlunar_max_error_at_overlap_deg'] = max(
    abs(q) for n, q in h['conditional']['residual_deg'].items() if n != 'Moon'
)
check['lunar_error_at_overlap_deg'] = abs(h['conditional']['residual_deg']['Moon'])
check['gap_years'] = s['best_arc']['years'] - z['galactic_years']
print(check)
(base / 'verification.json').write_text(json.dumps(check, indent=2))
