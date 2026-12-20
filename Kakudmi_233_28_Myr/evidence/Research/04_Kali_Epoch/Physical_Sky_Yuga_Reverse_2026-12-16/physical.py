"""Measure physical geocentric clustering in the J2000 ecliptic.

Fieldbook chapters 07, 09  |  Physical_Sky_Yuga_Reverse_2026-12-16

Use pyswisseph or an explicitly configured SWE_LIB. Screen dates on a coarse
outer-planet criterion, then examine daily samples and refine narrow spans.
physical_scan.json covers a limited window and the screening can miss a global
optimum.

Study packages: numpy scipy skyfield skyfield-data rebound pyswisseph
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 physical.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Geometric geocentric ecliptic J2000. Standalone Swiss Ephemeris C library or pyswisseph."""

import os, ctypes as c, json, math
from pathlib import Path
from scipy.optimize import minimize_scalar

base = Path(__file__).resolve().parent
# Combine Moshier, true geometric position, J2000 and no nutation. The ephemeris check
# below detects a backend change.
FLAGS = 4 | 16 | 32 | 64
if os.environ.get('SWE_LIB'):
    lib = c.CDLL(os.environ['SWE_LIB'])
    lib.swe_calc.argtypes = [
        c.c_double,
        c.c_int,
        c.c_int,
        c.POINTER(c.c_double),
        c.c_char_p,
    ]
    v = (c.c_double * 6)()
    e = c.create_string_buffer(256)

    def lon(t, i):
        """Return the geometric ecliptic longitude of body i at Julian date t, checking
        the requested ephemeris mode."""
        ret = lib.swe_calc(t, i, FLAGS, v, e)
        if ret < 0 or not ret & 4:
            raise ValueError(e.value)
        return v[0]

else:
    import swisseph as swe

    def lon(t, i):
        """Return the geometric ecliptic longitude of body i at Julian date t, checking
        the requested ephemeris mode."""
        pos, ret = swe.calc(t, i, FLAGS)
        assert ret & 4
        return pos[0]


names = ['Sun', 'Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn']


def read(t):
    """Calculate the seven geometric geocentric directions for one terrestrial Julian
    date."""
    return {name: lon(t, i) for i, name in enumerate(names)}


def spread(a):
    """Remove the largest circular gap to obtain the minimum containing arc in degrees."""
    u = sorted(a)
    return 360 - max(b - a for a, b in zip(u, u[1:] + [u[0] + 360]))


def width(t):
    """Return the smallest arc containing the geometric directions at one trial date."""
    return spread(read(t).values())


def scan(now):
    # 10-day prefilter then daily grid. The Earth year is unrelated to search bounds.
    # Allow 48 degrees in both Sun-outer offsets, then keep sub-32 degree daily arcs.
    """Screen the lookback range and refine the best sampled clusters. The coarse filter
    limits completeness."""
    end = int(4900 * 365.25)
    near = set()
    for d in range(0, end + 10, 10):
        t = now - d
        s = lon(t, 0)
        if (
            abs((lon(t, 5) - s + 180) % 360 - 180) > 48
            or abs((lon(t, 6) - s + 180) % 360 - 180) > 48
        ):
            continue
        for dd in range(max(0, d - 5), min(end, d + 5) + 1):
            near.add(dd)
    shortlist = []
    for d in sorted(near):
        t = now - d
        if spread(lon(t, i) for i in [0, 2, 3, 4, 5, 6]) > 32:
            continue
        w = width(t)
        if w < 32:
            shortlist.append((w, d))
    results = []
    for w, d in shortlist:
        res = minimize_scalar(
            lambda dt: width(now - d - dt),
            bounds=(max(-1, -d), min(1, end - d)),
            method='bounded',
            options={'xatol': 1.0e-7},
        )
        results.append((res.fun, d + res.x))
    ranked = []
    for w, d in sorted(results):
        if all(abs(d - i['days']) > 10 for i in ranked):
            ranked.append(
                dict(days=d, Julian_years=d / 365.25, width_deg=w, sky_deg=read(now - d))
            )
        if len(ranked) == 10:
            break
    return dict(
        scope_years=4900,
        days_screened=len(near),
        candidates=len(shortlist),
        best_sampled_clusters=ranked,
    )


if __name__ == '__main__':
    now = json.loads((base / 'input.json').read_text())['jdtt']
    print(read(now), flush=True)
    z = scan(now)
    (base / 'physical_scan.json').write_text(json.dumps(z, indent=2))
    print(str(z)[:500])
