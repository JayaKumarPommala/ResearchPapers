"""Compute possible zodiac origins from two reference stars.

Fieldbook chapters 10  |  Ayana_Ayanamsa_Mesadi_Independent_Test

Transform stellar coordinates into the requested frame. Compare ecliptic and polar
longitude, then subtract each coded stellar position. origins.json retains the
full precision of the modern and hybrid tilt conventions. The candidate planetary
midpoint never enters this construction.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 origins.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Independent tests. No planetary phases, fitted angle or reconstructed event time as input.
"""

from math import radians, degrees, sin, cos, asin, atan2, sqrt
from pathlib import Path
import json, erfa
import numpy as np

root = Path(__file__).resolve().parent
JD = 2451545.0
ob = erfa.obl06(JD, 0.0)


def lam(p):
    """Return the azimuth of Cartesian vector p in degrees on [0, 360)."""
    return degrees(atan2(p[1], p[0])) % 360


def project(ra, eps):
    """Convert the chosen sky vector into the chart’s rotated coordinates centred on the
    mean pole."""
    return degrees(atan2(sin(ra), cos(eps) * cos(ra))) % 360


def circ(v):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (v + 180) % 360 - 180


# 8.1-6. Constellation intervals, excluding the intercalated Abhijit from the 27 equal divisions.
stars = [
    ('Citra', 13 + 25 / 60 + 11.57937 / 3600, -(11 + 9 / 60 + 40.7501 / 3600), 13, 40),
    ('Revati', 1 + 13 / 60 + 43.88735 / 3600, 7 + 34 / 60 + 31.2745 / 3600, 26, 79),
]
catalog = {}
for name, h, d, completed, code in stars:
    # The first term counts complete sectors of 800 arcminutes. The second adds steps of
    # ten arcminutes inside a sector.
    base = (completed * 800 + 10 * code) / 60
    ra, dec = radians(15 * h), radians(d)
    p = erfa.s2c(ra, dec)
    eq = erfa.pmat06(JD, 0) @ p
    alpha = atan2(eq[1], eq[0]) % (2 * np.pi)
    ecl = erfa.ecm06(JD, 0) @ p
    lon = lam(ecl)
    lat = degrees(asin(ecl[2]))
    # Verify direct rotation through obliquity.
    alt = degrees(atan2(eq[1] * cos(ob) + eq[2] * sin(ob), eq[0])) % 360
    assert abs(lon - alt) < 1e-9
    polar = project(alpha, ob)
    # Equatorial meridian intersecting the actual J2000 ecliptic must reproduce the star RA.
    assert (
        abs(
            circ(degrees(atan2(sin(radians(polar)) * cos(ob), cos(radians(polar))) - alpha))
        )
        < 1e-9
    )
    catalog[name] = dict(
        hours_icrs=h,
        decl_icrs=d,
        ra_mean_deg=degrees(alpha),
        ss_deg=base,
        ecliptic_lon=lon,
        ecliptic_lat=lat,
        polar_lon=polar,
        polar_lat_deg=degrees(asin(eq[2]) - asin(sin(ob) * sin(radians(polar)))),
        origins_deg=dict(
            polar_J2000=circ(polar - base),
            ecliptic_J2000=circ(lon - base),
            hybrid_nominal_24=circ(project(alpha, radians(24)) - base),
            hybrid_jya_ratio=circ(project(alpha, asin(1397 / 3438)) - base),
        ),
    )
# Phase zero used as a stated calendrical convention, independent of the planetary search.
# A year count rounded to the year (no month/day assumed) from AD 499 to J2000.
ss_year = 1577917828 / 4320000
period = 4320000 / 600


def angle(y):
    """Fold the auxiliary phase to a signed quadrant and apply the three-tenths
    correction."""
    phase = (360 * y / period) % 360
    return (90 - abs((phase + 90) % 360 - 180)) * 0.3


assert [angle(j) for j in (0, 1800, 3600, 5400, 7200)] == [0.0, 27.0, 0.0, -27.0, 0.0]
zero_year = 499.0
year_difference = 2000 - zero_year
aya = dict(
    period_ss_yr=period,
    phase_deg_per_ss_yr=360 / period,
    branch_arcsec_per_ss_year=360 / period * 0.3 * 3600,
    assumed_zero_CE=zero_year,
    years_approx=year_difference,
    approx_deg=angle(year_difference),
    approx_deg_julian_year_conversion=angle(year_difference * 365.25 / ss_year),
    munjala_arcsec_per_year=199669 * 1296000 / 4320000000,
)
# Separate alternative: actual direction of the 499 CE mean equinox in the J2000 frame.
# 499.0 is a Julian epoch. This direction assumes an inertially fixed zero from then on.
v = erfa.ecm06(JD, 0) @ erfa.ltpb(499.0)[0]
aya['fixed_499_equinox_modern_projection_deg'] = lam(v)
out = dict(
    obliquity_deg=degrees(ob),
    angle_from_jya_deg=degrees(asin(1397 / 3438)),
    stars=catalog,
    time_models=aya,
)
(root / 'origins.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
