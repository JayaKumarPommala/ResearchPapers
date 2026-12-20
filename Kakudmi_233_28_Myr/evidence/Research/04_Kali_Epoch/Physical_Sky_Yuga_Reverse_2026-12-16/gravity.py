"""Propagate a numerical solar system from modern DE421 states.

Fieldbook chapters 07, 09  |  Physical_Sky_Yuga_Reverse_2026-12-16

Initialize REBOUND from the ephemeris and integrate to the trial epochs. The
optional first argument is the integrator tolerance. Compare 1e-9 and 1e-11
outputs. Subtract Earth’s position before extracting geocentric angles. Solver
convergence does not establish historical truth.

Study packages: numpy scipy skyfield skyfield-data rebound pyswisseph
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 gravity.py
For the stricter integration repeat with python -X utf8 gravity.py 1e-11.

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Direct point-mass lookback seeded entirely at current sky, no ancient state."""

import sys, json, hashlib
from pathlib import Path
import numpy as np, rebound
from importlib.resources import files
from skyfield.api import load_file, load
from skyfield.framelib import ecliptic_J2000_frame

base = Path(__file__).resolve().parent
j = json.loads((base / 'input.json').read_text())
results = json.loads((base / 'results.json').read_text())
path = Path(str(files('skyfield_data'))) / 'data' / 'de421.bsp'
assert hashlib.sha256(path.read_bytes()).hexdigest() == j['kernel_sha']
eph = load_file(str(path))
t = load.timescale(builtin=True).utc(2026, 12, 16, 0)
assert abs(t.tt - j['jdtt']) < 1e-8
R = ecliptic_J2000_frame.rotation_at(t)
keys = [10, 1, 2, 399, 301, 4, 5, 6, 7, 8, 9]
gm = [
    132712440040.944,
    22032.09,
    324858.592,
    398600.436233,
    4902.800076,
    42828.375214,
    126712764.8,
    37940585.2,
    5794548.6,
    6836535.0,
    977.0,
]
sim = rebound.Simulation()
sim.G = gm[0] * 86400**2 / 149597870.7**3
eps = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0e-9
sim.integrator = 'ias15'
sim.integrator.epsilon = eps
for key, g in zip(keys, gm):
    state = eph[key].at(t)
    x, y, z = R @ state.position.au
    vx, vy, vz = R @ state.velocity.au_per_d
    sim.add(m=g / gm[0], x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
# A common translation leaves every Earth-relative separation unchanged and keeps the
# numerical origin near the system barycentre.
sim.move_to_com()


def read():
    """Subtract Earth’s Cartesian coordinates and return the geometric longitudes in
    degrees."""
    p = sim.particles
    return {
        n: float(np.degrees(np.arctan2(p[i].y - p[3].y, p[i].x - p[3].x)) % 360)
        for n, i in zip(j['de421'], [0, 4, 1, 2, 5, 6, 7])
    }


def diff(a, b):
    """Return the wrapped angular difference for the two inputs, using the same reference
    direction."""
    return {n: (a[n] - b[n] + 180) % 360 - 180 for n in a}


def span(s):
    """Remove the largest circular gap to obtain the minimum containing arc in degrees."""
    v = sorted(s.values())
    return 360 - max(b - a for a, b in zip(v, v[1:] + [v[0] + 360]))


def report(d, ref=None):
    """Advance to the requested negative time and compare the projected longitudes with
    any provided reference."""
    sim.integrate(-d)
    a = read()
    return dict(
        days=d, lon_deg=a, span_deg=span(a), residual_deg=diff(a, ref) if ref else None
    )


out = dict(epsilon=eps, now=report(0, j['de421']))
assert max(map(abs, out['now']['residual_deg'].values())) < 0.0001
e0 = sim.energy()
out['conditional'] = report(
    results['conditional']['days'], results['physical_at_nominal']['longitude_deg']
)
out['blind_mean_candidate'] = report(results['blind_classical_tests']['Kali']['9']['days'])
out['uniform_model'] = report(results['original_uniform']['days'])
out['energy_error'] = abs(sim.energy() / e0 - 1.0)
(base / ('gravity_%g.json' % eps)).write_text(json.dumps(out, indent=2))
print(out['conditional'], out['blind_mean_candidate'], out['energy_error'])
