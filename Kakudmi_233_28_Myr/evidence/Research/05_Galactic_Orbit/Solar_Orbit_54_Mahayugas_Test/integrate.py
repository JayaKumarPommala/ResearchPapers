"""Integrate several named Galactic potentials in their native scales.

Fieldbook chapters 15  |  Solar_Orbit_54_Mahayugas_Test

With no arguments the program evaluates four models. To run one case, append
MWPotential2014. Convert lengths and velocities once, unwrap azimuth, and compare
the mean trend with the first turn. Model JSON files preserve the adopted scalings
and sensitivity tests.

Study packages: numpy scipy matplotlib galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 integrate.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
3D Galactocentric orbit tests, including independent native potentials and labelled rescalings.
"""

import os

os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, json, time
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from astropy import units as u
from galpy.potential import mwpotentials as mw, vcirc
from galpy.util.conversion import get_physical
from galpy.orbit import Orbit

here = Path(__file__).resolve().parent
K = (1 * u.kpc / (u.km / u.s)).to_value(u.Myr)
mu0 = 6.391
R0 = 8.2759


def omega(mu):
    """Convert milliarcseconds per Julian year to radians per million Julian years."""
    return np.deg2rad(mu / 3600000) * 1.0e6  # rad / Myr


V0 = K * R0 * omega(mu0)
# Solely for comparison AFTER computing an orbit
M = 1577917828 / (365.25 * 1.0e6)
target = 54 * M
Tpast = 5127.786 * M / 4320000


def slope(t, phi):
    # Period from a linear fit to unwrapped azimuth, suppressing endpoint phase dependence
    """Estimate the mean period from a least-squares slope of unwrapped radians against
    time in Myr."""
    dt = t - t.mean()
    return 2 * np.pi * np.sum(dt * dt) / np.sum(dt * (phi - phi.mean()))


def calc(
    p,
    vc=None,
    mu=mu0,
    r=R0,
    vr=-11.1,
    w=7.25,
    z=0.0208,
    span=6000,
    step=1,
    method='dop853_c',
    back=False,
    detail=False,
):
    """Scale the potential, integrate the orbit and return period estimates, extrema and
    momentum drift."""
    units = get_physical(p)
    ro = units['ro']
    vo = units['vo']
    native = vo * vcirc(p, r / ro, use_physical=False)
    v = vo * (vc / native if vc is not None else 1.0)
    vt = K * r * omega(mu)
    tu = K * ro / v
    t = np.linspace(0.0, span, int(span / step) + 1)
    grid = t / tu * (-1 if back else 1)
    o = Orbit([r / ro, vr / v, vt / v, z / ro, w / v, 0.0])
    o.integrate(grid, p, method=method, progressbar=False)
    track = o.getOrbit()
    # Recover cumulative revolutions before fitting the trend. A regression on angles
    # wrapped at 360° would discard full turns.
    phi = np.unwrap(track[:, 5]) * (-1 if back else 1)
    assert (np.diff(phi) > 0).all() and np.max(np.diff(phi)) < 0.1
    R = track[:, 0] * ro
    radial = track[:, 1] * v
    zz = track[:, 3] * ro
    time_from_phase = CubicSpline(phi, t)
    crossing = time_from_phase(np.arange(1, int(phi[-1] / (2 * np.pi)) + 1) * 2 * np.pi)
    periods = np.diff(np.r_[0.0, crossing])
    avg = slope(t, phi)
    out = dict(
        vc_kms=vc if vc is not None else native,
        vt_kms=vt,
        mean_myr=avg,
        next_myr=periods[0],
        min_turn=periods.min(),
        max_turn=periods.max(),
        n_complete=len(periods),
        avg_direct=crossing[-1] / len(crossing),
        half_fit=slope(t[: len(t) // 2 + 1], phi[: len(t) // 2 + 1]),
        Rmin=R.min(),
        Rmax=R.max(),
        zmax=abs(zz).max(),
        angular_momentum_drift=max(abs(R * track[:, 2] * v / (r * vt) - 1)),
    )
    if detail:
        # Separate integration at short intervals for the earlier duration-only check
        tt = np.linspace(0.0, -Tpast / tu, 6)
        short = Orbit([r / ro, vr / v, vt / v, z / ro, w / v, 0.0])
        short.integrate(tt, p, method='dop853_c', progressbar=False)
        past = -np.unwrap(short.getOrbit()[:, 5])[-1]
        ee = o.E(grid[np.linspace(0, len(t) - 1, 9, dtype=int)], pot=p, use_physical=False)
        ip = CubicSpline(t, np.column_stack((phi, R, zz, radial)))
        aps = np.nonzero(np.diff(np.sign(radial)) != 0)[0]
        times = np.array([brentq(lambda h: ip(h)[3], t[j], t[j + 1]) for j in aps])
        phiT, RT, zT, _ = ip(target)
        f = ip(periods[0])
        out.update(
            energy_range_over_vunit2=np.ptp(ee),
            periods=periods.tolist(),
            first_turn_R=f[1],
            first_turn_z=f[2],
            Rmin=min(ip(times)[:, 1]),
            Rmax=max(ip(times)[:, 1]),
            first_peri_myr=times[0],
            first_apo_myr=times[1],
            radial_period_mean=np.mean(np.diff(times[::2])),
            M_units=avg / M,
            first_M_units=periods[0] / M,
            phi_at_target_deg=float(np.degrees(phiT)),
            R_at_target=RT,
            z_at_target=zT,
            past_arcsec=float(np.degrees(past) * 3600),
            offset_pct=(avg / target - 1) * 100,
            acceleration_1e10=(vc if vc else native) ** 2
            / r
            * 1e16
            / (1 * u.kpc).to_value(u.m),
            track_first_320_Myr=ip(np.arange(321)).tolist(),
        )
    return out


def one(name):
    """Run the selected potential and its sensitivity cases and save the results in a
    named JSON file."""
    print('Starting', name, flush=True)
    p = getattr(mw, name)
    nat = calc(p, detail=True)
    print(
        'Native',
        name,
        {
            k: round(float(nat[k]), 6)
            for k in (
                'vc_kms',
                'next_myr',
                'mean_myr',
                'half_fit',
                'Rmin',
                'Rmax',
                'phi_at_target_deg',
                'past_arcsec',
            )
        },
        flush=True,
    )
    assert nat['angular_momentum_drift'] < 1e-6
    back = calc(p, span=400, step=0.25, back=True)['next_myr']
    chk = calc(p, span=400, step=0.25, method='dop853_c')['next_myr']
    tests = {'native': nat, 'previous_myr': back, 'finer_next_myr': chk}
    for label, kwargs in [
        ('common233', dict(vc=233.0)),
        ('peculiar', dict(vc=V0 - 12.24)),
        ('VERA_only', dict(mu=6.365997879485596)),
    ]:
        tests[label] = calc(p, **kwargs)
    for key in ['mean_myr', 'next_myr']:

        def diff(vc):
            """Evaluate how far the fitted period at a trial speed is from the assumed
            target in Myr."""
            return (
                calc(p, vc=vc, span=3000 if key == 'mean_myr' else 400)['%s' % key] - target
            )

        val = brentq(diff, 220.0, 246.0, xtol=0.0002)
        tests[key + '_required_vc'] = val
        tests[key + '_after_rescale'] = calc(p, vc=val)[key]
    print(
        'Checked',
        name,
        'vc for mean',
        tests['mean_myr_required_vc'],
        'vc for next',
        tests['next_myr_required_vc'],
        flush=True,
    )
    (here / (name + '.json')).write_text(json.dumps(tests, indent=1, allow_nan=False))


if __name__ == '__main__':
    import sys

    for key in sys.argv[1:] or ['MWPotential2014', 'Irrgang13I', 'McMillan17', 'Cautun20']:
        one(key)
