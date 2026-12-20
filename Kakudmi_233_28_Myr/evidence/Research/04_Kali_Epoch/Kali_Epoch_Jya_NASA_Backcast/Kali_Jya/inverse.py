"""Estimate a common origin and elapsed days from cached mean-angle proxies.

Fieldbook chapters 07, 09  |  Kali_Jya

Parse the Horizons epoch and columns first. Enumerate windings between the fastest
and slowest phases, unwrap locally, and solve the slope correction by least
squares. A free zero removes the common mean. Ranking uses RMS in degrees and
clusters solutions less than one model year apart.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 inverse.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Blind reverse SS linear phase search. No historical epoch input."""

import numpy as np, csv, math
from pathlib import Path

P = Path(__file__).resolve().parent


def wrap(x):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (x + 180) % 360 - 180


def elements(name):
    """Parse one stored element row after checking the ephemeris, epoch and reference
    frame."""
    s = (P / 'NASA' / (name + '.txt')).read_text()
    assert 'DE441' in s and 'Ecliptic of J2000.0' in s
    a = s.split('$$SOE')[1].split('$$EOE')[0].strip().split(',')
    assert float(a[0]) == 2461390.0
    return np.array([float(x) for x in a[2:14]])


names = [
    'EMB',
    'Mercury',
    'Venus',
    'Mars',
    'Jupiter',
    'Saturn',
    'Moon',
    'MoonNode',
    'MoonApogee',
]
els = np.array([elements(n) for n in names[:7]])
obs = (els[:, 3] + els[:, 4] + els[:, 7]) % 360
obs[0] = (obs[0] + 180) % 360
obs = np.r_[obs, els[-1, 3], (els[-1, 3] + els[-1, 4] + 180) % 360]
# End of Krita in SS I.57-58. Advance a half-mahayuga to Kali.
revs = np.array(
    [4320000, 17937060, 7022376, 2296832, 364220, 146568, 57753336, -232238, 488203],
    dtype=np.int64,
)
days = 1577917828
year = days / 4320000
rate = 360 * revs / days
target = (np.array([0.0] * 7 + [180.0, 270.0]) + (revs % 2) * 180) % 360


# One representative per winding of the fastest-slowest phase difference.
# At the crossing, unwrap with respect to the slowest. For tight solutions every
# pair separated by <90 deg at optimum remains <180 deg at this crossing.
def search(o=obs, indices=range(7), zero=None, maxyears=432000):
    """Rank candidate times using the selected phase indices. With zero=None the
    intercept is fitted together with time."""
    ix = np.array(list(indices))
    d = wrap(o[ix] - target[ix])
    w = rate[ix]
    if zero is None:
        slow = w.argmin()
        k = w.max() - w.min()
        q = (d[w.argmax()] - d[slow]) % 360
        # A fitted origin removes the common intercept. Centre rates and phases together
        # so the elapsed-time correction is identifiable.
        u = w - w.mean()
    else:
        d = wrap(d - zero)
        k = w.max()
        q = d[w.argmax()] % 360
        u = w
    den = u @ u
    end = maxyears * year
    best = []
    for start in range(-1, math.ceil(end * k / 360) + 2, 120000):
        t = (
            np.arange(start, min(start + 120000, math.ceil(end * k / 360) + 2)) * 360.0 + q
        ) / k
        if zero is None:
            b = wrap((d - d[slow]) - (w - w[slow]) * t[:, None])
            b -= b.mean(axis=1)[:, None]
        else:
            b = wrap(d - w * t[:, None])
        # Differentiate the squared norm of b − u·dt. The stationary point is the
        # projection (b·u)/(u·u) on this winding branch.
        dt = np.sum(b * u, axis=1) / den
        z = np.clip(t + dt, 0.0, end)
        a = b - (z - t)[:, None] * u
        score = np.sqrt(np.mean(a * a, axis=1))
        use = np.argsort(score)[:10]
        for i in use:
            origin = (
                zero if zero is not None else (d[slow] - w[slow] * z[i] - a[i, slow]) % 360
            )
            best.append((float(score[i]), float(z[i]), float(origin)))
    return sorted(best)


def shortlist(r):
    """Keep the best candidate from each neighbourhood of approximately one model year."""
    out = []
    for row in r:
        if all(abs(row[1] - j[1]) > year for j in out):
            out.append(row)
        if len(out) >= 10:
            break
    return out


if __name__ == '__main__':
    print(names, obs, rate, target, year)
    for n in [7, 9, 6]:
        a = shortlist(search(indices=range(n)))
        for e, t, h in a[:4]:
            print(
                n,
                round(t / 365.25, 4),
                round(t / year, 4),
                round(e, 3),
                round(h, 3),
                wrap(obs - rate * t - target - h).round(2),
            )
