"""Integrate the adopted rotation curve and sample its uncertainties.

Fieldbook chapters 15  |  Solar_Orbit_54_Mahayugas_Test

Interpolate circular speed with radius. Store radial and angular observables for
the nominal trajectory and vary the input parameters for the ensemble.
Cepheid.json distinguishes uncertainty within the model from differences between
force laws.

Study packages: numpy scipy matplotlib galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 rotation.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Independent planar force reconstruction from Feng et al. Table 1, no fitted period."""

from integrate import K, R0, mu0, M, target, omega, here, Tpast
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
import numpy as np, json

bins = np.array(
    [
        [6.58, 242.92, 1.25],
        [7.49, 239.31, 1.33],
        [8.48, 236.54, 0.86],
        [9.50, 232.36, 1.32],
        [10.52, 229.97, 1.13],
        [11.42, 233.57, 1.39],
        [12.50, 233.38, 1.30],
        [13.50, 237.05, 1.53],
        [14.46, 237.11, 1.31],
        [15.21, 237.0, 2.22],
        [15.88, 231.03, 1.95],
        [17.58, 224.03, 1.91],
    ]
)
x, v, sv = bins.T
curve = PchipInterpolator(x, v, extrapolate=False)


def orbit(fn=curve, r=R0, mu=mu0, vr=-11.1):
    """Integrate a radial force law and measure first-turn and radial-cycle mean periods
    separately."""
    L = r * r * omega(mu)

    def deriv(t, z):
        """Compute radial acceleration and angular speed from the trial force law and
        conserved angular momentum."""
        a, b, _ = z
        return [b, L**2 / a**3 - (fn(a) / K) ** 2 / a, L / a**2]

    def peri(t, z):
        """Detect a zero in radial velocity. Event direction distinguishes the two
        turning points."""
        return z[1]

    def turn(t, z):
        """Detect the first time accumulated azimuth reaches two pi radians."""
        return z[2] - 2 * np.pi

    peri.direction = 1

    def run(t):
        """Integrate the nominal system over the requested duration, retaining the event
        information."""
        y = solve_ivp(
            deriv,
            (0.0, t),
            [r, vr / K, 0.0],
            events=[peri, turn],
            method='DOP853',
            dense_output=True,
            rtol=2e-12,
            atol=1e-13,
            max_step=1.0,
        )
        assert y.success
        return y

    y = run(500)
    p = y.t_events[0]
    ph = y.y_events[0][:, 2]
    T = 2 * np.pi * (p[1] - p[0]) / (ph[1] - ph[0])
    ap = brentq(lambda t: y.sol(t)[1], p[0] + 0.01, p[1] - 0.01)
    rr = y.sol([p[0], ap])[0]
    nxt = y.t_events[1][0]
    return dict(
        vc=float(fn(r)),
        next_myr=nxt,
        mean_myr=T,
        mean_M=T / M,
        next_M=nxt / M,
        radial_myr=p[1] - p[0],
        peri=p[0],
        apo=ap,
        Rmin=rr[0],
        Rmax=rr[1],
        instantaneous_equivalents_myr=(2 * np.pi * rr**2 / L).tolist(),
        first_turn_R=y.sol(nxt)[0],
        phi_at_target_deg=np.degrees(y.sol(target)[2]),
        R_at_target=y.sol(target)[0],
        past_arcsec=-np.degrees(run(-Tpast).y[2, -1]) * 3600,
        angular_speed_span_mas_yr=(L / (rr**2) * 0.001 * 180 / np.pi * 3600).tolist(),
        trace=y.sol(np.arange(321)).T.tolist(),
    )


def ensemble(n, step, uncertain=True):
    """Advance multiple sampled states with a shared step and return paired mean and
    first-turn periods."""
    rng = np.random.default_rng(540216)
    # Independent perturbations of the tabulated speeds and initial state. No joint covariance assumed available.
    r0 = rng.normal(R0, 0.0086, n) if uncertain else np.full(n, R0)
    mu = rng.normal(mu0, 0.005, n) if uncertain else np.full(n, mu0)
    v0 = rng.normal(-11.1, 1.25, n) if uncertain else np.full(n, -11.1)
    vel = (
        rng.normal(v[:, None], sv[:, None], size=(len(x), n))
        if uncertain
        else np.tile(v[:, None], (1, n))
    )
    coef = PchipInterpolator(x, vel).c
    idx = np.arange(n)
    L = r0**2 * omega(mu)

    def acc(R):
        """Evaluate the interval-specific cubic speed curves and return radial
        acceleration for every sampled state."""
        j = np.searchsorted(x, R) - 1
        assert j.min() >= 0 and j.max() < len(x) - 1
        a, b, c, d = coef[:, j, idx]
        u = R - x[j]
        s = ((a * u + b) * u + c) * u + d
        return L * L / R**3 - (s / K) ** 2 / R

    r = r0.copy()
    dr = v0 / K
    phi = np.zeros(n)
    A = acc(r)
    per = np.zeros((2, n))
    pang = per.copy()
    cnt = np.zeros(n, dtype=int)
    turn = np.zeros(n)
    for i in range(int(385 / step)):
        # Use the previous acceleration for the position step, then the mean of the old
        # and new accelerations for the velocity update.
        r1 = r + dr * step + 0.5 * A * step**2
        A1 = acc(r1)
        dr1 = dr + 0.5 * (A + A1) * step
        phi1 = phi + 0.5 * L * (1 / r**2 + 1 / r1**2) * step
        ix = idx[(dr < 0) & (dr1 >= 0) & (cnt < 2)]
        if len(ix):
            f = -dr[ix] / (dr1[ix] - dr[ix])
            per[cnt[ix], ix] = (i + f) * step
            pang[cnt[ix], ix] = phi[ix] + f * (phi1[ix] - phi[ix])
            cnt[ix] += 1
        j = (phi < 2 * np.pi) & (phi1 >= 2 * np.pi)
        turn[j] = (i + (2 * np.pi - phi[j]) / (phi1[j] - phi[j])) * step
        r, dr, phi, A = r1, dr1, phi1, A1
        if np.all(cnt == 2) and np.all(turn > 0):
            break
    assert np.all(cnt == 2) and np.all(turn > 0)
    T = 2 * np.pi * (per[1] - per[0]) / (pang[1] - pang[0])
    return np.stack([T, turn])


if __name__ == '__main__':
    base = orbit()
    print({k: v for k, v in base.items() if k != 'trace'}, flush=True)
    verify = ensemble(1, 0.025, False).ravel()
    assert max(abs(verify - [base['mean_myr'], base['next_myr']])) < 0.001
    samp = ensemble(4096, 0.05)
    out = {
        'nominal': base,
        'check_verlet': verify.tolist(),
        'sample_n': len(samp[0]),
        'percentiles': [2.5, 16, 50, 84, 97.5],
        'sample_stats_mean_then_next_myr': np.percentile(
            samp, [2.5, 16, 50, 84, 97.5], axis=1
        ).T.tolist(),
    }
    for key, fn in [
        ('linear_interpolation', lambda r: np.interp(r, x, v)),
        ('flat_233', lambda r: 233.0),
        ('Poder', lambda r: 233 + 0.4 * (r - R0)),
        ('flat_236.8', lambda r: 236.8),
        ('flat_238.49', lambda r: 238.49),
    ]:
        res = orbit(fn)
        del res['trace']
        out[key] = res
    for key in ['mean_myr', 'next_myr']:
        out[key + '_required_uniform_shift_kms'] = float(
            brentq(lambda dv: orbit(lambda r: curve(r) + dv)[key] - target, -5.0, 4.0)
        )
    print(out['sample_stats_mean_then_next_myr'])
    print(
        out['mean_myr_required_uniform_shift_kms'],
        out['next_myr_required_uniform_shift_kms'],
    )
    (here / 'Cepheid.json').write_text(json.dumps(out, indent=2, allow_nan=False))
