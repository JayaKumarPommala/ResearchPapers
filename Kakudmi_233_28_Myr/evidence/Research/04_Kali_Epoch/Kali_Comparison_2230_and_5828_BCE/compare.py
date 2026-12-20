"""Rank conjunctions in two candidate years and a wider search.

Fieldbook chapters 07, 08, 09  |  Kali_Comparison_2230_and_5828_BCE

Read inputs.json. Solve the Moon–Sun condition with an integer winding count, then
minimize the largest absolute signed residual. The relaxed case also tests changes
of branch and ties. Look at events.csv for every candidate before comparing the
winners in results.json.

Study packages: numpy skyfield
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 compare.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Test two complete BCE years against classical Kali mean phases."""

from pathlib import Path
import json, itertools, math, csv
import numpy as np
from skyfield.timelib import julian_day, calendar_date

root = Path(__file__).resolve().parent
data = json.loads((root / 'inputs.json').read_text())
T = data['jdtt']
labels = list(data['phases'])
u = np.array(list(data['phases'].values()))


def wrap(x):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (x + 180) % 360 - 180


def start(y, cut):
    """Convert January 1 to a midnight Julian date using the supplied calendar switch."""
    return julian_day(y, 1, 1, cut) - 0.5


def stamp(d, cut):
    """Render the epoch in the specified calendar. The half-day adjustment moves the day
    boundary to midnight."""
    y, m, day = calendar_date(int(np.floor(T - d + 0.5)), cut)
    return f'{1-y} BCE {m:02d}-{day:02d}'


def zeros(a, b, lo, hi):
    """Solve a − b·d = 360k on the closed interval. A constant relative phase adds no
    isolated crossings."""
    if b == 0:
        return np.array([])
    s, t = sorted([(lo * b - a) / 360, (hi * b - a) / 360])
    return (a + 360 * np.arange(np.ceil(s), np.floor(t) + 1)) / b


def relaxed(a, v, lo, hi, n):
    # At each zero, cusp and crossing of the wrapped absolute errors, or an endpoint.
    """Minimize the largest absolute phase error without requiring exact Sun–Moon
    coincidence."""
    candidates = [[lo, hi]]
    for i in range(n):
        for sign in [0, 180]:
            candidates.append(zeros(a[i] - sign, v[i], lo, hi))
        for j in range(i):
            for s in (-1, 1):
                candidates.append(zeros(a[i] + s * a[j], v[i] + s * v[j], lo, hi))
    d = np.unique(np.concatenate(candidates))
    d[d <= lo] = lo + 1.0e-8
    e = np.abs(wrap(a[:n] - d[:, None] * v[:n])).max(axis=1)
    return d[e.argmin()], e.min()


def solve(model, complement=False):
    """Construct the model’s signed rates and target offsets, optionally reversing the
    convention of the node."""
    w = np.array(model['rev']) * 360.0 / model['days']
    target = np.array([sum(d / 60**j for j, d in enumerate(s)) for s in model['table']])
    if complement:
        target[-1] = 360 - target[-1]
    a = u - u[0] - target
    v = w - w[0]

    def record(d, cut):
        """Return the candidate date and the signed errors relative to the Sun in
        degrees."""
        rel = (u - u[0] - v * d) % 360
        err = wrap(a - v * d)
        return dict(
            date_tt=stamp(d, cut),
            days_back=d,
            years_back=d / 365.25,
            max_7=float(np.max(abs(err[:7]))),
            max_10=float(np.max(abs(err))),
            relative_deg=dict(zip(labels, rel)),
            signed_errors_deg=dict(zip(labels, err)),
        )

    def window(lo, hi, cut, full=False):
        """Enumerate exact lunations in a bounded time window and rank the seven- and
        ten-argument sets separately."""
        # The second element is the Moon relative to the Sun. Each root corresponds to a
        # distinct full winding.
        ds = np.sort(zeros(a[1], v[1], lo, hi))
        ds = ds[(ds > lo) & (ds <= hi)]
        err = abs(wrap(a - ds[:, None] * v))
        assert np.max(err[:, 1]) < 1.0e-6
        row = dict(count=len(ds))
        if not full:
            row['events'] = [record(d, cut) for d in ds]
        for n in (7, 10):
            k = np.max(err[:, :n], axis=1).argmin()
            r = record(ds[k], cut)
            if not full:
                r['years_from_original_fit'] = (ref - ds[k]) / 365.25
                d, score = relaxed(a, v, lo, hi, n)
                z = record(d, cut)
                assert score <= r['max_' + str(n)] + 1.0e-6
                row[f'relaxed_{n}'] = z
            row[f'strict_{n}'] = r
        return row

    cut = 2299161
    ref = window(0.0, 6000 * 365.25, cut, True)['strict_7']['days_back']
    res = {
        'targets_deg': dict(zip(labels, target)),
        'eight_millennia': window(0.0, 8000 * 365.25, cut, True),
    }
    for calendar, cut in [('Julian', 2299161), ('Gregorian', None)]:
        res[calendar] = {}
        for bce in [2230, 5828]:
            y = 1 - bce
            lo, hi = T - start(y + 1, cut), T - start(y, cut)
            assert 365 <= hi - lo <= 366
            res[calendar][str(bce)] = window(lo, hi, cut)
    return res


out = {n: solve(m) for n, m in data['models'].items()}
out['Bhaskara_westward'] = solve(data['models']['Bhaskara'], True)
for name, x in out.items():
    print(
        name,
        '8000y',
        [
            (
                x['eight_millennia'][f'strict_{n}']['years_back'],
                x['eight_millennia'][f'strict_{n}'][f'max_{n}'],
            )
            for n in [7, 10]
        ],
    )
    for cal in ['Julian', 'Gregorian']:
        for yr, q in x[cal].items():
            print(
                cal,
                yr,
                q['count'],
                [
                    (m, n, z['date_tt'], round(z[f'max_{n}'], 4))
                    for m in ['strict', 'relaxed']
                    for n in (7, 10)
                    for z in [q[f'{m}_{n}']]
                ],
            )
            if cal == 'Julian':
                t = q['strict_7']
                print(
                    t['years_back'],
                    t['years_from_original_fit'],
                    {k: round(v, 3) for k, v in t['signed_errors_deg'].items()},
                )
assert (
    abs(out['Surya']['eight_millennia']['strict_7']['days_back'] - 1872925.1960552244)
    < 1e-6
)
(root / 'results.json').write_text(json.dumps(out, indent=2))
with (root / 'events.csv').open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(
        ['calendar', 'model', 'date_TT', 'days_back', 'max_abs_seven', 'max_abs_ten']
        + [n + '_error_deg' for n in labels]
    )
    for cal in ['Julian', 'Gregorian']:
        for name, x in out.items():
            for yr, q in x[cal].items():
                for r in reversed(q['events']):
                    writer.writerow(
                        [
                            cal,
                            name,
                            r['date_tt'],
                            r['days_back'],
                            r['max_7'],
                            r['max_10'],
                            *r['signed_errors_deg'].values(),
                        ]
                    )
