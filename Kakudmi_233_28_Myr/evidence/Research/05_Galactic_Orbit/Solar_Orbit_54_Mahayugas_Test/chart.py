"""Draw the speed variation along the nominal orbit.

Fieldbook chapters 15  |  Solar_Orbit_54_Mahayugas_Test

Read the nominal run from Cepheid.json. The graph follows one model trajectory. An
instantaneous speed read from the curve has a different meaning from a speed
averaged around the orbit.

Study packages: numpy scipy matplotlib galpy astropy
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 chart.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

from pathlib import Path
import json, numpy as np

# Rendering uses plot coordinates and may round axis labels. Retain the underlying
# numerical tables for comparisons.
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
d = json.loads((root / 'Cepheid.json').read_text())['nominal']
T = 54 * 1577917828 / (365.25 * 1e6)
time = np.arange(251)
r = np.array(d['trace'])[: len(time), 0]
speed = 6.391 * (r[0] / r) ** 2
ref = 1296 / T
dark = '#16354d'
teal = '#006e72'
red = '#b8441a'
slate = '#496179'
fig, ax = plt.subplots(figsize=(10, 5.55), dpi=150)
fig.subplots_adjust(top=0.77, bottom=0.257, left=0.079, right=0.961)
fig.text(
    0.048,
    0.918,
    'The Sun moves faster near its closest approach',
    fontweight='bold',
    size=18,
    color=dark,
)
fig.text(
    0.048,
    0.84,
    'Angular speed around the Galactic centre in the Cepheid model, in milliarcseconds per year',
    size=11.2,
    color=slate,
)
ax.set(
    ylim=(4.45, 6.95),
    xlim=(-2, 250),
    xticks=range(0, 251, 50),
    yticks=[4.5, 5, 5.5, 6, 6.5],
)
ax.set_axisbelow(True)
ax.grid(axis='y', lw=0.55, color='#dbe4eb')
ax.spines[:].set_visible(False)
ax.tick_params(length=0, pad=6, labelsize=10, colors=dark)
ax.plot(time, speed, lw=2.7, color=teal)
ax.axhline(ref, c=red, ls='--', lw=1.6)
ax.text(73, ref + 0.075, 'Uniform 54-mahāyuga rate', color=red, fontsize=10, weight='bold')
ax.scatter(
    [0, d['apo'], d['peri']],
    [speed[0], d['angular_speed_span_mas_yr'][1], d['angular_speed_span_mas_yr'][0]],
    color=teal,
    s=42,
    edgecolor='white',
    zorder=5,
)
ax.text(1, 6.11, 'Today  6.39', color=dark, size=10, weight='bold')
ax.text(8, 6.67, 'Closest   8.20 kpc  ·  6.50', color=teal, size=10, weight='bold')
ax.text(
    101.3,
    4.55,
    'Farthest   9.54 kpc  ·  4.81',
    ha='center',
    color=teal,
    size=10,
    weight='bold',
)
ax.set_xlabel('Millions of years from today', color=dark, labelpad=8, size=11)
fig.text(
    0.048,
    0.068,
    'The model uses the Gaia DR3 Cepheid rotation curve from Feng et al. (2026) and the present rate from Oyama et al. (2024).',
    size=8.8,
    color=slate,
)
fig.text(
    0.048,
    0.026,
    'The curve is a projection in a fixed, axisymmetric gravitational field. The dashed line marks the hypothesis tested.',
    size=8.8,
    color=slate,
)
fig.savefig(root / 'Solar_Galactic_Speed.png')
