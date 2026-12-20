"""Fit a reflex rate from the saved VERA astrometry.

Fieldbook chapters 15  |  Galactic_Phase_54_Mahayugas

Read 26 positions with two coordinate uncertainties. Fit the offsets, slopes and a
shared parallax by weighted least squares, then rotate the slope covariance as
well as the slopes. Compare the main, no-parallax and shortened fits in fit.json.

Study packages: numpy pyerfa matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 fit.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Refit the 26 relative positions in Oyama et al. (2024) Table 2, cols. 3–5.
File order: date, east, east error, north, north error. Positions in mas.
https://arxiv.org/pdf/2401.02312 (p. 6)
"""

from pathlib import Path
import numpy as np
import json, erfa

base = Path(__file__).resolve().parent
t, ra, sra, dec, sdec = np.asarray(json.loads((base / 'vera.json').read_text())).T
assert len(t) == 26 and np.all(np.diff(t) > 0)
a, b = np.radians([(17 + 45 / 60 + 40.035490 / 3600) * 15, -29 - 28.21368 / 3600])
e = np.array([-np.sin(a), np.cos(a), 0.0])
n = np.array([-np.sin(b) * np.cos(a), -np.sin(b) * np.sin(a), np.cos(b)])
p = erfa.epv00(2451545.0, (t - 2000.0) * 365.25)[1]['p']
# RA and Dec offsets of the background source minus Sgr A*. Hence positive Earth projection.
pe, pn = p @ e, p @ n
l, g = erfa.icrs2g(a, b)
# tangents of the Galactic coordinate system at Sgr A* in ICRS
el = erfa.s2c(*erfa.g2icrs(l + np.pi / 2, 0.0))
ng = erfa.s2c(*erfa.g2icrs(l, g + np.pi / 2))
R = np.array([el, ng]) @ np.stack([e, n], axis=1)
assert np.allclose(R @ R.T, np.eye(2))


def fit(sl=slice(None), parallax=True):
    """Fit two positions and two proper motions, optionally sharing one parallax. Return
    rotated rates and formal uncertainties."""
    one = np.ones_like(t)
    zero = one * 0
    A = np.vstack(
        [
            np.array([one, zero, t - 2018, zero, pe]).T[sl],
            np.array([zero, one, zero, t - 2018, pn]).T[sl],
        ]
    )
    if not parallax:
        A = A[:, :4]
    y = np.r_[ra[sl], dec[sl]]
    err = np.r_[sra[sl], sdec[sl]]
    # Dividing each observation and its matching row by the uncertainty gives an inverse-
    # variance weighted squared error.
    x = A / err[:, None]
    coef = np.linalg.lstsq(x, y / err, rcond=None)[0]
    C = np.linalg.inv(x.T @ x)
    vel = R @ coef[2:4]
    # Transform the full covariance including its off-diagonal entry. Rotating the error
    # bars as a vector would lose correlations.
    c = R @ C[2:4, 2:4] @ R.T
    return dict(
        reflex_longitude=vel[0],
        sigma_l=np.sqrt(c[0, 0]),
        reflex_latitude=vel[1],
        sigma_b=np.sqrt(c[1, 1]),
        position2018=(R @ coef[:2]).tolist(),
        parallax=coef[4] if parallax else 0.0,
        slopes_equatorial=coef[2:4].tolist(),
        reduced_chi2=np.sum(((y - A @ coef) / err) ** 2) / (len(y) - len(coef)),
    )


if __name__ == '__main__':
    tests = dict(main=fit(), no_parallax=fit(parallax=False), last20=fit(slice(6, None)))
    print(tests)
    (base / 'fit.json').write_text(json.dumps(tests, indent=2))
