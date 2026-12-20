"""Build a second set of present-day phase proxies.

Fieldbook chapters 07  |  Kali_Jya

Import the cached element reader from inverse.py and use ERFA lunar arguments plus
approximate planetary means. Transform the directions to a common frame. Comparing
these inputs with the osculating set measures sensitivity to the starting
convention.

Study packages: numpy pyerfa
This is a helper module. Running it directly initializes its definitions. For
visible output, run the driver listed below in the same directory.
    python -X utf8 results.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

from inverse import *

# JPL short-interval approximate elements at the modern date only.
# The rate table uses Julian centuries since J2000. One Julian century contains 36,525
# days.
T = (2461390 - 2451545) / 36525
L = np.array(
    [100.46457166 + 180, 252.25032350, 181.97909950, -4.55343205, 34.39644051, 49.95424423]
)
Ldot = np.array(
    [
        35999.37244981,
        149472.67411175,
        58517.81538729,
        19140.30268499,
        3034.74612775,
        1222.49362201,
    ]
)
import erfa

# IERS 2003 Delaunay arguments. Convert the mean ecliptic directions of
# date into the J2000 convention via the ecliptic precession rotation.
om = erfa.faom03(T)
la = erfa.faf03(T) + om
a = la - erfa.fal03(T) + np.pi


def f2000(x):
    """Rotate the argument into a common J2000 comparison frame before forming a
    difference."""
    m = erfa.ecm06(2451545.0, 0.0) @ erfa.ecm06(2461390.0, 0.0).T
    v = m @ np.array([np.cos(x), np.sin(x), 0.0])
    return np.degrees(np.arctan2(v[1], v[0])) % 360


alt = np.r_[(L + T * Ldot) % 360, [f2000(x) for x in [la, om, a]]]
if __name__ == '__main__':
    print(alt, wrap(obs - alt))
    for n, o, h in [
        (9, alt, None),
        (7, alt, None),
        (8, obs, None),
        (9, obs, 24.0),
        (7, obs, 24.0),
        (9, alt, 24.0),
    ]:
        r = shortlist(search(o, range(n), h))
        for e, t, b in r[:2]:
            print(
                n,
                h,
                round(t / 365.25, 5),
                round(t, 2),
                round(e, 4),
                round(b, 4),
                wrap(o - t * rate - target - b).round(2),
            )
