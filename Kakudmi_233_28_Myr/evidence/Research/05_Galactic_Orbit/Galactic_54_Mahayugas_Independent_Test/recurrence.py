"""Infer an azimuthal period from repeated radial motion.

Fieldbook chapters 05, 15  |  Galactic_54_Mahayugas_Independent_Test

A radial maximum and the next minimum are opposite phases. Subtract the first and
third velocity zeros to recover a full radial oscillation, then scale its angular
advance to 360°. The forced shifts in recurrence.csv are sensitivity experiments.

Study packages: numpy scipy galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 recurrence.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Find the rotation per radial period, separate from endpoint or trend fitting."""

from orbit_test import *
from functools import lru_cache


@lru_cache(None)
def calc(shift):
    """Reuse the trajectory for a given curve offset and measure the angular sweep
    between matching radial extrema."""
    t, a, r, z, v, w, q = planar(shift, step=0.1, T=400)
    turns = CubicSpline(t, v).roots(extrapolate=False)
    fs = CubicSpline(t, a)
    assert len(turns) >= 3
    # Successive velocity zeros alternate between minimum and maximum radius. Skipping one
    # compares like phases.
    dr = turns[2] - turns[0]
    sweep = fs(turns[2]) - fs(turns[0])
    T = 360 * dr / sweep
    return np.array(
        [fs(H), fs(F), T, T / MY, dr, sweep, fs(L + H) - fs(L), fs(L + F) - fs(L)]
    )


if __name__ == '__main__':
    labels = [
        'base',
        'minus6',
        'plus6',
        'forced_180',
        'forced_360',
        'forced_mean54',
        'forced_mean53',
        'forced_mean55',
        'forced_180_at_window_end',
        'forced_360_at_window_end',
    ]
    shifts = [0, -6.0, 6.0] + [
        brentq(lambda s: calc(s)[j] - tgt, -6, 6, xtol=1e-6)
        for j, tgt in [
            (0, 180),
            (1, 360),
            (2, F),
            (2, 53 * MY),
            (2, 55 * MY),
            (6, 180),
            (7, 360),
        ]
    ]
    out = []
    for tag, sh in zip(labels, shifts):
        row = [tag, sh, *calc(sh)]
        out.append(row)
        print(tag, ' '.join('%.7f' % x for x in row[1:]), flush=True)
    save(
        'recurrence.csv',
        'case shift_kms deg27 deg54 mean_azimuth_Myr mahayugas radial_Myr deg_per_radial deg27_at_432k deg54_at_432k',
        out,
    )

    # independent Cartesian propagation, using lookback time and a reflected azimuthal axis
    def field(t, vec):
        """Return the planar state derivatives for the independent radial-event check."""
        x, y, dx, dy = vec
        r = np.hypot(x, y)
        mu = -((K * np.interp(r, rr, vv) / r) ** 2)
        return dx, dy, mu * x, mu * y

    def apo(t, vec):
        """Detect a zero in radial velocity. Event direction distinguishes the two
        turning points."""
        x, y, dx, dy = vec
        return x * dx + y * dy

    apo.direction = -1
    sol = solve_ivp(
        field,
        [0, 400],
        [R, 0, U * K, VP * K],
        method='DOP853',
        events=apo,
        dense_output=True,
        rtol=1e-12,
        atol=1e-14,
        max_step=0.25,
    )
    t0, t1 = sol.t_events[0][:2]

    def ang(t):
        """Read the interpolated angle at time t with the study’s unit conversion."""
        x, y = sol.sol(t)[:2]
        return np.rad2deg(np.arctan2(y, x)) % 360

    ctrl = [ang(H), ang(F) + 360, 360 * (t1 - t0) / ((ang(t1) - ang(t0)) % 360)]
    print('Cartesian comparison', ctrl, 'differences', ctrl - calc(0)[:3])
    assert max(abs(ctrl - calc(0)[:3])) < 0.00005
    print(
        'Uniform rate in mas/y',
        1296 / F,
        'measured local rate corresponds to',
        1296 / 6.391,
        'Myr at constant speed',
    )
