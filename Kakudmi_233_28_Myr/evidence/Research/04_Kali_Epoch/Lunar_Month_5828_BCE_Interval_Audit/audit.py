"""Audit the near-integer lunar month interval exactly.

Fieldbook chapters 08  |  Lunar_Month_5828_BCE_Interval_Audit

Read inputs.json and use fractions throughout the month count. Enumerate each
year’s possible conjunction indices before scoring them. Compare
annual_winners.csv with record_returns.csv. A near-integer number of days can
occur without a planetary match.

Study packages: numpy skyfield
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 audit.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Lunation spacing under the archived modern mean phases. Only standard Python required."""

from fractions import Fraction as F
from pathlib import Path
from math import floor
import json, csv

root = Path(__file__).resolve().parent
inputs = json.loads((root / 'inputs.json').read_text(), parse_float=F)
labels = list(inputs['phases'])
u = list(inputs['phases'].values())
T = inputs['jdtt']


def jan(y):
    """Compute the Julian calendar year boundary from an astronomical year number, where
    0 denotes 1 BCE."""
    return 365 * (y + 4799) + (y + 4799) // 4 + 306 + 1 - 32083 - F(1, 2)


def rem(x):
    """Return the signed fractional distance to the nearest integer, keeping exact
    rational precision."""
    return x - round(x)


def write(f, rows):
    """Write the specified rows as a local table. The column order is part of the
    interface used by the study’s checks."""
    with (root / f).open('w', newline='') as h:
        v = csv.DictWriter(h, fieldnames=rows[0].keys())
        v.writeheader()
        v.writerows(rows)


def audit(key):
    """Enumerate the mean conjunctions for one model and compare whole-day remainders
    with the planetary score."""
    m = inputs['models'][key]
    R = m['rev']
    N = R[1] - R[0]
    P = F(m['days'], N)
    h = P * (u[1] - u[0]) / 360
    # Index increases toward older times, zero at the most recent mean conjunction.
    h = h % P

    def age(k):
        """Evaluate elapsed days for conjunction index k, starting from the reference
        phase offset."""
        return h + k * P

    def first(y):
        """Return the first lookback index crossing the year boundary. Older years have
        larger indices."""
        return 1 + floor((T - jan(y) - h) / P)

    # Subtract the nearest integer day before converting to seconds so a small remainder
    # never comes from subtracting large rounded floats.
    def seconds(k):
        """Convert the signed fractional-day remainder after k mean months to seconds."""
        return 86400 * rem(k * P)

    def position(k, i):
        """Evaluate argument i relative to the Sun at conjunction k, in degrees modulo
        360."""
        return (u[i] - u[0] - 360 * age(k) * (R[i] - R[0]) / m['days']) % 360

    target = [sum(F(c, 60**i) for i, c in enumerate(s)) for s in m['table']]
    # Evaluate maximum circular deviation with integer arithmetic in a shared denominator.
    from math import lcm

    start = [position(0, i) - target[i] for i in range(10)]
    step = [F(360 * (r - R[0]), N) for r in R]
    den = lcm(*(x.denominator for x in start + step))
    q = [(int(b * den), int(v * den)) for b, v in zip(start, step)]
    assert q[1][0] % (360 * den) == 0 and q[1][1] % (360 * den) == 0

    def err(k, n):
        """Evaluate the worst wrapped residual in common-denominator integer units for
        the selected arguments."""
        return max(
            abs((b - v * k + 180 * den) % (360 * den) - 180 * den) for b, v in q[2:n]
        )

    def best(r, n=7):
        """Return the index minimizing the largest residual among the requested phases."""
        return min(r, key=lambda k: err(k, n))

    count = 1 + floor((8000 * F(1461, 4) - h) / P)
    base = best(range(count))
    assert count == 98949
    assert (
        abs(
            float(age(base))
            - (1872925.1960552244 if key == 'Surya' else 1872924.8222826826)
        )
        < 1e-6
    )

    def events(y):
        """Enumerate the conjunction indices inside astronomical year y, taking account
        of reversed time."""
        return range(first(y + 1), first(y))

    cand = best(events(1 - 5828))
    gap = cand - base
    assert gap == 33706
    ref = abs(seconds(gap))

    def marker(k):
        """Assemble one report row. Calendar rounding and the continuous event interval
        occupy separate fields."""
        return dict(
            conjunction_index=k,
            mean_months=k - base,
            days_before_reference=float(age(k)),
            gap_days=float((k - base) * P),
            nearest_day=round((k - base) * P),
            offset_s=float(seconds(k - base)),
            max7_deg=err(k, 7) / den,
            max10_deg=err(k, 10) / den,
        )

    rows = [marker(k) for k in events(1 - 5828)]
    write(key + '_5828.csv', rows)
    phase = []
    for i, label in enumerate(labels):
        # Change from earlier candidate forward to later fit
        shift = 360 * rem(F(R[i] * gap, N))
        relative = 360 * rem(F((R[i] - R[0]) * gap, N))
        assert (position(base, i) - position(cand, i) - relative) % 360 == 0
        phase.append(
            dict(
                argument=label,
                earlier_sun_relative_deg=float(position(cand, i)),
                later_sun_relative_deg=float(position(base, i)),
                forward_change_abs_frame_deg=float(shift),
                forward_change_sun_relative_deg=float(relative),
            )
        )
    write(key + '_phases.csv', phase)
    summary = dict(
        period_days=str(P),
        period_decimal=float(P),
        reference=marker(base),
        earlier=marker(cand),
        interval_exact=str(P * gap),
        seconds_exact=str(seconds(gap)),
        exact_repeat_months=P.denominator,
        exact_repeat_days=P.numerator,
        other_5828_ten=marker(best(events(1 - 5828), 10)),
        comparison_2230=marker(best(events(1 - 2230))),
    )
    if key == 'Surya':
        ranked = sorted((abs(seconds(j)), j) for j in range(1, gap + 1))
        assert sum(e < ref for e, j in ranked) == 183
        summary.update(
            closer_shorter=sum(e < ref for e, j in ranked),
            rank=ranked.index((ref, gap)) + 1,
            percent_at_least_as_close=float(100 * sum(e <= ref for e, j in ranked) / gap),
            per_month_shift_to_exact_seconds=float(-seconds(gap) / gap),
        )
        record = []
        best_offset = F(86401)
        for j in range(1, gap + 1):
            if abs(seconds(j)) < best_offset:
                best_offset = abs(seconds(j))
                record.append(
                    dict(
                        months=j,
                        nearest_days=round(j * P),
                        offset_seconds=float(seconds(j)),
                    )
                )
        write('record_returns.csv', record)
        write(
            'as_close_or_closer.csv',
            [
                dict(
                    rank=r,
                    months=j,
                    nearest_days=round(j * P),
                    offset_seconds=float(seconds(j)),
                )
                for r, (e, j) in enumerate(ranked, 1)
                if e <= ref
            ],
        )
        # Repeat actual seven-argument selection for every complete Julian year before the reference through 5828 BCE.
        annual = []
        for y in range(1 - 5828, 1):
            if jan(y + 1) > T - age(base):
                break
            k = best(events(y))
            annual.append(dict(year_BCE=1 - y, **marker(k)))
        assert annual[0]['conjunction_index'] == cand
        shorter = [r for r in annual if abs(r['offset_s']) < float(ref)]
        summary.update(
            complete_years=len(annual),
            closer_years=len(shorter),
            closest_annual=min(annual, key=lambda r: abs(r['offset_s'])),
            closest_annual_end_BCE=annual[-1]['year_BCE'],
            best_combined_deg=min(r['max7_deg'] for r in shorter + [annual[0]]),
        )
        write('annual_winners.csv', annual)
    return summary


res = {key: audit(key) for key in inputs['models']}
res['difference_seconds_per_month'] = float(
    86400 * (F(res['Surya']['period_days']) - F(res['Bhaskara']['period_days']))
)
(root / 'summary.json').write_text(json.dumps(res, indent=2))
print(json.dumps(res['Surya'], indent=1))
