"""Test the potter’s wheel relations and the common Galactic start.

Fieldbook chapters 04, 11, 15  |  Potters-Wheel-Galactic-Test

Compute daily rates separately from orbital dynamics. Integrate positive swept
angle in each time direction and search one radial cycle for a common start.
Compare the two signed errors and their maximum in joint_test.csv. Repeating with
a shorter step checks discretization.

Study packages: numpy scipy matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 test_wheel.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Offline comparison. Use Python 3 with NumPy, SciPy and Matplotlib. Run in a clean working directory.
"""

import csv, math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from fractions import Fraction as F


def save(name, header, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with open(name + '.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)


# Bhagavata 5.23.5-6. Order the named stations starting with Abhijit. No angular widths assigned.
order = 'Abhijit Śravaṇa Dhaniṣṭhā Śatabhiṣā Pūrvabhādrapadā Uttarabhādrapadā Revatī Aśvinī Bharaṇī Kṛttikā Rohiṇī Mṛgaśīrṣa Ārdrā Punarvasu Puṣya Āśleṣā Maghā Pūrvaphālgunī Uttaraphālgunī Hasta Citrā Svātī Viśākhā Anurādhā Jyeṣṭhā Mūla Pūrvāṣāḍhā Uttarāṣāḍhā'.split()
direct = [
    ('nostrils', 'Abhijit', 'Uttarāṣāḍhā'),
    ('eyes', 'Śravaṇa', 'Pūrvāṣāḍhā'),
    ('ears', 'Dhaniṣṭhā', 'Mūla'),
    ('shoulders', 'Śatabhiṣā', 'Jyeṣṭhā'),
    ('hind_feet', 'Ārdrā', 'Āśleṣā'),
    ('hips', 'Punarvasu', 'Puṣya'),
]
# Reverse sequence from Mrgasirsa to Purvabhadrapada, facing Magha to Anuradha.
pairs = direct + [('ribs', order[11 - n], order[16 + n]) for n in range(8)]
assert len(set(order)) == 28 and len(set(y for _, a, b in pairs for y in [a, b])) == 28
assert all(order.index(a) + order.index(b) == 27 for _, a, b in pairs)
save(
    'shishumara',
    'part right_index right left_index left index_sum basis',
    sorted(
        [
            [
                k,
                order.index(a),
                a,
                order.index(b),
                b,
                order.index(a) + order.index(b),
                'reconstructed_from_sequence' if k == 'ribs' else 'explicit',
            ]
            for k, a, b in pairs
        ],
        key=lambda x: x[1],
    ),
)
Y = 4320000
D = 1577917828
N = 1582237828
assert N - Y == D
circ = F(57753336 * 324000, Y)
assert circ * 60 == 259890012 and circ * Y * 1000 == 18712080864000000
print('Solar, stellar, space', float(circ), circ * 60, circ * Y * 1000)
print(
    'Jupiter, Saturn, JS triple synodic, stellar turn sec',
    5 * Y / 364220,
    2 * Y / 146568,
    3 * Y / (364220 - 146568),
    86400 * D / N,
)
save(
    'mean_motion',
    'argument revolutions_per_mahayuga east_deg_per_civil_day mean_days_per_27th_magnitude net_west_turns_per_mahayuga',
    [
        [k, n, 360 * n / D, D / abs(27 * n), N - n]
        for k, n in [
            ('Sun', Y),
            ('Moon', 57753336),
            ('Mars', 2296832),
            ('Jupiter', 364220),
            ('Saturn', 146568),
            ('ascending_node', -232238),
        ]
    ],
)
# Cepheid rotation curve Table 1 https://arxiv.org/pdf/2512.21780
R = [6.58, 7.49, 8.48, 9.50, 10.52, 11.42, 12.50, 13.50, 14.46, 15.21, 15.88, 17.58]
V = [
    242.92,
    239.31,
    236.54,
    232.36,
    229.97,
    233.57,
    233.38,
    237.05,
    237.11,
    237,
    231.03,
    224.03,
]
K = 31557600e6 / 3.0856775814913673e16  # kpc per Myr for 1 km/s
T = D / 1e6 / 365.25  # one classical mahayuga in Myr of Julian years
dt = 360 / 54
print('Myr per mahayuga', T, 'uniform mas/Julian yr', 1296 / (T * 54))


def calc(r0, vt, vr, sign, maxstep, flat=False):
    # positive integration variable = elapsed time in chosen direction. Angle = positive travel.
    """Integrate positive travel in the requested direction and compare elapsed-time and
    angle-indexed samples."""
    # Tangential speed times radius is conserved for the assumed central force. K first
    # converts km/s to kpc per Myr.
    h = r0 * vt * K

    def rhs(t, y):
        """Return derivatives in state-vector order. The angular component follows the
        tangential speed divided by radius."""
        r, v, theta = y
        assert R[0] <= r <= R[-1]
        vc = 236.8 if flat else np.interp(r, R, V)
        return v, h * h / r**3 - (vc * K) ** 2 / r, h / r**2

    z = solve_ivp(
        rhs,
        (0, 265),
        [r0, sign * vr * K, 0.0],
        method='DOP853',
        dense_output=True,
        max_step=maxstep,
        rtol=1e-11,
        atol=1e-13,
    )
    assert z.success
    n = np.arange(55)
    r, u, theta = z.sol(n * T)
    angle = np.rad2deg(theta)
    times = np.array(
        [brentq(lambda x: np.rad2deg(z.sol(x)[2]) - j * dt, 0, 265) for j in n]
    )
    speeds = h / r / K

    def energy(radius, velocity):
        """Compare radial kinetic and effective potential terms. A constant potential
        offset cancels in drift tests."""
        from scipy.integrate import quad

        pot = quad(
            lambda a: ((236.8 if flat else np.interp(a, R, V)) * K) ** 2 / a,
            r0,
            radius,
            points=R,
        )[0]
        return 0.5 * (velocity**2 + (h / radius) ** 2) + pot

    e = np.array([energy(x, y) for x, y in zip(r, u)])
    assert np.ptp(e) / abs(e[0]) < 1e-7
    return angle, times, r, speeds


cases = [
    ('adopted', 8.2759, 250.73, -11.1, False),
    ('paper_inputs', 8.275, 250.2, -11.1, False),
    ('flat_comparison', 8.2759, 250.73, -11.1, True),
]
summary = []
intervals = []
for title, r0, vt, vr, flat in cases:
    for sign, direction in [(-1, 'past'), (1, 'future')]:
        a, t, r, v = calc(r0, vt, vr, sign, 0.25, flat)
        b, s, _, _ = calc(r0, vt, vr, sign, 0.10, flat)
        assert abs(b - a).max() < 1e-5 and abs(s - t).max() < 1e-5
        diff = a - np.arange(55) * dt
        da = np.diff(a)
        dur = np.diff(t)
        summary.append(
            [
                title,
                direction,
                a[1],
                a[27],
                a[54],
                t[27],
                t[54],
                da.min(),
                da.max(),
                dur.min(),
                dur.max(),
                abs(diff).max(),
                abs(diff).argmax(),
            ]
        )
        print(*summary[-1])
        for i in range(1, 55):
            intervals.append(
                [
                    title,
                    direction,
                    i,
                    i * T,
                    i * dt,
                    a[i],
                    diff[i],
                    da[i - 1],
                    r[i],
                    v[i],
                    t[i],
                    dur[i - 1],
                ]
            )
save(
    'comparison',
    'model direction deg_at_1 deg_at_27 deg_at_54 Myr_to_180 Myr_to_360 min_deg_per_mahayuga max_deg_per_mahayuga min_Myr_per_sector max_Myr_per_sector max_abs_phase_error_deg index_of_max',
    summary,
)
save(
    'intervals',
    'model direction i elapsed_Julian_Myr uniform_deg integrated_deg error_deg step_deg radius_kpc tangential_km_s Myr_to_i_sectors Myr_for_sector_i',
    intervals,
)


# Evaluate the effect of shifting the starting phase in this same potential.
def phase_test(title, r0, vt, vr, flat):
    """Find the shared starting phase that minimizes the larger of the two absolute
    angular discrepancies."""
    h = r0 * vt * K

    def rhs(t, y):
        """Return derivatives in state-vector order. The angular component follows the
        tangential speed divided by radius."""
        r, v, theta = y
        assert R[0] < r < R[-1]
        return (
            v,
            h * h / r**3 - ((236.8 if flat else np.interp(r, R, V)) * K) ** 2 / r,
            h / r**2,
        )

    def peri(t, y):
        """Detect a zero in radial velocity. Event direction distinguishes the two
        turning points."""
        return y[1]

    peri.direction = 1
    z = solve_ivp(
        rhs,
        [0, 550],
        [r0, vr * K, 0.0],
        events=peri,
        method='DOP853',
        rtol=1e-12,
        atol=1e-14,
        dense_output=True,
        max_step=0.25,
    )
    t0, t1 = z.t_events[0][:2]
    p = t1 - t0
    q = z.sol(t1)[2] - z.sol(t0)[2]
    print(
        'Radial cycle Myr',
        p,
        'azimuthal period Myr',
        p * 2 * np.pi / q,
        'deg per radial cycle',
        np.rad2deg(q),
    )
    rows = []
    x = np.arange(4096) / 4096 * p
    for n in (1, 27, 54):
        ang = np.rad2deg(z.sol(x + n * T)[2] - z.sol(x)[2])
        rows.append(
            [
                n,
                n * dt,
                ang.min(),
                ang.mean(),
                ang.max(),
                np.min(abs(ang - n * dt)),
                np.max(abs(ang - n * dt)),
            ]
        )
        print(rows[-1])
    from scipy.optimize import minimize_scalar

    # Subtract the initial azimuth for both comparisons. Separate starting epochs would
    # give the fit another free parameter.
    def offsets(t):
        """Evaluate the half- and full-turn errors from the same starting time."""
        return np.rad2deg(z.sol(t + np.array([27, 54]) * T)[2] - z.sol(t)[2]) - [180, 360]

    half = np.rad2deg(z.sol(x + 27 * T)[2] - z.sol(x)[2]) - 180
    full = np.rad2deg(z.sol(x + 54 * T)[2] - z.sol(x)[2]) - 360
    loss = np.maximum(abs(half), abs(full))
    best = x[loss.argmin()]
    opt = minimize_scalar(
        lambda t: np.max(abs(offsets(t))),
        bounds=(best - p / 4096, best + p / 4096),
        method="bounded",
        options={"xatol": 1e-10},
    )
    print(
        'Best joint fit (minimize worst error), offset Myr and errors in degrees',
        opt.x,
        offsets(opt.x),
    )
    fits.append([title, p, p * 2 * np.pi / q, opt.x, *offsets(opt.x), opt.fun])
    if title != "adopted":
        return
    save(
        "starting_phase",
        "offset_Myr error_at_27_deg error_at_54_deg larger_absolute_error_deg",
        zip(x, half, full, loss),
    )
    save(
        'phase_scan',
        'mahayugas proposed_deg min_deg mean_deg max_deg smallest_abs_error_deg largest_abs_error_deg',
        rows,
    )


fits = []
for case in cases:
    phase_test(*case)
save(
    "joint_test",
    "model radial_period_Myr mean_period_Myr best_offset_Myr error_27_deg error_54_deg worst_error_deg",
    fits,
)
