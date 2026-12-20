"""Compare a scaled three-component Galaxy with 53, 54 and 55 mahāyugas.

Fieldbook chapters 01, 15  |  Sources_and_Comparison

Normalize the bulge, disc and halo so the radial acceleration at (1, 0) is −1.
Integrate the same state 500 Myr in each direction. Divide total angle by total
time before inverting the rate. Inspect the mean period and the half-turn angle
separately in model_results.csv. The assumed 3202 BCE endpoint enters only the
final comparison.

Study packages: numpy scipy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 compare.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Three-dimensional Galactic test. Requires Python 3, NumPy and SciPy.
Uses the shape of MWPotential2014, scaled to the constants specified in the note.
This script implements the accelerations directly. It does not require galpy.
"""

from pathlib import Path
import csv
import numpy as np
from scipy.special import gammainc
from scipy.integrate import solve_ivp

K = 365.25 * 86400 * 1e6 / 3.085677581491367e16  # km/s to kpc/Myr
a, b, rc, rs = 3 / 8, 0.28 / 8, 1.9 / 8, 16 / 8


def nfw(x):
    """Evaluate the dimensionless enclosed-mass factor. The value at the scale radius
    supplies the halo normalization."""
    return np.log1p(x) - x / (1 + x)


def force(R, z):
    """Return radial and vertical accelerations at cylindrical radius R and height z in
    normalized units."""
    r = np.hypot(R, z)
    # The r cubed in the denominator converts the direction vector to an inverse-square
    # field. The two mass profiles are normalized at the reference radius.
    sphere = (
        0.05 * gammainc(0.6, (r / rc) ** 2) / gammainc(0.6, (1 / rc) ** 2)
        + 0.35 * nfw(r / rs) / nfw(1 / rs)
    ) / r**3
    h = np.hypot(z, b)
    disk = 0.60 * ((1 + (a + b) ** 2) / (R * R + (a + h) ** 2)) ** 1.5
    return -R * (sphere + disk), -z * (sphere + disk * (a + h) / h)


assert np.allclose(force(1.0, 0.0), [-1.0, 0.0])


def integrate(R0=8.23, Vc=236, U=10, V=11, W=7.3, z=0.016, step=1.0):
    """Integrate both temporal directions. Inputs use kpc, km/s and Myr. Return a
    dictionary of periods, extrema and angle tests."""
    unit = K * Vc / R0
    initial = [1.0, z / R0, 0.0, -U / Vc, W / Vc, 1 + V / Vc]  # R,z,phi,vR,vz,vphi

    def rhs(t, y):
        """Return derivatives in state-vector order. The angular component follows the
        tangential speed divided by radius."""
        R, h, phi, u, w, v = y
        gr, gz = force(R, h)
        return unit * np.array([u, w, v / R, gr + v * v / R, gz, -u * v / R])

    paths = []
    for sign in [-1, 1]:
        s = solve_ivp(
            rhs,
            [0, sign * 500],
            initial,
            rtol=2e-12,
            atol=2e-14,
            max_step=step,
            method='DOP853',
            dense_output=True,
        )
        assert s.success
        paths.append(s.sol)
    past, future = paths
    angles = [f(500 * sgn)[2] * sgn for f, sgn in zip(paths, [-1, 1])]
    # Combine elapsed time and swept angle first. Taking an arithmetic mean of the two
    # periods would weight unequal angular advances incorrectly.
    T = 2 * np.pi * 1000 / sum(angles)
    sample = np.hstack(
        [f(np.linspace(0, sgn * 500, 10001)) for f, sgn in zip(paths, [-1, 1])]
    )
    r = sample[0]
    assert np.max(abs(r * sample[5] / initial[5] - 1)) < 1e-8
    ecc = (r.max() - r.min()) / (r.max() + r.min())
    out = dict(
        R0_kpc=R0,
        Vc_kms=Vc,
        U_kms=U,
        V_kms=V,
        W_kms=W,
        mean_period_Myr=T,
        past_500_Myr_period=1000 * np.pi / angles[0],
        future_500_Myr_period=1000 * np.pi / angles[1],
        eccentricity=ecc,
        zmax_pc=np.max(abs(sample[1])) * R0 * 1000,
    )
    for n in (53, 54, 55):
        out[f'abs_error_{n}_Myr'] = abs(T - 4.32 * n)
    out['nearest_of_three'] = min((53, 54, 55), key=lambda n: abs(T - n * 4.32))
    # Separately, check actual backward angles with a nominal 3202 BCE endpoint.
    t = -(2026 + 3202 - 1) / 1e6
    for n in (27, 53, 54, 55):
        out[f'deg_back_{n}'] = np.degrees(past(t)[2] - past(t - 4.32 * n)[2])
    return out


def main():
    """Compare the nominal run, a smaller step and single-parameter perturbations. Save
    one row per adopted state."""
    central = integrate()
    repeat = integrate(step=0.4)
    assert abs(central['mean_period_Myr'] - repeat['mean_period_Myr']) < 1e-6
    rows = [central] + [
        integrate(**case)
        for case in [
            dict(V=9),
            dict(V=13),
            dict(R0=8.18),
            dict(R0=8.28),
            dict(U=8),
            dict(U=12),
            dict(W=7),
            dict(W=7.6),
        ]
    ]
    with Path(__file__).with_name("model_results.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=central.keys())
        writer.writeheader()
        writer.writerows(rows)
    print(central)
    for r in rows:
        print(
            *(
                r[k]
                for k in [
                    'R0_kpc',
                    'V_kms',
                    'U_kms',
                    'W_kms',
                    'mean_period_Myr',
                    'nearest_of_three',
                    'deg_back_27',
                ]
            )
        )
    # Arithmetic checks independent of the orbit.
    assert 21600 * 10800 == 54 * 4320000
    assert 14 * (71 * 400 + 160) + 160 == 400000
    assert 12000 - 14 * 854 == 44
    assert 1200 + 2800 + 3600 + 4800 == 12400
    assert 1200 + 2400 + 3600 + 4800 == 12000
    for lo, hi in [(225, 250), (210, 260)]:
        print(
            lo,
            hi,
            [
                n
                for n in range(1, 121)
                if lo * 1000000 <= n * 4320000 <= hi * 1000000 and 2160 % n == 0
            ],
        )


if __name__ == '__main__':
    main()
