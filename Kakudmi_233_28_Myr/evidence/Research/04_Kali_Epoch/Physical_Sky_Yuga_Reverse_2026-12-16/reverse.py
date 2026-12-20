"""Compare three clocks from the same modern reference.

Fieldbook chapters 07, 09, 15  |  Physical_Sky_Yuga_Reverse_2026-12-16

Read input.json. Integrate the rotation curve to the assumed arc, enumerate
wrapped classical phase events and sample physical longitudes separately. The
files conditional_crossings.json and results.json keep those questions distinct.
Importing this module executes calculations and writes outputs.

Study packages: numpy scipy skyfield skyfield-data rebound pyswisseph
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 reverse.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Reverse from present. No historical calendar origin. Outputs use Julian years unless marked.
"""

from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
import json, numpy as np, itertools
import physical as ph

here = Path(__file__).resolve().parent
inp = json.loads((here / 'input.json').read_text())
jd = inp['jdtt']
Y = 365.25
ss = 1577917828 / 4320000
K = 977.7922216807891
r0 = 8.2759
delta = inp['assumed_arcsec']
arc = 648000 / np.pi
vc = PchipInterpolator(*np.array(inp['rotation_curve']).T[:2], extrapolate=False)


def integrate(mu=6.391, length=300):
    """Return dense interpolation of the backward planar trajectory in Myr for the
    assumed current rate."""
    L = r0 * r0 * mu * 1000 / arc

    def step(t, y):
        """Return derivatives in state-vector order. The angular component follows the
        tangential speed divided by radius."""
        r, v, theta = y
        return v, L * L / r**3 - (vc(r) / K) ** 2 / r, L / r**2

    sol = solve_ivp(
        step,
        [0, length],
        [r0, 11.1 / K, 0],
        method='DOP853',
        dense_output=True,
        max_step=0.5,
        rtol=1.0e-12,
        atol=1.0e-13,
    )
    assert sol.success
    return sol.sol


def years(angle, sol, hi=300):
    """Invert the integrated azimuth at a requested angle in arcseconds. Return elapsed
    Julian years."""
    return 1e6 * brentq(lambda t: sol(t)[2] - angle / arc, 0, hi, xtol=1.0e-15)


orbit = integrate()
t = years(delta, orbit)
limits = sorted(years(delta, integrate(mu, 0.01), 0.01) for mu in (6.386, 6.396))
angles = inp['phase_as']
assert len(angles) == 216 and angles[111] == 186 * 3600
labels = list(inp['targets'])
catalog = []
for ix, a in enumerate(angles):
    # Choose the backward modular difference from the trial phase. Extra whole revolutions
    # require a separate assumption.
    angle = (angles[111] + delta - a) % 1296000
    age = years(angle, orbit)
    assert abs(orbit(age / 1e6)[2] * arc - angle) < 1.0e-7
    catalog.append(
        dict(
            sector=ix // 4 + 1,
            yuga=labels[ix % 4],
            map_angle_deg=a / 3600,
            back_arcsec=angle,
            conditional_years=age,
        )
    )
(here / 'conditional_crossings.json').write_text(json.dumps(catalog, indent=2))


def wrap(v):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (v + 180) % 360 - 180


def deg(z):
    """Pair the argument names with the numeric values so the output preserves the input
    convention."""
    return {n: float(p) for n, p in zip(names, z)}


def spans(z):
    """Compute circular covering widths in degrees across each row of the candidate
    matrix."""
    s = np.sort(z % 360, axis=1)
    return 360 - np.maximum(np.max(np.diff(s, axis=1), axis=1), s[:, 0] - s[:, -1] + 360)


def closest(a, w, lo, hi):
    # Phase order is fixed between pairwise coincidences. On each interval every circular
    # gap is affine. The largest is convex and is maximized at one of the endpoints.
    """Minimize the target-corrected arc over linear phase crossings and both interval
    boundaries."""
    best = (1e3, 0)
    count = 0

    def test(d):
        """Score candidate elapsed days in a batch, retaining the smallest width and its
        location."""
        nonlocal best, count
        count += len(d)
        z = spans(a - w * d[:, None])
        k = z.argmin()
        best = min(best, (float(z[k]), float(d[k])))

    test(np.array([lo, hi]))
    # Only pair equalities can change the order on the circle. Include both ends of the
    # finite search as well.
    for i, j in itertools.combinations(range(len(a)), 2):
        b = a[i] - a[j]
        q = w[i] - w[j]
        if q == 0:
            continue
        start, stop = sorted([(q * lo - b) / 360, (q * hi - b) / 360])
        d = (b + 360 * np.arange(np.ceil(start), np.floor(stop) + 1)) / q
        if len(d):
            test(d)
    width, d = best
    return dict(
        days=d,
        years=d / Y,
        arc_deg=width,
        pair_events_and_endpoints=count,
        target_corrected_deg=deg((a - w * d) % 360),
    )


m = inp['mean']
names = ph.names + ['Moon_apse', 'Rahu']
u = np.array([m[n]['mean_deg'] for n in names])
w = np.array([360 * m[n]['rev'] / m[n]['interval_days'] for n in names])
tests = {}
for label, template in inp['targets'].items():
    a = u - np.array([template[n] for n in names])
    tests[label] = {str(size): closest(a[:size], w[:size], 0, 6000 * Y) for size in [7, 9]}
    if label == 'Kali':
        for size in [7, 9]:
            tests[label][str(size)]['best_within_rate_range'] = closest(
                a[:size], w[:size], limits[0] * Y, limits[1] * Y
            )


def at(d):
    """Evaluate the mean model, two definitions of year and the model Galactic sweep at
    one lookback in days."""
    phases = {
        n: (b['mean_deg'] - 360 * d * b['rev'] / b['interval_days']) % 360
        for n, b in m.items()
    }
    corrected = {n: (phases[n] - inp['targets']['Kali'][n]) % 360 for n in names}
    return dict(
        days=d,
        years=d / Y,
        SS_years=d / ss,
        galactic_arcsec=orbit(d / Y / 1.0e6)[2] * arc,
        classical_from_today_deg=phases,
        seven_span_deg=ph.spread([phases[n] for n in names[:7]]),
        nine_corrected_span_deg=ph.spread(corrected.values()),
    )


def physical(d):
    """Evaluate the separate physical ephemeris for the selected elapsed day count."""
    sky = ph.read(jd - d)
    return dict(days=d, years=d / Y, longitude_deg=sky, arc_deg=ph.spread(sky.values()))


p = physical(0)
p['difference_vs_JPL_arcsec'] = {
    n: 3600 * wrap(v - inp['de421'][n]) for n, v in p['longitude_deg'].items()
}
assert max(map(abs, p['difference_vs_JPL_arcsec'].values())) < 1.0
left, right = np.array(limits) * Y
ds = np.linspace(left, right, int(np.ceil((right - left) * 4)) + 1)
z = np.array([ph.width(jd - d) for d in ds])
best = min((z[0], ds[0]), (z[-1], ds[-1]))
for i in np.where((z[1:-1] <= z[2:]) & (z[1:-1] <= z[:-2]))[0] + 1:
    r = minimize_scalar(
        lambda x: ph.width(jd - ds[i] - x), bounds=(-0.25, 0.25), method='bounded'
    )
    best = min(best, (r.fun, ds[i] + r.x))
out = dict(
    utc=inp['current_utc'],
    anchor_arcsec=delta,
    mu_mas_per_yr=6.391,
    constant_rate_years=delta / 0.006391,
    galactic_years=t,
    mu_only_limits=limits,
    conditional=at(t * Y),
    original_uniform=at(180 * delta * ss),
    physical_current=p,
    physical_at_nominal=physical(t * Y),
    physical_best_sampled_in_rate_range=physical(best[1]),
    blind_classical_tests=tests,
)
(here / 'results.json').write_text(json.dumps(out, indent=2))
for q in [
    t,
    limits,
    p,
    out['physical_at_nominal'],
    out['physical_best_sampled_in_rate_range'],
    catalog[108:112],
]:
    print(q)
for q in ['conditional', 'original_uniform']:
    print(q, {k: v for k, v in out[q].items() if not isinstance(v, dict)})
for n, vals in tests.items():
    for k, v in vals.items():
        print(
            n,
            k,
            v['years'],
            v['arc_deg'],
            v.get('best_within_rate_range', {}).get('arc_deg'),
        )
