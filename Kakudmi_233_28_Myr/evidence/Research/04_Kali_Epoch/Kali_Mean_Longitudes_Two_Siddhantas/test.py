"""Rebuild epoch longitudes and test seven, nine and ten arguments.

Fieldbook chapters 06, 07, 09  |  Kali_Mean_Longitudes_Two_Siddhantas

Read now.json. Compute the modular product before converting to degrees. For the
printed node compare a travelled magnitude and its retrograde complement. The
unrestricted arc and the strict lunar conjunction use different loss functions.
comparison.json records each mode.

Study packages: numpy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 test.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

from pathlib import Path
import json, numpy as np, itertools

root = Path(__file__).resolve().parent
data = json.loads((root / 'now.json').read_text())
names = list(data['phases'])
u = np.array(list(data['phases'].values()))
K = 4320000000
Y = 365.25


def wrap(x):
    """Map a difference in degrees to [−180, 180). This treats 359° and 1° as neighbours."""
    return (x + 180) % 360 - 180


def fmt(deg):
    """Round once in arcseconds before splitting into degrees, minutes and seconds to
    handle carry."""
    secs = round((deg % 360) * 3600) % 1296000
    return f"{secs//3600}°{secs//60%60:02d}′{secs%60:02d}″"


def arc(z):
    """Return the smallest covering width per row by removing the largest gap, including
    the one across zero."""
    z = np.sort(z % 360, axis=1)
    return 360 - np.maximum(z[:, 0] + 360 - z[:, -1], np.max(np.diff(z, axis=1), axis=1))


def search(b, w):
    """Enumerate pair coincidences and endpoints. Return the best lookback in days and
    the number of candidates."""
    lo, hi = 0.0, 6000 * Y
    # Pair equalities partition the window into fixed cyclic orders.
    # The largest gap is convex on each interval so its maximum occurs at a boundary.
    best = (1e3, 0)
    count = 0

    def test(d):
        """Score candidate elapsed days in a batch, retaining the smallest width and its
        location."""
        nonlocal best, count
        count += len(d)
        z = arc(b - w * d[:, None])
        k = z.argmin()
        best = min(best, (float(z[k]), float(d[k])))

    test(np.array([lo, hi]))
    # Only pair equalities can change the order on the circle. Include both ends of the
    # finite search as well.
    for i, j in itertools.combinations(range(len(b)), 2):
        a = b[i] - b[j]
        q = w[i] - w[j]
        if q == 0:
            continue
        first, last = sorted([(q * lo - a) / 360, (q * hi - a) / 360])
        d = (a + 360 * np.arange(np.ceil(first), np.floor(last) + 1)) / q
        if len(d):
            test(d)
    return best[1], count


out = {}
for title, model in data['models'].items():
    rev = np.array(model['rev'])
    w = rev * 360.0 / model['days']
    # Only positive angular displacement for decoding the printed Rahu entry.
    # Reduce the integer product before multiplying by degrees. Absolute counts here
    # reproduce the printed convention for the node.
    exact = np.array([(abs(int(r)) * model['elapsed'] % K) * 360 / K for r in rev])
    ref = np.array([sum(d / 60**j for j, d in enumerate(s)) for s in model['table']])
    assert np.max(abs(wrap(exact - ref))) <= 0.501 / 3600
    variants = {'published': ref, 'unrounded': exact}
    if title == 'Bhaskara':
        variants['retrograde_complement'] = exact.copy()
        variants['retrograde_complement'][-1] = 360 - exact[-1]

    def measure(d, k):
        """Reconstruct absolute and Sun-relative angles at d days. The calling code
        handles the noncontiguous nine-angle subset."""
        raw = (u - d * w) % 360
        rel = (raw - raw[0]) % 360
        err = wrap(rel - target)
        width = float(arc(err[None, :k])[0])
        return dict(
            days=d,
            julian_years=d / Y,
            residual_span=width,
            min_max_mismatch_deg=width / 2,
            relative_to_sun_deg=dict(zip(names, rel)),
            relative_to_sun_dms=dict(zip(names, map(fmt, rel))),
            signed_errors_deg=dict(zip(names, err)),
            raw_j2000_deg=dict(zip(names, raw)),
        )

    out[title] = dict(rebuilt_dms=dict(zip(names, map(fmt, exact))), tests={})
    for key, target in variants.items():
        tests = {}
        for n in [7, 9, 10]:
            cols = [*range(7)] + ([8, 9] if n == 9 else ([7, 8, 9] if n == 10 else []))
            d, howmany = search((u - target)[cols], w[cols])
            result = measure(d, n)
            if n == 9:
                result['residual_span'] = float(arc((u - target - w * d)[None, cols])[0])
                result['min_max_mismatch_deg'] = result['residual_span'] / 2
            tests[str(n)] = dict(**result, events_including_ends=howmany)
            print(title, key, n, d, d / Y, result['residual_span'])
        tests['previous_candidate'] = measure(data['old_days'], 10)
        # All exact mean Sun-Moon conjunctions within the search horizon.
        f = (u[1] - u[0]) % 360
        rate = w[1] - w[0]
        days = (f + 360 * np.arange(0, 1 + np.floor((6000 * Y * rate - f) / 360))) / rate
        errs = wrap((u - target)[None, :] - days[:, None] * w)
        errs = wrap(errs - errs[:, 0, None])
        assert abs(errs[:, 1]).max() < 1e-6
        for n in [7, 10]:
            mx = np.max(abs(errs[:, :n]), axis=1)
            k = mx.argmin()
            res = measure(float(days[k]), n)
            tests['strict_' + str(n)] = dict(
                **res, max_abs_error_sun_deg=float(mx[k]), count=len(days)
            )
            print('strict', title, key, n, days[k] / Y, mx[k], res['relative_to_sun_dms'])
        out[title]['tests'][key] = tests
    print(out[title]['tests']['published']['10']['relative_to_sun_dms'])
assert abs(out['Surya']['tests']['published']['9']['days'] - data['old_days']) < 1.0e-6
(root / 'comparison.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
