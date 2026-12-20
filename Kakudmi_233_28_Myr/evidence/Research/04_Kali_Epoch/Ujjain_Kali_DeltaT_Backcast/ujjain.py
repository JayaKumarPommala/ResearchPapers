"""Convert the fitted duration to Ujjain mean solar time.

Fieldbook chapters 07, 08  |  Ujjain_Kali_DeltaT_Backcast

Read the reference epoch from EMB.txt and the selected durations from ranks.csv.
Treat TDB as approximately TT, subtract ΔT, then add the east longitude offset.
times.csv gives alternatives. The displayed second marks arithmetic precision
only.

Uses the Python standard library.
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 ujjain.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Standard library only. Reads the clock and fit results, never a target calendar date."""

import csv
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 37
P = Path(__file__).resolve().parent
ref = D((P / 'EMB.txt').read_text().split('$$SOE')[1].strip().split(',')[0])
offset = (75 * 3600 + 46 * 60 + 3) / D(15)
day = D(86400)


def julian(jd):
    """Convert a Julian date to a proleptic Julian date triple and check the round trip
    with a different formula."""
    j = int(jd + D('.5'))
    c = j + 32082
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    k = (5 * e + 2) // 153
    Y = d - 4800 + k // 10
    M = k + 3 - 12 * (k // 10)
    dom = e - (153 * k + 2) // 5 + 1
    # Independent reverse conversion (Meeus, Julian branch).
    y, m = (Y - 1, M + 12) if M <= 2 else (Y, M)
    assert int(D('365.25') * (y + 4716)) + int(D('30.6001') * (m + 1)) + dom - 1524 == j
    return Y, M, dom


def stamp(jd):
    """Round to whole clock seconds before splitting the date to handle carries through
    midnight."""
    seconds = int(((jd + D('0.5')) * day).to_integral_value())
    days, rem = divmod(seconds, 86400)
    y, m, d = julian(D(days))
    return f"{d:02}/{m:02}/{1-y} BCE {rem//3600:02}:{(rem//60)%60:02}:{rem%60:02}"


models = [
    ('NASA polynomial extrapolated', -20, '32', 1820),
    ('Stephenson et al 2016 extrapolated', -320, '32.5', 1825),
    ('Morrison et al 2021 trend extrapolated', -10, '31.4', 1825),
]
with open(P / 'ranks.csv') as src, open(P / 'times.csv', 'w', newline='') as dest:
    w = csv.writer(dest)
    w.writerow(
        [
            'fit',
            'model',
            'lookback_days',
            'JD_TDB_approx_TT',
            'Julian_TT',
            'decimal_year',
            'delta_T_s',
            'UT1_Julian',
            'Ujjain_mean_solar_Julian',
            'Huber_sigma_seconds',
        ]
    )
    for row in csv.DictReader(src):
        if row['model'] not in ('Horizons9', 'Mean9') or row['rank'] != '1':
            continue
        elapsed = D(row['lookback_days'])
        jd = ref - elapsed
        Y, M, dom = julian(jd)
        y = Y + (M - D('.5')) / 12
        N = -500 - y
        sigma = D('365.25') * N * ((N * D('0.058') / 3) * (1 + N / 2500)).sqrt() / 1000
        for title, c, a, b in models:
            dt = c + D(a) * ((y - b) / 100) ** 2
            # Delta T means TT minus UT1. Convert seconds to days before subtraction and
            # add the eastward longitude contribution only once.
            ut = jd - dt / day
            local = ut + offset / day
            assert abs(local - (jd + (offset - dt) / day)) < D('1e-25')
            w.writerow(
                [
                    row['model'],
                    title,
                    elapsed,
                    jd,
                    stamp(jd),
                    y,
                    dt,
                    stamp(ut),
                    stamp(local),
                    round(sigma, 1),
                ]
            )
