"""Plot folded and smooth ayana displacements.

Fieldbook chapters 05  |  Surya_Siddhanta_Yuga_Motions_and_Ayana

Read the saved samples after check.py and keep elapsed time common to both curves.
Compare turning points and intermediate slopes in Ayana.png. Equal amplitude and
period allow different displacement laws.

Study packages: matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 plot.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.

Original study note
Optional diagram. Run after check.py using matplotlib."""

from pathlib import Path
import csv

# Rendering uses plot coordinates and may round axis labels. Retain the underlying
# numerical tables for comparisons.
import matplotlib.pyplot as plt
from math import sin, cos, radians

here = Path(__file__).parent
with (here / 'ayana.csv').open() as f:
    y, x, a, s = zip(*[list(map(float, row)) for row in list(csv.reader(f))[1:]])
dark = '#172f49'
teal = '#00776d'
clay = '#b94b22'
muted = '#51627a'
plt.rcParams.update(
    {
        'text.color': dark,
        'axes.labelcolor': muted,
        'xtick.color': muted,
        'ytick.color': muted,
        'font.size': 11,
    }
)
fig, (ax, b) = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw={'width_ratios': [1, 2.1]})
fig.subplots_adjust(left=0.03, right=0.966, bottom=0.22, top=0.78, wspace=0.22)
fig.text(
    0.045,
    0.904,
    'One continuous turn, two ways to read the angle',
    fontsize=20,
    weight='bold',
)
fig.text(
    0.045,
    0.837,
    'The phase advances 360° in 7,200 years. Only the derived correction changes direction.',
    fontsize=12,
    color=muted,
)
ax.set_aspect('equal')
ax.axis('off')
ax.plot([cos(radians(t)) for t in x], [sin(radians(t)) for t in x], c=dark, lw=2)
for t in (38, 128, 218, 308):
    pt = lambda v: (cos(radians(v)), sin(radians(v)))
    ax.annotate(
        '',
        xy=pt(t + 6),
        xytext=pt(t - 2),
        arrowprops={'arrowstyle': '-|>', 'color': dark, 'lw': 2, 'mutation_scale': 16},
    )
ax.plot([0, 0], [-1, 1], lw=0.8, color='#b2c3cf')
ax.plot([-1, 1], [0, 0], lw=0.8, color='#b2c3cf')
ax.plot([0, cos(radians(30))], [0, 0.5], color=teal, lw=2.5)
ax.scatter([cos(radians(30))], [0.5], color=teal, s=55, zorder=4)
ax.text(0.41, 0.32, '30°', color=teal, weight='bold')
for t in range(0, 360, 90):
    ax.text(
        1.21 * cos(radians(t)),
        1.17 * sin(radians(t)),
        str(t) + '°',
        ha='center',
        va='center',
    )
ax.set(xlim=(-1.42, 1.42), ylim=(-1.35, 1.35))
b.set(
    xticks=list(range(0, 361, 45)),
    yticks=[-27, -18, -9, 0, 9, 18, 27],
    ylim=(-32, 32),
    xlim=(0, 360),
)
b.set_xlabel('Continuously advancing phase (degrees)', labelpad=8)
b.set_ylabel('Correction (degrees)')
b.spines[:].set_visible(False)
b.grid(color='#dce4eb', linewidth=0.8)
b.axhline(0, c=muted, lw=0.9)
b.plot(x, s, lw=2, color=clay, ls='--', label='Simple sine projection')
b.plot(x, a, lw=2.7, color=teal, label='Folded quadrant rule')
b.scatter([30, 30], [9, 13.5], c=[teal, clay], s=48, zorder=4)
b.legend(frameon=False, ncol=2, loc='lower center', bbox_to_anchor=(0.5, -0.4), fontsize=10)
fig.text(0.15, 0.092, 'At 30° phase', weight='bold', ha='center')
fig.text(0.15, 0.044, '9° folded  /  13.5° projected', ha='center', color=muted)
fig.savefig(here / 'Ayana.png', dpi=150)
