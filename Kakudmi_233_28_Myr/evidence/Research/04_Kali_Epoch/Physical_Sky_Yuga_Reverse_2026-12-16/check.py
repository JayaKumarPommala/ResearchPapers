"""Compare chord distance with the shortest containing arc.

Fieldbook chapters 07, 09  |  Physical_Sky_Yuga_Reverse_2026-12-16

Import reverse.py, which also rebuilds its baseline outputs. Unit phasors turn
circular scatter into a scalar objective. Search and refine promising local
minima. Compare the resulting RMS with the baseline span only after identifying
the objective and selected columns.

Study packages: numpy scipy skyfield skyfield-data rebound pyswisseph
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 check.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

import json, numpy as np
from pathlib import Path
from scipy.optimize import minimize_scalar
from reverse import *


# Alternative score, equal weights using squared chords to best common direction.
# Every per-body cosine is differentiated analytically in principle, here all local
# grid minima are refined after a two-day scan.
def score(d, a, w):
    """Return the minimum mean squared chord length after fitting one rotation to the
    phase set."""
    p = np.deg2rad(a - np.asarray(d)[..., None] * w)
    # For unit vectors the squared chord is 2 − 2 cos(error). Optimizing the origin
    # replaces the average cosine with the mean vector length.
    return 2 - 2 * np.hypot(np.mean(np.cos(p), axis=-1), np.mean(np.sin(p), axis=-1))


def trial(size):
    """Refine candidate elapsed times for the specified phase count and report signed
    angular offsets."""
    a = (u - np.array([inp['targets']['Kali'][n] for n in names]))[:size]
    vel = w[:size]
    ds = np.arange(0, 6000 * Y + 1, 2)
    vals = np.concatenate([score(part, a, vel) for part in np.array_split(ds, 36)])
    idx = np.where((vals[1:-1] < vals[2:]) & (vals[1:-1] <= vals[:-2]))[0] + 1
    sols = []
    for k in idx[np.argsort(vals[idx])[:60]]:
        r = minimize_scalar(
            lambda delta: score(ds[k] + delta, a, vel), bounds=(-2.0, 2.0), method='bounded'
        )
        sols.append((r.fun, ds[k] + r.x))
    loss, d = min(sols)
    p = np.deg2rad(a - d * vel)
    center = np.rad2deg(np.angle(np.exp(1j * p).mean()))
    offsets = wrap(np.rad2deg(p) - center)
    return dict(
        lookback_days=d,
        julian_years=d / Y,
        rms_offset_deg=np.mean(offsets**2) ** 0.5,
        offsets_deg=deg(offsets),
        span_deg=np.ptp(offsets),
    )


b = tests['Kali']['9']
d = b['days']
z = dict(
    best_arc=at(d),
    alternative_chord_score={str(size): trial(size) for size in (7, 9)},
    days_minus_original_if_julian=d - 180 * delta * Y,
    days_minus_original_if_classical=d - 180 * delta * ss,
)
assert abs(z['best_arc']['nine_corrected_span_deg'] - b['arc_deg']) < 1.0e-6
assert abs(z['best_arc']['galactic_arcsec'] - delta) > 4
assert abs(z['best_arc']['years'] - t) > 600
assert len(catalog) == 216
(here / 'sensitivity.json').write_text(json.dumps(z, indent=2))
print(z['alternative_chord_score'], z['best_arc']['galactic_arcsec'])
