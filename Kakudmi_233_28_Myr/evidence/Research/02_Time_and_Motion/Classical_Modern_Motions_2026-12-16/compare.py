"""Reconstruct classical and modern daily motions in a common reference frame.

Fieldbook chapters 03, 11  |  Classical_Modern_Motions_2026-12-16

Use the bundled skyfield-data DE421 kernel for the modern path. Separate the
change since J2000 from an absolute longitude offset. The table and smooth sine
branches isolate interpolation effects. Check directions.json and results.json for
wrapped residuals, including latitude when comparing directions on the sphere.

Study packages: numpy pyerfa skyfield skyfield-data jplephem
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 compare.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Elapsed-day comparison. Run with Python 3.12, dependencies in requirements.txt.
No historical origin, measured endpoint phase adjustment, or fitted frequencies.
"""

import hashlib, json, math
from pathlib import Path
from importlib.resources import files
import numpy as np
import erfa
from skyfield.api import load, load_file
from skyfield.framelib import ecliptic_J2000_frame

here = Path(__file__).resolve().parent
path = Path(str(files("skyfield_data"))) / "data" / "de421.bsp"
eph = load_file(str(path))
ts = load.timescale(builtin=True)
end = ts.utc(2026, 12, 16, 0)
jd0 = 2451545.0
elapsed = float((end.whole - jd0) + end.tt_fraction)
assert abs(elapsed - (9845.5 + 69.184 / 86400)) < 1e-9
# start sample plus all UTC-target-spaced dynamical days back to J2000
days = np.r_[0.0, elapsed - np.arange(int(elapsed), -1, -1, dtype=float)]
t = ts.tt_jd(jd0 + days)
D = 1577917828
S = 1582237828
Y = 4320000
# I.29-44. Each value is revolutions per D days, or per 1000 D days for long counts.
fast = dict(
    Sun=Y,
    Moon=57753336,
    Mercury=17937060,
    Venus=7022376,
    Mars=2296832,
    Jupiter=364220,
    Saturn=146568,
    Rahu=-232238,
    Ketu=-232238,
    Moon_apse=488203,
)
slow = dict(
    Sun_apse=387,
    Mercury_apse=368,
    Venus_apse=535,
    Mars_apse=204,
    Jupiter_apse=900,
    Saturn_apse=39,
    Mercury_node=-488,
    Venus_node=-903,
    Mars_node=-214,
    Jupiter_node=-174,
    Saturn_node=-662,
)
rates = {
    **{n: x * 360 / D for n, x in fast.items()},
    **{n: x * 360 / (D * 1000) for n, x in slow.items()},
}
# JPL approximate elements, Table 1. L, perihelion and ascending node. Degrees and degrees/Julian century.
jpl = {
    'Sun': (100.46457166, 35999.37244981, 102.93768193, 0.32327364, 0.0, 0.0),
    'Mercury': (
        252.25032350,
        149472.67411175,
        77.45779628,
        0.16047689,
        48.33076593,
        -0.12534081,
    ),
    'Venus': (
        181.97909950,
        58517.81538729,
        131.60246718,
        0.00268329,
        76.67984255,
        -0.27769418,
    ),
    'Mars': (
        -4.55343205,
        19140.30268499,
        -23.94362959,
        0.44441088,
        49.55953891,
        -0.29257343,
    ),
    'Jupiter': (
        34.39644051,
        3034.74612775,
        14.72847983,
        0.21252668,
        100.47390909,
        0.20469106,
    ),
    'Saturn': (
        49.95424423,
        1222.49362201,
        92.59887831,
        -0.41897216,
        113.66242448,
        -0.28867794,
    ),
}


def wrap(a):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (a + 180) % 360 - 180


def modern_mean(d):
    """Build mean ecliptic arguments for elapsed days d. Remove frame motion before
    comparing accumulated advances."""
    c = d / 36525.0
    ang = {}
    for p, (l, r, v, q, n, w) in jpl.items():
        ang[p] = l + r * c + (180 if p == 'Sun' else 0)
        # For Sun the geocentric apogee direction is the Earth's perihelion direction.
        ang[p + '_apse'] = v + q * c + (0 if p == 'Sun' else 180)
        if p != 'Sun':
            ang[p + '_node'] = n + w * c
    # IERS arguments modulo 360. Remove general precession in longitude.
    # Branch recovery uses only broad modern lunar speeds, never SS.
    P = np.degrees(erfa.p06e(jd0, d)[12])
    O = np.degrees(erfa.faom03(c)) - P
    F = np.degrees(erfa.faf03(c))
    M = np.degrees(erfa.fal03(c))

    def branch(x, speed):
        """Add the nearest whole turns suggested by the expected mean rate so crossing
        zero does not produce a discontinuity."""
        return x + 360 * np.rint((x[0] % 360 + speed * d - x) / 360)

    ang['Rahu'] = branch(O, -0.053)
    ang['Ketu'] = ang['Rahu'] + 180
    ang['Moon'] = branch(O + F, 13.1764)
    ang['Moon_apse'] = branch(O + F - M + 180, 0.1114)
    return ang


new = modern_mean(days)
old = {p: new[p][0] + days * r for p, r in rates.items()}
assert set(new) == set(old)
# II.15-22, 29-45. Burgess's sine table with fractional interpolation, radius 3438.
# The first quadrant has 24 equal steps. Dividing the historical ordinates by the radius
# gives a dimensionless sine.
sines = (
    np.array(
        [
            0,
            225,
            449,
            671,
            890,
            1105,
            1315,
            1520,
            1719,
            1910,
            2093,
            2267,
            2431,
            2585,
            2728,
            2859,
            2978,
            3084,
            3177,
            3256,
            3321,
            3372,
            3409,
            3431,
            3438,
        ]
    )
    / 3438
)
grid = np.arange(25) * 3.75


def js(x):
    """Interpolate the normalized half-chord table after reducing the argument in degrees
    to a signed quadrant."""
    f = 90 - abs((x + 90) % 360 - 180)
    return np.sign(f) * np.interp(abs(f), grid, sines)


def inv(x):
    """Invert the monotone first-quadrant table. Restore the sign to obtain the
    correction in degrees."""
    assert np.max(abs(x)) < 1
    return np.sign(x) * np.interp(abs(x), sines, grid)


# even endpoint, odd endpoint
ma = {
    'Sun': (14, 14 - 1 / 3),
    'Moon': (32, 32 - 1 / 3),
    'Mercury': (30, 28),
    'Venus': (12, 11),
    'Mars': (75, 72),
    'Jupiter': (33, 32),
    'Saturn': (49, 48),
}
si = {
    'Mercury': (133, 132),
    'Venus': (262, 260),
    'Mars': (235, 232),
    'Jupiter': (70, 72),
    'Saturn': (39, 40),
}
inc = {
    'Moon': 4.5,
    'Mars': 1.5,
    'Jupiter': 1.0,
    'Mercury': 2.0,
    'Venus': 2.0,
    'Saturn': 2.0,
}


def circ(tab, s):
    """Convert an interpolated epicycle circumference to a dimensionless radius fraction."""
    a, b = tab
    return (a + (b - a) * abs(s)) / 360


def ss(ang, smooth=False):
    """Return corrected positions using the table by default. The smooth branch isolates
    interpolation error."""
    sin = (lambda x: np.sin(np.radians(x))) if smooth else js
    arc = (lambda x: np.degrees(np.arcsin(x))) if smooth else inv

    def manda(x):
        """Compute the small apsidal angular correction from the signed anomaly."""
        s = sin(ang[p + '_apse'] - x)
        return arc(circ(ma[p], s) * s)

    def sighra(x):
        """Resolve the fast epicycle into orthogonal components and return its angle
        correction and normalized distance."""
        z = k - x
        s = sin(z)
        r = circ(si[p], s)
        h = np.hypot(r * s, 1 + r * sin(z + 90))
        return arc(r * s / h), h

    vals = {}
    for p in ma:
        if p in ('Sun', 'Moon'):
            lon = ang[p] + manda(ang[p])
            lat = 0 * lon if p == 'Sun' else inc[p] * sin(lon - ang['Rahu'])
        else:
            inner = p in ('Mercury', 'Venus')
            m = ang['Sun'] if inner else ang[p]
            k = ang[p] if inner else ang['Sun']
            a = m + sighra(m)[0] / 2
            b = a + manda(a) / 2
            correction = manda(b)
            c = m + correction
            last, h = sighra(c)
            lon = c + last
            node = ang[p + '_node']
            lat = inc[p] * sin((k + correction if inner else c) - node) / h
        vals[p] = lon % 360, lat
    for p in ('Rahu', 'Ketu'):
        vals[p] = ang[p] % 360, 0 * days
    return vals


forecast = ss(old)
smooth = ss(old, True)
control = ss(new)
late = ss({p: new[p][-366] + (days - days[-366]) * r for p, r in rates.items()})
modern = {}
for p, obj in dict(
    Sun=10, Moon=301, Mercury=199, Venus=299, Mars=499, Jupiter=5, Saturn=6
).items():
    v = (eph[obj] - eph[399]).at(t)
    lat, lon, _ = v.frame_latlon(ecliptic_J2000_frame)
    modern[p] = (lon.degrees, lat.degrees)
for p in ('Rahu', 'Ketu'):
    modern[p] = new[p] % 360, 0 * days


def movement(x):
    """Compute the final one-step difference in degrees on the short branch."""
    return wrap(x[-1] - x[-2])


def qstats(x):
    """Summarize a residual sample. RMS weights large discrepancies more heavily than the
    median."""
    u = abs(x[-365:])
    return dict(
        mean=float(u.mean()),
        median=float(np.median(u)),
        peak=float(u.max()),
        rms=float(np.mean(u * u) ** 0.5),
    )


rows = []
for p, (x, y) in forecast.items():
    u, v = modern[p]
    e = wrap(x - u)
    # independently anchor the classical true longitude to the modern true starting value, for displacement only.
    change_error = wrap(e - e[0])
    assert np.allclose(wrap((x - x[0]) - (u - u[0])), change_error)
    # Use half-angle differences to retain precision when the two sky directions nearly
    # coincide.
    sep = np.degrees(
        2
        * np.arcsin(
            np.sqrt(
                np.sin(np.radians(y - v) / 2) ** 2
                + np.cos(np.radians(v))
                * np.cos(np.radians(y))
                * np.sin(np.radians(e) / 2) ** 2
            )
        )
    )
    de = wrap(np.diff(x[-366:]) - np.diff(u[-366:]))
    ma_x = np.cumsum(wrap(np.diff(x)))
    ma_u = np.cumsum(wrap(np.diff(u)))
    assert max(abs(wrap(np.diff(x)))) < 20 and max(abs(wrap(np.diff(u)))) < 20
    assert abs(ma_x[-1] - ma_u[-1] - change_error[-1]) < 1e-6
    assert (
        abs(
            np.sum(wrap(np.diff(x[-366:])))
            - np.sum(wrap(np.diff(u[-366:])))
            - wrap(e[-1] - e[-366])
        )
        < 1e-7
    )
    # A separate no-fit rerun using mean phases initialized only 365 days before target.
    rows.append(
        dict(
            body=p,
            SS_net=ma_x[-1],
            modern_net=ma_u[-1],
            SS_net365=ma_x[-1] - ma_x[-366],
            modern_net365=ma_u[-1] - ma_u[-366],
            net365_error=wrap(e[-1] - e[-366]),
            mean_abs_all=np.mean(abs(e[1:])),
            new_rates_mae=qstats(wrap(control[p][0] - u))['mean'],
            late_start_error=wrap(late[p][0][-1] - u[-1]),
            SS_deg=x[-1],
            modern_deg=u[-1],
            error_deg=e[-1],
            SS_day=movement(x),
            modern_day=movement(u),
            day_error=movement(x) - movement(u),
            SS_lat=y[-1],
            modern_lat=v[-1],
            lat_error=y[-1] - v[-1],
            sep=sep[-1],
            start_SS=x[0],
            start_modern=u[0],
            start_error=e[0],
            displacement_SS=(x[-1] - x[0]) % 360,
            displacement_modern=(u[-1] - u[0]) % 360,
            displacement_error=change_error[-1],
            same_start_forecast=(x[-1] - x[0] + u[0]) % 360,
            stats_365=qstats(e),
            step_stats=qstats(de),
            new_rates_error=wrap(control[p][0][-1] - u[-1]),
            smooth_delta=wrap(smooth[p][0][-1] - x[-1]),
            same_direction_days=int(
                np.sum(np.sign(wrap(np.diff(x[-366:]))) == np.sign(wrap(np.diff(u[-366:]))))
            ),
        )
    )
assert np.allclose(wrap(forecast['Rahu'][0] - forecast['Ketu'][0] + 180), 0)
assert abs(S - D - Y) == 0
rr = []
for p, r in rates.items():
    m = new[p][-1] - new[p][0]
    dr = r * elapsed - m
    # Additional duration-only exercise. No historical date, starting position or modern back-extrapolation.
    rr.append(
        dict(
            name=p,
            SS_duration_only_deg=(r * (5127.786 * D / Y)) % 360,
            rev=(fast | slow)[p],
            interval_days=D * (1000 if p in slow else 1),
            start=new[p][0] % 360,
            SS_deg_day=r,
            modern_deg_day=m / elapsed,
            SS_advance=r * elapsed,
            modern_advance=m,
            delta_deg=dr,
            SS_period_days=360 / abs(r),
            modern_rate_equiv_days=360 / abs(m / elapsed),
        )
    )
prec = np.degrees(erfa.p06e(jd0, elapsed)[12])
assert abs(prec - 0.376) < 0.01
assert abs(new['Moon'][-1] - new['Moon'][0] - 13.176358 * elapsed) < 0.2
out = dict(
    SS_duration_only_days=5127.786 * D / Y,
    elapsed=elapsed,
    tt=float(end.tt),
    kernel=path.name,
    sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
    sky=rows,
    mean=rr,
    stellar_period_s=86400 * D / S,
    era_period_s=86400 / 1.00273781191135448,
    ss_year=D / Y,
    jpl_year=36525 * 360 / jpl['Sun'][1],
    precession_deg=prec,
    ayana_phase_deg=elapsed * 360 * 600 / D,
    ayana_travel_deg=elapsed * 360 * 600 * 0.3 / D,
)
(here / 'results.json').write_text(json.dumps(out, indent=2, allow_nan=False))
# Baseline and final 366 daily directions
sel = np.r_[0, np.arange(len(days) - 366, len(days))]
series = {
    p: dict(
        ss_lon=x[sel].tolist(),
        ss_lat=y[sel].tolist(),
        modern_lon=modern[p][0][sel].tolist(),
        modern_lat=modern[p][1][sel].tolist(),
    )
    for p, (x, y) in forecast.items()
}
(here / 'directions.json').write_text(
    json.dumps(dict(elapsed_days=days[sel].tolist(), series=series))
)
print({k: v for k, v in out.items() if k not in ('sky', 'mean')})
for r in rows:
    print(
        r['body'],
        *(
            round(r[q], 5)
            for q in [
                'SS_deg',
                'modern_deg',
                'error_deg',
                'SS_day',
                'modern_day',
                'SS_lat',
                'modern_lat',
                'displacement_error',
                'new_rates_error',
            ]
        ),
        round(r['stats_365']['mean'], 4),
        r['same_direction_days']
    )
for r in rr:
    print(r['name'], round(r['delta_deg'] * 3600, 3))
