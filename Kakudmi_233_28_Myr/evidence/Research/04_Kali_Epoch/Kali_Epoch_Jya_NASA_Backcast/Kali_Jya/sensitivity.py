"""Measure the effect of fixing the zodiac origin.

Fieldbook chapters 07, 10  |  Kali_Jya

Use the stored Earth elements to reconstruct the orbital direction and radius.
Repeat the search at three imposed longitudes for two argument counts. Read
origins.csv to compare the RMS and corrected Earth proxy without confusing the
imposed zero with a fitted parameter.

Study packages: numpy pyerfa
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 sensitivity.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

from inverse import *
from jya import calc

test = elements('Earth')
u = np.radians(test[4] + test[8])
# Project the in-plane direction into the ecliptic, compressing its transverse component
# by cos(inclination), then restore the node.
lon = (
    test[3] + np.degrees(np.arctan2(np.sin(u) * np.cos(np.radians(test[2])), np.cos(u)))
) % 360
print('Horizons geometric Earth ecliptic longitude today (J2000 degrees)', lon)
print(
    'Earth distance in AU today',
    test[9] * (1 - test[0] ** 2) / (1 + test[0] * np.cos(np.radians(test[8]))),
)
with open(P / 'origins.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(
        [
            'fixed_origin_deg',
            'phases',
            'rank',
            'years_before_reference',
            'days_before_reference',
            'rms_deg',
            'corrected_earth_proxy_J2000_deg',
        ]
    )
    for zero in [20.0, 22.0, 24.0]:
        for n in [7, 9]:
            for k, (e, t, h) in enumerate(shortlist(search(obs, range(n), zero))[:2]):
                earth = (calc((obs - rate * t - h) % 360, True)[-1] + h) % 360
                w.writerow([zero, n, k + 1, t / 365.25, t, e, earth])
                print(zero, n, k + 1, t / 365.25, t, e, earth, flush=True)
