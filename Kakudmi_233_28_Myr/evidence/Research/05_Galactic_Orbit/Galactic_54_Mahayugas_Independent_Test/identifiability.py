"""Test how easily a selected orbit endpoint can be fitted.

Fieldbook chapters 15  |  Galactic_54_Mahayugas_Independent_Test

Adjust the circular-speed curve until one angular constraint vanishes. Evaluate
the other constraint with that same adjustment. fit_to_arbitrary_endpoints.csv
distinguishes parameter fitting from a prediction using a fixed force law.

Study packages: numpy scipy galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 identifiability.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Fit constraints only after calculating the independent baseline. Diagnostic only."""

from recurrence import *
from scipy.optimize import brentq


def cross(q):
    """Return a spline for the unwrapped planar azimuth at a constant speed offset q."""
    t, a, *_ = planar(q, T=235.0)
    return CubicSpline(t, a)


out = []
for tau in np.linspace(0, L, 5):

    def sweep(q, d):
        """Measure angular travel over duration d from the current trial start, with the
        specified curve adjustment."""
        f = cross(q)
        return f(tau + d) - f(tau)

    for criterion, d, tgt, br in [('half', H, 180, (3, 5)), ('full', F, 360, (-2, 1))]:
        # Force only the selected endpoint. The other predicted angle is a check on the
        # fitted parameter.
        shift = brentq(lambda q: sweep(q, d) - tgt, *br, xtol=0.0000001)
        f = cross(shift)
        half = f(tau + H) - f(tau)
        full = f(tau + F) - f(tau)
        assert abs((half if criterion == 'half' else full) - tgt) < 2.0e-6
        out.append([tau * 1e6, criterion, shift, half, full])
        print(*out[-1], flush=True)
save(
    'fit_to_arbitrary_endpoints.csv',
    'lookback_years forced_constraint shift_kms deg27 deg54',
    out,
)
# Separate fixed mean period from a geometric half turn.
t, a, *_ = planar(-0.0866753, T=235.0)
e = test('mean54_check', planar(-0.0866753, T=400))
assert e[7] > 169 and e[8] < 172 and e[9] > 361
