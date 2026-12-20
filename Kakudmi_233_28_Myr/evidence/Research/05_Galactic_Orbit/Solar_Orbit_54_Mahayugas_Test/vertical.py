"""Explore an added vertical force as a sensitivity test.

Fieldbook chapters 15  |  Solar_Orbit_54_Mahayugas_Test

Combine the tabulated radial field with sampled vertical forces. Compare the
planar control against Cepheid.json before changing height and vertical speed.
vertical.json describes an illustrative hybrid field.

Study packages: numpy scipy matplotlib galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 vertical.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Controlled 3D extension of the Cepheid rotation curve.
Phi = Phi_empirical(R) + f*(Phi_Bovy(R,z) - Phi_Bovy(R,0)).
f=0 with w=z=0 recovers the planar case. f=1 retains the template vertical force.
"""

from rotation import curve, bins, omega, mu0, here, K, R0, M, target
from galpy.potential import MWPotential2014 as p, evaluateRforces, evaluatezforces
from scipy.interpolate import RectBivariateSpline
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np, json


def grid():
    """Construct interpolators for the vertical force and the radial correction away from
    the midplane."""
    r = np.linspace(7, 11, 161)
    z = np.linspace(-0.4, 0.4, 161)
    Q, H = np.meshgrid(r, z, indexing='ij')
    R = Q.ravel() / 8
    Z = H.ravel() / 8
    fr = lambda zz: evaluateRforces(p, R, zz, use_physical=False)
    # Remove the template’s midplane term before adding its height dependence. Otherwise
    # the radial gravity would be counted twice.
    radial = (fr(Z) - fr(Z * 0)) * (220 / K) ** 2 / 8
    vertical = evaluatezforces(p, R, Z, use_physical=False) * (220 / K) ** 2 / 8
    return [RectBivariateSpline(r, z, f.reshape(Q.shape)) for f in (radial, vertical)]


fr, fz = grid()


def hybrid(f=1.0, w=7.25, z=0.0208, r=R0, mu=mu0, vr=-11.1, dur=3000.0):
    """Combine the empirical radial force with a scaled off-plane term and measure the
    periods in Myr."""
    L = r * r * omega(mu)

    def rhs(t, y):
        """Return derivatives in state-vector order. The angular component follows the
        tangential speed divided by radius."""
        R, V, Z, W, az = y
        return [
            V,
            L**2 / R**3 - (curve(R) / K) ** 2 / R + f * fr.ev(R, Z),
            W,
            f * fz.ev(R, Z),
            L / R**2,
        ]

    def onward(t, y):
        """Detect the first time accumulated azimuth reaches two pi radians."""
        return y[4] - 2 * np.pi

    tt = np.arange(0, dur + 1, 1.0)
    o = solve_ivp(
        rhs,
        [0, dur],
        [r, vr / K, z, w / K, 0],
        events=onward,
        t_eval=tt,
        method='DOP853',
        max_step=2.0,
        rtol=5e-11,
        atol=5e-13,
        dense_output=True,
    )
    assert (
        o.success and np.max(abs(o.y[2])) < 0.39 and o.y[0].min() > 7 and o.y[0].max() < 11
    )

    def period(m):
        """Determine the characteristic period for the specified hybrid model variant."""
        return 2 * np.pi / np.polyfit(tt[:m], o.y[4, :m], 1)[0]

    return dict(
        mean_myr=period(len(tt)),
        next_myr=o.t_events[0][0],
        halfspan_mean_myr=period(len(tt) // 2 + 1),
        mean_M=period(len(tt)) / M,
        zmax_kpc=np.max(abs(o.y[2])),
        phi_at_target_deg=float(np.degrees(o.sol(target)[4])),
    )


if __name__ == '__main__':
    results = {}
    for tag, args in [
        ('planar', dict(w=0, z=0)),
        ('3D', {}),
        ('weak', dict(f=0.75)),
        ('strong', dict(f=1.25)),
        ('larger_W', dict(w=9.02)),
        ('vera_only', dict(mu=6.365997879485596)),
        ('source_velocity', dict(mu=mu0 * 250.2 / (R0 * K * omega(mu0)), w=7.9, z=0.025)),
    ]:
        results[tag] = hybrid(**args)
        print(tag, results[tag], flush=True)
    assert (
        abs(
            results['planar']['next_myr']
            - json.loads((here / 'Cepheid.json').read_text())['nominal']['next_myr']
        )
        < 0.001
    )
    (here / 'vertical.json').write_text(json.dumps(results, indent=2))
