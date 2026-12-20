"""Propagate mean arguments across the four yuga boundaries.

Fieldbook chapters 02, 05, 06  |  Surya_Siddhanta_Yuga_Motions_and_Ayana

Use 4, 3, 2 and 1 tenths of a mahāyuga for the successive increments. A boundary
uses accumulated time from the adopted origin. Compare the folded ayana branch
with the smooth projection in ayana.csv before interpreting the plots.

Study packages: matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 check.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Mean angular advances under a uniform solar-year parameter t.
Run python3 check.py. No third-party packages required.
Sanskrit base text, Surya Siddhanta I.15-17, 29-33, 40-47, 53-58 and III.9-10
https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१
https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_३
Sanskrit commentary on III.9-10, using 600 cycles and 3/10 of the signed quadrant arc
https://www.csu-lucknow.edu.in/e-books/suryasiddhant/p85.html

Continuous idealized times exclude civil-day truncation and true-position corrections.
The four shares come from I.17. Each share measures an increment within the age.
The boundary file instead measures longitudes from the text's creation reference.
The extra sine column tests a geometric projection with the same 27 degree amplitude.
Neither calculation assigns a physical orbit to the phase.
"""

from fractions import Fraction as F
from decimal import Decimal as D
from math import gcd, sin, asin, radians, degrees
from pathlib import Path
import csv


def write(file, header, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(file).open('w', newline='', encoding='utf8') as f:
        w = csv.writer(f)
        w.writerow(header)
        for row in rows:
            w.writerow(
                [
                    (
                        format(D(x.numerator) / D(x.denominator), 'f')
                        if isinstance(x, F)
                        else x
                    )
                    for x in row
                ]
            )


M = 12000 * 360
weights = (4, 3, 2, 1)
names = ['Krita', 'Treta', 'Dvapara', 'Kali']
# I.29 includes the sighras of Mars, Jupiter and Saturn in the Sun-rate group.
base = {
    'Sun, Mercury and Venus mean points and outer sighras': 4320000,
    'Moon': 57753336,
    'Mars': 2296832,
    'Mercury sighra': 17937060,
    'Jupiter': 364220,
    'Venus sighra': 7022376,
    'Saturn': 146568,
}
moon = {'Lunar apogee': 488203, 'Lunar ascending node': -232238}
ay = 30 * 20
rates = {**base, **moon, 'Ayana phase (commentary)': ay}
slow = {
    'Sun apse': 387,
    'Mars apse': 204,
    'Mercury apse': 368,
    'Jupiter apse': 900,
    'Venus apse': 535,
    'Saturn apse': 39,
    'Mars node': -214,
    'Mercury node': -488,
    'Jupiter node': -174,
    'Venus node': -903,
    'Saturn node': -662,
}
all_rates = {**rates, **{k: F(n, 1000) for k, n in slow.items()}}


def shares(q):
    """Distribute quantity q by the four yuga weights. The fractions must sum to q
    exactly."""
    a = [F(q * w, 10) for w in weights]
    assert sum(a) == q
    return a


write(
    'yuga_advances.csv',
    ['Motion', 'Mahayuga', *names],
    [['Duration (solar years)', M, *shares(M)]]
    + [[k, v, *shares(v)] for k, v in all_rates.items()],
)
# I.45-47 gives years from creation through the end of this Krita.
at_krita = F(1953720000, M)
assert at_krita == F(1809, 4)
epochs = [
    at_krita - F(4, 10),
    at_krita,
    at_krita + F(3, 10),
    at_krita + F(5, 10),
    at_krita + F(6, 10),
]


def longitudes(q):
    """Apply turns per mahāyuga to each elapsed epoch. Convert only the fractional turn
    into degrees."""
    return [(q * t % 1) * 360 for t in epochs]


assert gcd(*base.values()) == 4
assert all(longitudes(q)[1] == longitudes(q)[3] == 0 for q in base.values())
assert [longitudes(q)[1] for q in moon.values()] == [270, 180]
assert [longitudes(q)[3] for q in moon.values()] == [90, 180]
assert longitudes(ay) == [0] * 5
write(
    'boundary_degrees.csv',
    [
        'Phase in degrees',
        'Krita start',
        'Treta start',
        'Dvapara start',
        'Kali start',
        'Kali end',
    ],
    [[k, *longitudes(q)] for k, q in rates.items()],
)
p = F(M, ay)


# This triangular wave agrees with the principal inverse sine of a sine, with degrees used
# for both input and output.
def folded(x):
    """Return the signed triangular phase in degrees. Each quarter turn reverses or
    crosses zero."""
    return 90 - abs((x + 90) % 360 - 180)


samples = []
for y in range(int(p) + 1):
    x = 360 * y / p
    a = F(3, 10) * folded(x)
    s = sin(radians(float(x)))
    assert abs(0.3 * degrees(asin(s)) - float(a)) < 1e-8
    samples.append([y, x, a, round(27 * s, 10)])
assert all(
    b[1] > a[1] and abs(b[2] - a[2]) * 3600 == 54 for a, b in zip(samples, samples[1:])
)
assert [r[2] for r in samples[::1800]] == [0, 27, 0, -27, 0]
assert samples[600][2] == 9 and samples[600][3] == 13.5
write(
    'ayana.csv',
    [
        'Elapsed mean solar years',
        'Unwrapped phase deg',
        'Folded correction deg',
        'Simple sine projection deg',
    ],
    samples[::60],
)
print('All checks passed for 21 rates, 5 boundaries and', len(samples), 'phase samples.')
