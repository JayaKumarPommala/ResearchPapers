# Varāha and the record in stone

An exploratory comparison of two fixed traditional epochs with geological records from 2,500 to 1,800 Ma. The [interactive report](docs/index.html) includes Sanskrit passages, the Joffre Earth–Moon reconstruction, sampling limits, alternative widths and full references. Open docs/index.html in a browser. The gh-pages branch mirrors the contents of docs at its root.

## Results

In 588 comparison pairs, 30 have mean upper-terrain estimates as high as the targets. Leaving out one modern sampling cell substantially reduces the later estimate. Neither interval shows the proposed increase in high terrain across the boundary. The evidence cannot establish a worldwide event. Exposure and sea level are especially poorly constrained.

## Reproduction

Use Python 3 with numpy, pandas and scipy. From this branch root run

```sh
python analysis/precession.py
python analysis/test_dates.py
```

The second script retrieves four SHA-256-pinned public inputs in cache/ or accepts an existing directory containing heights.csv, samples.gz, grains.gz and prior.csv. It writes CSV results to docs/data. The comparison application embeds a copy of summary.csv as a JSON array for offline use. After regenerating tables, run python analysis/refresh.py to update the page. Each control file is named for the integer part of the target and the half-width in Myr. Row zero is the target. Ages decrease forward in time. All controls are translated pairs with the same separation. Directional changes are younger minus older.

The two dynamical calculations use different methods. The script implements Waltham equations 13–15 with stated physical constants and a solar-day conversion. Lantink et al. interpolated a Waltham grid and used Berger et al. for day length. The independent code checks the central values and does not claim to reproduce every uncertainty. See the report for numerical differences.

## Data and attribution

- [Puetz et al. (2024)](https://doi.org/10.6084/m9.figshare.24852987), CC BY 4.0, via [EarthByte](https://github.com/EarthByte/GPlately-pyGMT-tutorials/tree/ed9ee24ac9eac42496e5756bc5c089664f200407/data/hf_nd_isotopes). Derived zircon counts, ratios and medians retain [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [Terrain reconstruction](https://github.com/EarthByte/Paleo-topography-in-deep-time/tree/9ffd37bfc7cb5f36da16d62f583f509418161141). Modern 5° cells reduce locality duplication. They do not reconstruct ancient positions.
- [Prior study and credits](https://github.com/JayaKumarPommala/ResearchPapers/tree/fba736dfb0651d89122051286ca1aa0de775a7db/Earth_Across_Kalpas/evidence/Earth_Record_Audit/data). Regional Macrostrat volume and geochemical context are retained at native temporal resolution. The sulfate samples cannot resolve these two epochs.
- [Lantink et al.](https://doi.org/10.1073/pnas.2117146119) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9546617.1/pnas.2117146119.sapp.pdf). The text and controls are exploratory. The research question and prior highland results were known before these checks.
