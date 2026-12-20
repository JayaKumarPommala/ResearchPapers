"""Find the narrowest seven-argument arc and compare stellar origins.

Fieldbook chapters 09, 10  |  Ayana_Ayanamsa_Mesadi_Independent_Test

Read planetary_inputs.json and origins.json. Within a fixed cyclic ordering each
gap varies linearly. Test pair crossings and endpoints, remove the largest gap and
compare the remaining arc with each stellar zero. The width must stay unchanged
under a common rotation.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 compare.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Recompute the group without a zero constraint, then compare with origins.json."""

from pathlib import Path
import itertools, json, csv, numpy as np

root = Path(__file__).resolve().parent
j = json.loads((root / 'planetary_inputs.json').read_text())
names = list(j['phases'])
u = np.array(list(j['phases'].values()))
w = 360 * np.array(j['rev']) / j['days']


def wrap(v):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (v + 180) % 360 - 180


def measure(t):
    """Compute the minimum covering arc, circular mean and midpoint for one lookback in
    days."""
    z = (u - w * t) % 360
    v = np.sort(z)
    gaps = np.diff(np.r_[v, v[0] + 360])
    k = gaps.argmax()
    lo = v[(k + 1) % len(v)]
    width = 360 - gaps[k]
    mid = (lo + width / 2) % 360
    return dict(
        days_ago=float(t),
        width_deg=float(width),
        midpoint_deg=float(mid),
        circular_mean_deg=float(np.angle(np.exp(1j * np.radians(z)).sum(), deg=True) % 360),
        median_on_arc_deg=float((mid + np.median(wrap(z - mid))) % 360),
        positions_deg=dict(zip(names, z)),
    )


def find():
    # Between pair coincidences the cyclic order is fixed. Each gap is affine.
    # A maximum gap occurs at a boundary, giving the minimum width over the whole window.
    """Enumerate all phase-order changes in the search window. Return the minimum-width
    candidate and event count."""
    hi = 8000 * 365.25
    best = (361, 0)
    n = 0

    def test(t):
        """Score candidate elapsed days in a batch, retaining the smallest width and its
        location."""
        nonlocal best, n
        if not len(t):
            return
        v = np.sort((u - w * t[:, None]) % 360, axis=1)
        widths = 360 - np.maximum(np.diff(v, axis=1).max(axis=1), 360 + v[:, 0] - v[:, -1])
        k = widths.argmin()
        n += len(t)
        best = min(best, (float(widths[k]), float(t[k])))

    test(np.array([0.0, hi]))
    # Only pair equalities can change the order on the circle. Include both ends of the
    # finite search as well.
    for i, k in itertools.combinations(range(7), 2):
        a = u[i] - u[k]
        b = w[i] - w[k]
        start, stop = sorted([-a / 360, (hi * b - a) / 360])
        test((a + 360 * np.arange(np.ceil(start), np.floor(stop) + 1)) / b)
    z = measure(best[1])
    assert abs(best[0] - z['width_deg']) < 1e-7
    z['events_including_endpoints'] = n
    return z


group = find()
d = group['days_ago']
mid = group['midpoint_deg']
ph = np.array(list(group['positions_deg'].values()))
leave_out = {
    n: float((np.min(np.delete(ph, k)) + np.max(np.delete(ph, k))) / 2)
    for k, n in enumerate(names)
}
o = json.loads((root / 'origins.json').read_text())
origins = {
    s + '_' + k: val
    for s, rec in o['stars'].items()
    for k, val in rec['origins_deg'].items()
}
origins['SS_499_approx'] = o['time_models']['approx_deg']
origins['inertial_499'] = o['time_models']['fixed_499_equinox_modern_projection_deg']
rows = []
for method, a in origins.items():
    err = wrap(ph - a)
    z = err.max() - err.min()
    assert abs(z - group['width_deg']) < 1e-7
    rows.append(
        dict(
            method=method,
            origin_deg=a,
            midpoint_minus_origin_deg=mid - a,
            arcmin=(mid - a) * 60,
            worst_error_deg=max(abs(err)),
            width_deg=z,
            **dict(zip(names, err))
        )
    )
with (root / 'offsets.csv').open('w', newline='') as h:
    writer = csv.DictWriter(h, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
# Only a diagnostic of sensitivity at nearby times, never part of the search.
result = dict(
    best=group,
    leave_one_out_midpoint_same_time=leave_out,
    six_hours_earlier=measure(d + 0.25),
    six_hours_later=measure(d - 0.25),
)
(root / 'comparison.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
