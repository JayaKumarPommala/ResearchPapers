"""Compare daily motion and proposed solar motion against Ākāśagaṅgā.

Fieldbook chapters 04, 11, 15  |  Akasha_Ganga_Chayapatha_Solar_Angular_Motion

Construct rates from their own time units, then work through the separate geometry
example. Read rates.csv and illustrative_geometry.csv together. The apparent band
has no hard edge from which an epoch can be read.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 check.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Reproduce the longitudinal rate and test whether it fixes a band-crossing rate.
Python 3.9+ only. No epoch, modern Milky Way coordinates or long cycle is supplied.
"""

from fractions import Fraction as F
from decimal import Decimal, localcontext
from pathlib import Path
import csv
from math import radians, sin, asin, degrees


def save(name, head, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with Path(__file__).with_name(name).open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(head)
        writer.writerows(rows)


def display(q):
    """Convert an exact quantity for reporting. Keep the original fraction for identity
    checks."""
    with localcontext() as ctx:
        ctx.prec = 36
        return format(Decimal(q.numerator) / Decimal(q.denominator), '.12f')


# Surya Siddhanta I.26-29, 34, 37, 39 and 53. One common counting interval.
civil = 1_577_917_828
stellar = 1_582_237_828
solar = 4_320_000
assert stellar - civil == solar
omega = F(360 * solar, civil)
assert omega == 360 * (F(stellar, civil) - 1)
year = F(civil, solar)
assert year * omega == 360
# A fixed longitude drops out of any unwrapped differential.
for zero in (0, 10, 120, 270):
    for t in (0, 1, 35, 365, 10000):
        assert ((t + 1) * omega - zero) - (t * omega - zero) == omega
# BhP 5.22.5, with the SS II.64 equal nakshatra convention for this check.
width = F(800, 60)
naks = F(9, 4) * 12
assert naks * width == 360
assert naks * width / year == omega
results = [
    ('Mean solar longitude rate', omega, 'degrees per mean civil day'),
    ('Same rate', omega * 3600, 'arcseconds per mean civil day'),
    ('Same rate', omega * 3600 / 24, 'arcseconds per mean civil hour'),
    ('Advance per sidereal day', F(360 * solar, stellar), 'degrees per sidereal day'),
    ('Mean solar year', year, 'mean civil days'),
    ('One equal nakshatra', width, 'degrees'),
    ('Time to cover one equal nakshatra', width / omega, 'mean civil days'),
    ('Mean annual advance', year * omega, 'degrees per mean solar year'),
]
save(
    'rates.csv',
    ['Quantity', 'Exact ratio', 'Decimal', 'Unit'],
    [(k, q, display(q), u) for k, q, u in results],
)
# Illustrative synthetic bands. At a node, the derivative of the signed
# angular latitude b=asin(sin(i)*sin(lambda-Omega)) is omega*sin(i).
# The inclinations below are invented test cases, not measurements.
cases = []
for i in [0, 30, 60, 90]:
    h = 0.0001

    # Inspect the reference direction before using this projection. A projected angle need
    # not grow at the same rate as orbital azimuth.
    def angle(t):
        """Evaluate the illustrative angular geometry at the specified model time."""
        return degrees(asin(sin(radians(i)) * sin(radians(float(omega) * t))))

    numerical = (angle(h) - angle(-h)) / (2 * h)
    analytic = float(omega) * sin(radians(i))
    assert abs(numerical - analytic) < 1e-10
    cases.append((i, display(omega), format(analytic, '.12f'), format(numerical, '.12f')))
save(
    'illustrative_geometry.csv',
    [
        'Synthetic inclination deg',
        'Longitude deg per day',
        'Signed transverse rate at node deg per day',
        'Finite difference check',
    ],
    cases,
)
print('Mean geocentric solar longitude:', display(omega), 'deg per civil day')
print('Exact', omega, 'degrees per day. Checks passed.')
