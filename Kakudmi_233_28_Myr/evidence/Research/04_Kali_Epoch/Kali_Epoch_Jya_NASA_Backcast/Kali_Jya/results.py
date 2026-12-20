"""Tabulate the free-origin fit and leave-one-out checks.

Fieldbook chapters 07  |  Kali_Jya

Run the winding search on seven or nine phases and repeat it with one observable
omitted. For each mode keep separated minima and recompute the RMS from the
retained residuals. ranks.csv contains alternatives while phases.csv describes the
primary solution.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 results.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Run from the unpacked directory. Needs numpy and pyerfa. Uses only saved modern observations.
"""

from alternatives import *
import csv


def save(name, fields, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with (P / name).open('w', newline='') as f:
        c = csv.writer(f)
        c.writerow(fields.split())
        c.writerows(rows)


sets = [
    ('Horizons9', obs, range(9), None),
    ('Mean9', alt, range(9), None),
    ('Horizons7', obs, range(7), None),
    ('Mean7', alt, range(7), None),
    ('Fixed24', obs, range(9), 24.0),
]
sets += [
    ('omit_' + n, obs, [j for j in range(9) if i != j], None) for i, n in enumerate(names)
]
rows = []
for label, o, ix, zero in sets:
    best = shortlist(search(o, ix, zero))
    for k, (e, t, h) in enumerate(best[:5]):
        error = wrap(o - rate * t - target - h)
        # Check only the columns included in this fit. Omitted arguments remain in the
        # saved row for out-of-sample inspection.
        rms = np.sqrt(np.mean(error[list(ix)] ** 2))
        assert abs(rms - e) < 1e-5
        rows.append([label, k + 1, t, t / 365.25, t / year, h, e, *error])
        if k == 0:
            print(label, t, t / 365.25, h, e, flush=True)
    if label == 'Horizons9':
        primary = best[0]
save(
    'ranks.csv',
    'model rank lookback_days Julian_years SS_years zero_deg rms_deg '
    + ' '.join(['resid_' + n for n in names]),
    rows,
)
e, t, h = primary
pos = (obs - rate * t) % 360
err = wrap(pos - h - target)
save(
    'phases.csv',
    'angle NASA_proxy_deg mean_test_deg SS_revs_per_mahayuga daily_deg target_SS_deg recovered_J2000_deg recovered_SS_deg residual_deg',
    zip(
        ['Sun_via_EMB'] + names[1:], obs, alt, revs, rate, target, pos, (pos - h) % 360, err
    ),
)
print('Earth J2000 mean proxy', (pos[0] + 180) % 360, 'free SS', wrap(pos[0] - h) + 180)
print('ideal mean Earth J2000', h + 180)
print('Galactic in degrees using NASA rounded period', 360 * (t / 365.25) / 230e6)
print('SgrA* arcsec', 6.391 * t / 365.25 / 1000)
print(
    'displacement at R=8.178 kpc (ly)',
    8178 * 3.26156 * math.radians(6.391 * t / 365.25 / 3600000),
)
