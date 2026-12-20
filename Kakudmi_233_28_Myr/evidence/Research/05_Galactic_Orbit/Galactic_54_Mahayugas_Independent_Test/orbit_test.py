"""Compare planar and three-dimensional Galactic trajectories.

Fieldbook chapters 05, 15  |  Galactic_54_Mahayugas_Independent_Test

Use the selected speed curve and the galpy comparison potentials. Measure
unwrapped azimuth over time, test drift of angular momentum, and compare
interpolated crossings with whole-period trends. models.csv, window.csv and
steps.csv correspond to different questions.

Study packages: numpy scipy galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 orbit_test.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
No planetary dates, planetary phases or Galactic start angles are inputs."""

from pathlib import Path
import csv, math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

P = Path(__file__).resolve().parent
K = 365.25 * 86400 * 1e6 / 3.085677581491367e16  # km/s -> kpc per Myr
MY = 4.32
H = 27 * MY
F = 2 * H
L = MY / 10
R = 8.178
VP = 30.30 * R
U = 10.5
W = 7.33
Z = 0.016


def save(file, cols, data):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with open(P / file, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(cols.split())
        w.writerows(data)


def run3d(label, pot, runit, vunit, step=0.1, T=1200):
    """Integrate a scaled galpy potential backward and return a common tuple of time,
    angle and state arrays."""
    from galpy.orbit import Orbit

    t = np.linspace(0, T, round(T / step) + 1)
    o = Orbit(
        [R / runit, -U / vunit, VP / vunit, Z / runit, W / vunit, 0.0], ro=runit, vo=vunit
    )
    o.integrate(-t * K * vunit / runit, pot, method='dop853_c', progressbar=False)
    a = o.getOrbit()
    return (
        t,
        -np.rad2deg(np.unwrap(a[:, 5])),
        a[:, 0] * runit,
        a[:, 3] * runit,
        a[:, 1] * vunit,
        a[:, 4] * vunit,
        a[:, 2] * vunit,
    )


def test(label, data):
    """Check angular momentum, interpolate target crossings and report the mean period
    and finite sweeps."""
    t, theta, r, z, vr, w, v = data
    fn = CubicSpline(t, theta)
    assert np.all(np.diff(theta) > 0)
    drift = max(abs(r * v / R / VP - 1))
    assert drift < 1e-6
    fr = CubicSpline(t, r)
    fz = CubicSpline(t, z)

    def span(d):
        # exact extrema of the interpolated angular-difference function on [0,L]
        """Find extrema of the angular increment using spline knots and interior
        stationary points."""
        # A shifted interval can cross a knot at either end. Merge both sets before
        # evaluating derivative zeros.
        knots = np.unique(np.r_[0.0, L, t[(t > 0) & (t < L)], t[(t > d) & (t < d + L)] - d])
        ks = [knots[0]]
        for x in knots[1:]:
            if x - ks[-1] > 1e-8:
                ks.append(x)

        def gap(x):
            """Subtract the starting phase from the phase d Myr later without reducing it
            modulo one turn."""
            return fn(x + d) - fn(x)

        from scipy.interpolate import CubicHermiteSpline

        a = np.array(ks)
        s = CubicHermiteSpline(a, gap(a), fn(a + d, 1) - fn(a, 1))
        xs = np.r_[0.0, L, s.derivative().roots(extrapolate=False)]
        vals = gap(xs)
        return vals.min(), vals.max()

    def first(deg):
        """Solve for the first time the monotone angular track reaches the requested
        degrees."""
        return brentq(lambda x: fn(x) - deg, 0, t[-1])

    def root(arr):
        """Refine the first sign change. Report NaN where the sampled track supplies no
        crossing."""
        i = np.where(np.sign(arr[:-1]) != np.sign(arr[1:]))[0]
        if not len(i):
            return float('nan')
        i = i[0]
        return brentq(CubicSpline(t, arr), t[i], t[i + 1])

    # long baseline angular rate from a straight-line fit for at least 4 orbits
    period = 360 / np.polyfit(t, theta, 1)[0]
    h1, h2 = span(H)
    f1, f2 = span(F)
    out = [
        label,
        fn(H),
        fn(F),
        first(180),
        first(360),
        period,
        period / MY,
        h1,
        h2,
        f1,
        f2,
        fn(L),
        root(vr),
        root(z),
        fr(F) - R,
        fz(F) - z[0],
        drift,
    ]
    print(' '.join([label] + [f'{float(x):.6f}' for x in out[1:]]), flush=True)
    for tau in np.linspace(0, L, 433):
        windows.append(
            [label, tau * 1e6, fn(tau), fn(tau + H) - fn(tau), fn(tau + F) - fn(tau)]
        )
    for d in np.arange(0, 55) * MY:
        # independent projection with Jyā and Koṭijyā
        rad = np.radians(fn(d))
        j = np.sin(rad)
        k = np.cos(rad)
        assert abs((np.degrees(np.arctan2(j, k)) - fn(d) + 180) % 360 - 180) < 1e-8
        series.append([label, d / MY, d, fn(d), j, k, fr(d), fz(d)])
    return out


# Table 4, Zavada & Piska 2026, circular speeds. Linear interpolation.
rr = np.arange(5.3, 11.71, 0.2)
vv = np.array(
    [
        226.66,
        228.7,
        230.1,
        230.95,
        232.09,
        233.23,
        233.59,
        233.93,
        234.45,
        234.84,
        235.32,
        235.68,
        235.73,
        235.4,
        234.96,
        233.57,
        232.63,
        232.2,
        231.43,
        230.6,
        229.59,
        228.78,
        228.23,
        228,
        227.38,
        227.05,
        226.3,
        226.22,
        226.55,
        226.4,
        226.85,
        227.16,
        227.22,
    ]
)


def planar(shift=0.0, step=0.1, T=1200):
    """Integrate the tabulated circular-speed curve with a uniform velocity shift. Return
    the same layout as run3d."""

    def rhs(t, p):
        """Integrate backward time as a positive duration, reversing the radial evolution
        and accumulating positive travel."""
        r, u, a = p
        assert rr[0] <= r <= rr[-1]
        vc = np.interp(r, rr, vv) + shift
        v = VP * R / r
        return [-K * u, K * (vc**2 - v**2) / r, K * v / r]

    t = np.linspace(0, T, round(T / step) + 1)
    sol = solve_ivp(
        rhs,
        (0, T),
        [R, -U, 0],
        t_eval=t,
        rtol=2e-11,
        atol=2e-13,
        method='DOP853',
        max_step=1.0,
    )
    assert sol.success
    r, u, a = sol.y
    return t, np.degrees(a), r, t * 0, u, t * 0, VP * R / r


series = []
windows = []
cols = 'model deg27 deg54 first180_Myr first360_Myr trend_Myr trend_in_mahayugas min27 max27 min54 max54 window_width_deg previous_radial_turn_Myr previous_plane_cross_Myr dR54_kpc dz54_kpc Lz_relative_drift'
if __name__ == '__main__':
    from galpy.potential import MWPotential2014

    out = []
    for name, dv in [('Gaia', 0), ('Gaia_minus6', -6), ('Gaia_plus6', 6)]:
        out.append(test(name, planar(dv)))
    out.append(test('MW14_scaled', run3d('MW14', MWPotential2014, R, 236.0)))
    from galpy.potential.McMillan17 import McMillan17

    out.append(test('McMillan17', run3d('McMillan17', McMillan17, 8.21, 233.1)))
    save('models.csv', cols, out)
    save(
        'window.csv',
        'model trial_lookback_years angle_deg swept_27_deg swept_54_deg',
        windows,
    )
    save(
        'steps.csv',
        'model mahayugas Myr swept_deg jya_normalized kotijya_normalized R_kpc z_kpc',
        series,
    )
    print('halved step past 250 Myr')
    for name, m, ro, vo in [
        ('MW14_scaled', MWPotential2014, R, 236.0),
        ('McMillan17', McMillan17, 8.21, 233.1),
    ]:
        a = run3d(name, m, ro, vo, 0.05, 250)
        g = CubicSpline(a[0], a[1])
        old = next(q for q in out if q[0] == name)
        for i, d in enumerate([H, F]):
            assert abs(g(d) - old[1 + i]) < 1e-5
    print('checks passed')
