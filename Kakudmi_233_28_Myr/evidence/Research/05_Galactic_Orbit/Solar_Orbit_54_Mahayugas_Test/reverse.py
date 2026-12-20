"""Solve for the lookback to a given Galactic angle.

Fieldbook chapters 15  |  Solar_Orbit_54_Mahayugas_Test

Read Cepheid.json and the named potential runs. Invert the monotone swept angle
with a bracketed root. The recovered duration in reverse.json is conditional on
the angle and on the adopted velocity field.

Study packages: numpy scipy matplotlib galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 reverse.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Backwards crossings, no historical reference epoch. Check the three-dimensional models."""

from rotation import K, omega, mu0, R0, curve, M, here, Tpast
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import json, numpy as np

L = R0**2 * omega(mu0)


def rhs(t, y):
    """Return derivatives in state-vector order. The angular component follows the
    tangential speed divided by radius."""
    R, V, a = y
    return [V, L**2 / R**3 - (curve(R) / K) ** 2 / R, L / R**2]


o = solve_ivp(
    rhs,
    [0, -350],
    [R0, -11.1 / K, 0.0],
    method='DOP853',
    rtol=1e-12,
    atol=1e-14,
    max_step=0.5,
    dense_output=True,
)
assert o.success


# Subtract the target from the continuous phase and bracket the crossing. The
# interpolation variable is time, not radius.
def time_at(arc):
    """Solve for the time at which integrated angular travel reaches the requested arc."""
    return brentq(lambda t: -o.sol(-t)[2] - arc, 0.0, 350.0, xtol=1e-15)


prev = time_at(2 * np.pi)
t28 = time_at(np.deg2rad(28.4877 / 3600))
out = dict(
    previous_turn_myr=prev,
    previous_turn_R=o.sol(-prev)[0],
    previous_5127_786_SS_years_angle=-np.degrees(o.sol(-Tpast)[2]) * 3600,
    time_for_assumed_28_4877_Julian_years=t28 * 1.0e6,
    time_for_assumed_28_4877_SS_years=t28 * 4320000 / M,
)
a = json.loads((here / 'Cepheid.json').read_text())
assert abs(a['nominal']['past_arcsec'] - out['previous_5127_786_SS_years_angle']) < 1e-6
for p in ('MWPotential2014', 'McMillan17', 'Cautun20', 'Irrgang13I'):
    v = json.loads((here / (p + '.json')).read_text())
    n = v['native']
    assert abs(n['next_myr'] - v['finer_next_myr']) < 0.0001
    assert n['angular_momentum_drift'] < 1e-7 and n['energy_range_over_vunit2'] < 1e-7
    assert abs(n['past_arcsec'] - out['previous_5127_786_SS_years_angle']) < 0.0001
print(out)
(here / 'reverse.json').write_text(json.dumps(out, indent=2))
