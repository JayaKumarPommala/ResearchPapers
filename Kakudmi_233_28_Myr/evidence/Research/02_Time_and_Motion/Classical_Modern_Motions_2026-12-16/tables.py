"""Publish the comparison tables from stored numerical results.

Fieldbook chapters 03, 11  |  Classical_Modern_Motions_2026-12-16

Read results.json after compare.py. Each column selects a numeric field and its
own display precision. Tables.md is a presentation copy. Use the original JSON for
subsequent arithmetic to avoid rounding the same value twice.

Study packages: numpy pyerfa skyfield skyfield-data jplephem
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 tables.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Generate readable numerical tables from the calculation, without rounding inputs."""

from pathlib import Path
import json

root = Path(__file__).resolve().parent
a = json.loads((root / 'results.json').read_text())
out = [
    '# Results for 16 December 2026 at 00:00 UTC',
    '',
    'Fixed J2000 ecliptic and equinox. Differences are classical minus modern. SS denotes classical motion with modern initial phases. See README.md for reference frames, sources and limitations.',
]


# Keep formatting separate from the stored floats. The report intentionally rounds to
# fewer digits.
def table(title, note, data, headers, keys, fmt=6):
    """Format selected fields in a Markdown table using the per-column formats and units
    specified by the caller."""
    out.extend(
        [
            '',
            '## ' + title,
            '',
            note,
            '',
            '| ' + ' | '.join(headers.split('|')) + ' |',
            '|---|' + '---:|' * (len(keys) - 1),
        ]
    )
    for r in data:

        def val(k):
            """Format the current row’s selected field without changing its stored
            numerical value."""
            q = r
            for part in k.split('.'):
                q = q[part]
            if isinstance(q, str):
                return q.replace('_', ' ')
            if isinstance(q, int):
                return str(q)
            return f'{q:.{fmt}f}'

        out.append('| ' + ' | '.join(val(k) for k in keys) + ' |')


s = a['sky']
table(
    'Geocentric longitude and daily motion',
    'Angles in degrees. The day covers December 15 to 16, both at 00:00 UTC. A negative value of motion indicates westward movement.',
    s,
    'Body|SS longitude|Modern longitude|Error|SS 24 h|Modern 24 h|Motion error',
    'body SS_deg modern_deg error_deg SS_day modern_day day_error'.split(),
)
table(
    'Geocentric latitude and sky separation',
    'Angles in degrees. The separation uses both coordinates. Mean nodes use the reference ecliptic by definition.',
    s,
    'Body|SS latitude|Modern latitude|Latitude error|Separation',
    'body SS_lat modern_lat lat_error sep'.split(),
)
table(
    'Displacement since J2000.0',
    'Signed net changes in degrees, including full turns. The present position error equals the initial error plus the displacement error, modulo 360°. Last column re-anchors the output longitude once at the start.',
    s,
    'Body|Initial error|SS net|Modern net|Net difference|Same-start forecast',
    'body start_error SS_net modern_net displacement_error same_start_forecast'.split(),
)
table(
    'Last 365 daily steps',
    'Net angular changes in degrees over the last 365 days in the same run. Daily step error is the mean absolute difference between the one-day changes. Direction counts refer to the signs of these changes.',
    s,
    'Body|SS net|Modern net|Net difference|Daily step error|Sign matches out of 365',
    'body SS_net365 modern_net365 net365_error step_stats.mean same_direction_days'.split(),
)
table(
    'Daily longitude errors',
    'Angles in degrees. The first four measures are for the last 365 end samples. The last column uses all 9,846 post-start samples.',
    s,
    'Body|Mean absolute|Median absolute|RMS|Maximum absolute|Full-run mean absolute',
    'body stats_365.mean stats_365.median stats_365.rms stats_365.peak mean_abs_all'.split(),
)
table(
    'Sensitivity checks',
    'Signed errors in degrees today except the final column, which is the change to the forecast when the sine table is replaced by continuous trigonometry. The late start uses modern mean phases on December 16, 2025. Modern means replaces all propagated angles with modern ones before running the same classical corrections.',
    s,
    'Body|Main run|Late start|Modern means|Smooth minus tabular',
    'body error_deg late_start_error new_rates_error smooth_delta'.split(),
)
table(
    'Mean angular rates and accumulated differences',
    'Rates in degrees per 86,400-second day. Drift in degrees over the whole interval. Mercury and Venus use the fast śīghra points. For apses and nodes the comparisons are analogies between model parameters.',
    a['mean'],
    'Parameter|SS rate|Modern rate|Drift',
    'name SS_deg_day modern_deg_day delta_deg'.split(),
    9,
)
table(
    'Input counts and angular advances',
    'Signed turns per indicated classical interval, then initial phase and total mean advances in degrees. The starting phase is taken from modern elements.',
    a['mean'],
    'Parameter|SS turns|Days in interval|Phase at start|SS advance|Modern advance',
    'name rev interval_days start SS_advance modern_advance'.split(),
)
table(
    'Rate-equivalent periods',
    'Days to traverse 360° if the respective rates were held fixed. Long periods for slowly changing elements are mathematical extrapolations beyond the validity of JPL’s linear elements.',
    a['mean'],
    'Parameter|SS days|Modern equivalent days',
    'name SS_period_days modern_rate_equiv_days'.split(),
)
out.extend(
    [
        '',
        '## Other classical quantities',
        '',
        f"Stellar day from classical counts = {a['stellar_period_s']:.8f} seconds. IERS nominal Earth rotation angle turn = {a['era_period_s']:.8f} UT1 seconds. These compare conventional rates. Neither is a measurement of the actual length of today’s day.",
        '',
        f"Mean SS solar year = {a['ss_year']:.9f} days. JPL Earth–Moon barycentre mean longitude rate gives {a['jpl_year']:.9f} days per turn. Difference = {(a['ss_year']-a['jpl_year'])*86400:.2f} seconds.",
        '',
        f"Ayana phase advanced {a['ayana_phase_deg']:.8f}°. The folded model travelled {a['ayana_travel_deg']:.8f}° in total. Its signed net change depends on starting phase. IAU 2006 general precession in longitude advanced {a['precession_deg']:.8f}°. These describe different angular models.",
    ]
)
table(
    'Separate duration-only check',
    'The earlier rounded 5,127.786 years, interpreted only as SS mean solar years, would span %.9f days. Listed values are positive residues modulo 360° of the SS mean advances. No date or initial longitude is attached. These values were excluded from the modern comparison.'
    % a['SS_duration_only_days'],
    a['mean'],
    'Parameter|Advance modulo 360°',
    ['name', 'SS_duration_only_deg'],
)
(root / 'Tables.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
