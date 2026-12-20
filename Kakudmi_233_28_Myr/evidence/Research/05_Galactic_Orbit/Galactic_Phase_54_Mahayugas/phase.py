"""Encode and decode a conditional uniform phase map.

Fieldbook chapters 05, 13, 15  |  Galactic_Phase_54_Mahayugas

Use exact fractions for the 216 boundaries. Inverting a direction requires a
choice of starting angle and an integer turn count. Compare phase returns with the
calendar assumptions in inputs.json before assigning a physical interpretation.

Study packages: numpy pyerfa matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 phase.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Conditional mean-angle map. No absolute origin, historical epoch or external calibration."""

from fractions import Fraction as F
from pathlib import Path
from math import gcd, lcm
from itertools import combinations
import json

root = Path(__file__).resolve().parent
A = json.loads((root / 'inputs.json').read_text())
M = 4320000
D = A['SS_days_per_M']
counts = A['turns_per_kalpa']
P = 54 * M
circle = 1296000
B = F(P, circle)
julian = F(1461, 4)
sol = F(D, M)
interval = F(str(A['days_from_J2000_to_2026_12_16_UTC']))


def phase(years, origin=0):
    """Map elapsed classical years to arcseconds relative to an arbitrary origin, modulo
    a complete turn."""
    return (F(origin) + F(years) / B) % circle


def elapsed(angle, origin=0, cycles=0):
    """Recover a duration from the wrapped angle, chosen origin and specified number of
    additional turns."""
    return ((F(angle) - F(origin)) % circle) * B + cycles * P


def advances(years):
    """Compute signed fractional revolutions for each classical argument and convert to
    degrees."""
    return {key: float((F(years * k, M * 1000) % 1) * 360) for key, k in counts.items()}


def dms(sec):
    """Split arcseconds into whole degrees, remaining arcminutes and seconds without
    changing the angular reference."""
    deg, s = divmod(sec, 3600)
    minute, s = divmod(s, 60)
    return f'{deg:03d}°{minute:02d}′{s:02d}″'


def encode(y):
    """Collect time and angular representations of a single position on the assumed
    uniform map."""
    return dict(
        years=float(y),
        angle_deg=float(phase(y) / 3600),
        arcsec=float(phase(y)),
        mean_increments_deg=advances(y),
    )


assert B == 180 and P == 233280000 and D * 54 == 85207562712
assert phase(7200) == 40 and phase(M) == 24000 and phase(27 * M) == circle / 2
assert F(circle, 54 * D) * interval == phase(interval / sol)
Y = F('28.4877') * B
assert Y == F('5127.786') and elapsed(phase(Y)) == Y
# All starting angles are illustrative. Year zero is the beginning of a freely chosen Krta.
rows = []
for i in range(54):
    offset = 0
    for label, share in zip(['Krta', 'Treta', 'Dvapara', 'Kali'], [4, 3, 2, 1]):
        yr = i * M + offset
        dur = M * share // 10
        rec = encode(yr)
        rec.update(
            M_number=i + 1,
            yuga=label,
            end_year=yr + dur,
            start_dms=dms(int(phase(yr))),
            end_dms=dms(int(phase(yr) + dur / B)),
            width_arcsec=int(dur / B),
        )
        rows.append(rec)
        assert elapsed(phase(yr)) == yr
        offset += dur
    assert offset == M
assert (
    len(rows) == 216
    and rows[111]['angle_deg'] == 186
    and sum(x['width_arcsec'] for x in rows) == circle
)
(root / 'boundaries.json').write_text(json.dumps(rows, indent=1))
# A kalpa preserves all mean angles. How many proposed phases remain possible?
# The 1,000-step shift has gcd 2 with 54, so whole kalpas can sample just 27 distinct
# positions on the proposed ring.
aliases = sorted({phase(k * 1000 * M) for k in range(54)})
assert len(aliases) == 27 and all(x == i * 48000 for i, x in enumerate(aliases))
assert gcd(*counts.values()) == 1 and lcm(54, 1000) == 27000
assert all(advances(1000 * M)[p] == 0 for p in counts)
pairs = [x - y for x, y in combinations(counts.values(), 2)]


def returns(m):
    """Count exact single and pairwise phase closures at m whole mahāyugas with integer
    modular arithmetic."""
    return dict(
        singles=sum(k * m % 1000 == 0 for k in counts.values()),
        pairs=sum(k * m % 1000 == 0 for k in pairs),
    )


assert returns(27) == returns(54) == dict(singles=10, pairs=45)
omega = 1000 * julian / (B * sol)
comp = {}
for title, k in [
    ('uniform_54', omega),
    (
        'VERA_refit',
        F(str(json.loads((root / 'fit.json').read_text())['main']['reflex_longitude'])),
    ),
    ('published_combined', F('6.391')),
]:
    comp[title] = dict(
        mas_per_Julian_year=float(k),
        modern_interval_mas=float(k * interval / julian),
        hypothetical_constant_rate_period_Myr=float(1296 / k),
        period_in_M=float(F(1296000000, 1) / k * julian / (M * sol)),
        arcsec_over_earlier_interval_if_constant=float(k * Y * sol / julian / 1000),
        years_per_arcsec_Julian=float(1000 / k),
    )
result = dict(
    SS_days_per_year=float(sol),
    cycle_SS_years=P,
    cycle_days=54 * D,
    model_arcsec_per_day=float(F(circle, 54 * D)),
    comparison=comp,
    percent_measured_above_model=float((F('6.391') / omega - 1) * 100),
    earlier_interval=encode(Y),
    recent_interval=encode(interval / sol),
    model_cycle_end=encode(P),
    after_27_M=encode(27 * M),
    after_1_kalpa=encode(1000 * M),
    returns=returns(54),
    possible_offsets_deg_from_complete_kalpas=[float(x / 3600) for x in aliases],
    joint_repeat_kalpas=lcm(54, 1000) // 1000,
)
(root / 'results.json').write_text(json.dumps(result, indent=2))
lines = [
    '# Phase boundaries for all 54 mahāyugas',
    '',
    'Zero is the start of an arbitrary Kṛta, solely to index this table. The four headings mark starts. The next row begins where Kali ends. The 54th ends at 360°, equivalent to zero.',
    '',
    '| Mahāyuga | Kṛta | Tretā | Dvāpara | Kali |',
    '|---:|---:|---:|---:|---:|',
]
for i in range(54):
    lines.append(
        '| '
        + str(i + 1)
        + ' | '
        + ' | '.join(x['start_dms'] for x in rows[4 * i : 4 * i + 4])
        + ' |'
    )
(root / 'Map.md').write_text('\n'.join(lines) + '\n')
print(comp)
