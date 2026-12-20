"""Plot the observed offsets and predicted motion.

Fieldbook chapters 15  |  Galactic_Phase_54_Mahayugas

Use fit.py to obtain a joint astrometric solution with the same weighting as the
numerical table. Compare the two plotted coordinates in VERA_phase_test.png. A
residual pattern can reveal an imperfect parallax or linear-motion model.

Study packages: numpy pyerfa matplotlib
Launch from a writable copy of this directory. Keep the input files and sibling
modules together. Existing outputs with matching names may be replaced.
    python -X utf8 plot.py

Keep assertions enabled. The archived data give comparison values. Printed
precision and convergence checks do not determine observational uncertainty.
"""

# Rendering uses plot coordinates and may round axis labels. Retain the underlying
# numerical tables for comparisons.
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fit import fit, R, t, ra, dec, sra, sdec, pe, pn, base, np, json

f = fit()
m = json.loads((base / 'results.json').read_text())['comparison']['uniform_54'][
    'mas_per_Julian_year'
]
L = (R @ np.array([ra - pe * f['parallax'], dec - pn * f['parallax']]))[0]
err = np.hypot(R[0, 0] * sra, R[0, 1] * sdec)
slope = f['reflex_longitude']
ref = f['position2018'][0] + slope * (t[0] - 2018)
x = t - t[0]
diff = L - ref - m * x
fig, ax = plt.subplots(figsize=(10, 5.25), dpi=160)
fig.subplots_adjust(left=0.097, bottom=0.21, top=0.77, right=0.954)
navy = '#163349'
teal = '#007d78'
clay = '#b04a28'
fig.text(
    0.035,
    0.92,
    'Observed motion outpaces the 54-mahāyuga prediction',
    fontsize=18,
    weight='bold',
    color=navy,
)
fig.text(
    0.035,
    0.847,
    'Excess angular displacement in the Galactic plane, in milliarcseconds',
    fontsize=12,
    color=navy,
)
ax.grid(axis='y', color='#e1e8ed', lw=0.8)
ax.set_axisbelow(True)
ax.axhline(0, color=clay, lw=2, ls='--')
ax.plot(t, x * (slope - m), color=teal, lw=2)
ax.errorbar(
    t,
    diff,
    yerr=err,
    fmt='o',
    color=navy,
    mec='white',
    mew=0.7,
    ms=5,
    capsize=2,
    elinewidth=1.1,
)
ax.text(2019.85, 0.22, 'Uniform model', ha='right', color=clay, fontsize=10)
ax.text(
    2016.9,
    3.46,
    'VERA fit     +0.811 mas/year',
    color=teal,
    weight='bold',
    fontsize=11,
    ha='center',
)
ax.set(xticks=range(2014, 2021), xlim=(2014, 2020.58), ylim=(-0.48, 5.7), yticks=range(6))
ax.tick_params(length=0, labelsize=10, colors=navy, pad=7)
for sp in ax.spines.values():
    sp.set_visible(False)
fig.text(
    0.035,
    0.073,
    '26 VERA measurements from Oyama et al. (2024), Table 2. Both lines share the fitted position at 2014.244.',
    fontsize=9.5,
    color=navy,
)
fig.text(
    0.035,
    0.032,
    'Annual parallax removed. Bars show projected position errors. The sign follows the Sun’s motion.',
    fontsize=9.5,
    color=navy,
)
fig.savefig(base / 'VERA_phase_test.png')
