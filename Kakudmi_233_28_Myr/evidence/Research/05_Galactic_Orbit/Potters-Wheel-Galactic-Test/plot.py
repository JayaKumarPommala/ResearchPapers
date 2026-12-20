"""Visualize errors at a shared Galactic starting phase.

Fieldbook chapters 15  |  Potters-Wheel-Galactic-Test

Read starting_phase.csv for the sampled curve and joint_test.csv for the refined
solution. Both panels must use the same horizontal coordinate. Opposite signs of
the errors still give a nonzero maximum absolute error.

Study packages: numpy scipy matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 plot.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

import numpy as np

# Rendering uses plot coordinates and may round axis labels. Retain the underlying
# numerical tables for comparisons.
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

plt.rcParams.update(
    {
        'font.family': 'DejaVu Sans',
        'font.size': 12,
        'text.color': '#162943',
        'axes.labelcolor': '#2e4865',
        'xtick.color': '#465970',
        'ytick.color': '#465970',
    }
)
data = np.loadtxt("starting_phase.csv", skiprows=1, delimiter=",")
opts = np.loadtxt(
    'joint_test.csv', skiprows=1, delimiter=',', usecols=(3, 4, 5), max_rows=1
)
x = data[:, 0]
t, a, b = opts
fig, ax = plt.subplots(figsize=(12.8, 6.35), dpi=160)
fig.subplots_adjust(left=0.085, right=0.965, bottom=0.22, top=0.716)
blue = '#126693'
copper = '#b54a1b'
fig.text(
    0.045,
    0.91,
    'Can one starting point give both a half-turn and a full turn?',
    size=20,
    weight='bold',
)
fig.text(
    0.045,
    0.84,
    'Each position along the horizontal axis starts the same test at a different point in the Sun’s radial cycle.',
    size=13,
)
for f, label, col in [
    (0.045, 'After 27 mahāyugas   /   difference from 180°', blue),
    (0.522, 'After 54 mahāyugas   /   difference from 360°', copper),
]:
    fig.text(f, 0.768, label, color=col, weight='bold', size=12.4)
ax.axhline(0, color='#374761', lw=1.7)
ax.axvline(t, color='#485569', ls='--', lw=1.2)
for i, col, val in [(1, blue, a), (2, copper, b)]:
    ax.plot(x, data[:, i], color=col, lw=3.1)
    ax.scatter([t], [val], s=115, color=col, edgecolors='white', lw=1.9, zorder=4)
    ax.text(
        t + 3,
        val + (0.9 if i == 1 else -0.8),
        f'{val:+.2f}°'.replace('-', '−'),
        va='center',
        color=col,
        weight='bold',
        bbox=dict(fc='white', ec='none', pad=1),
    )
ax.text(
    t,
    13.9,
    'Best joint fit',
    ha='center',
    va='center',
    size=11.6,
    weight='bold',
    bbox=dict(fc='white', ec='none', pad=3),
)
ax.set(
    xlim=(0, x[-1]),
    ylim=(-15, 15),
    xticks=list(range(0, 176, 25)),
    yticks=[-10, -5, 0, 5, 10],
)
ax.yaxis.set_major_formatter(
    FuncFormatter(lambda v, _: f'{v:+.0f}°'.replace('-', '−') if v else '0°')
)
ax.set_xlabel('Starting time shifted along the model orbit (millions of years)', labelpad=9)
ax.spines[:].set_visible(False)
ax.tick_params(length=0, pad=7)
ax.grid(axis='y', color='#dce3ec', lw=1)
ax.set_axisbelow(True)
fig.text(
    0.045,
    0.045,
    'Planar model using the Cepheid rotation curve (arXiv 2512.21780, Table 1)   •   4,096 starting phases   •   Zero means an exact match.',
    fontsize=10.6,
    color='#445d76',
)
plt.savefig('Galactic-Phase-Test.png')
