"""Apply tabulated Jyā and continuous trigonometry to fitted longitudes.

Fieldbook chapters 03, 07  |  Kali_Jya

Read ranks.csv beside the NASA directory. Fold into the first quadrant before
interpolating the table. Return the original sign and compare the two branches in
positions.csv. Earth’s proxy is opposite the corrected Sun. The node’s opposite
supplies no additional constraint.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 jya.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Separate formal SS epoch from the numerical back-projection of measured phases."""

from inverse import *

R = 3438
J = np.array(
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
A = np.arange(25) * 3.75


def j(x, tab):
    """Return the signed sine length for x degrees. The units are parts of the adopted
    radius of 3,438."""
    x = wrap(x)
    if not tab:
        return R * math.sin(math.radians(x))
    return math.copysign(np.interp(min(abs(x), 180 - abs(x)), A, J), x)


def arc(y, tab):
    """Invert the first-quadrant sine length and restore its sign, returning an angle in
    degrees."""
    if not tab:
        return math.degrees(math.asin(y / R))
    return math.copysign(np.interp(abs(y), J, A), y)


def correct(x, c, tab, fast=False):
    """Interpolate the epicycle size. In fast mode account for the varying resultant
    distance before inversion."""
    s = j(x, tab)
    k = j(90 - x, tab)
    f = (c[0] + (c[1] - c[0]) * abs(s) / R) / 360
    y = f * s
    if fast:
        y = y * R / math.hypot(R + f * k, y)
    return arc(y, tab)


def calc(z, tab):
    # SS I.41,47. End of Krita plus half a mahayuga in years since motions start.
    """Apply the solar, lunar and planetary corrections to the phase vector z. The final
    item is the opposite Sun direction."""
    fraction = (1953720000 + 2160000) / 4320000000
    ap = (np.array([387, 368, 535, 204, 900, 39]) * 360 * fraction) % 360
    sun = z[0] + correct(ap[0] - z[0], (14, 14 - 1 / 3), tab)
    moon = z[6] + correct(z[8] - z[6], (32, 32 - 1 / 3), tab)
    out = [sun, moon]
    for i, (c, d) in enumerate(
        zip(
            [(30, 28), (12, 11), (75, 72), (33, 32), (49, 48)],
            [(133, 132), (262, 260), (235, 232), (70, 72), (39, 40)],
        ),
        1,
    ):
        mean, fast = (z[0], z[i]) if i < 3 else (z[i], z[0])
        # The two half corrections estimate the anomaly. The next two corrections use that
        # estimate but resume from the original mean longitude.
        first = mean + correct(fast - mean, d, tab, True) / 2
        second = first + correct(ap[i] - first, c, tab) / 2
        third = mean + correct(ap[i] - second, c, tab)
        out.append(third + correct(fast - third, d, tab, True))
    return np.array(out + [z[7], z[7] + 180, sun + 180]) % 360


if __name__ == '__main__':
    with open(P / 'ranks.csv') as f:
        rows = list(csv.DictReader(f))
    with open(P / 'positions.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(
            [
                'case',
                'body',
                'SS_table_deg',
                'SS_continuous_deg',
                'J2000_proxy_table_deg',
                'J2000_proxy_continuous_deg',
            ]
        )
        for r in rows:
            if r['rank'] != '1' or r['model'] not in ('Horizons9', 'Mean9'):
                continue
            h = float(r['zero_deg'])
            for case, z in [
                ('ideal', target),
                ('backfit', target + np.array([float(r['resid_' + n]) for n in names])),
            ]:
                tab = calc(z, True)
                exact = calc(z, False)
                print(
                    r['model'],
                    case,
                    'SS',
                    tab.round(4),
                    'J2000 Earth',
                    round((tab[-1] + h) % 360, 4),
                    'continuous SS Earth',
                    round(exact[-1], 4),
                )
                for n, u, v in zip(
                    [
                        'Sun',
                        'Moon',
                        'Mercury',
                        'Venus',
                        'Mars',
                        'Jupiter',
                        'Saturn',
                        'Rahu',
                        'Ketu',
                        'Earth_heliocentric',
                    ],
                    tab,
                    exact,
                ):
                    w.writerow(
                        [r['model'] + '_' + case, n, u, v, (u + h) % 360, (v + h) % 360]
                    )
    assert abs(calc(target, True)[-1] - calc(target, False)[-1]) < 0.01
