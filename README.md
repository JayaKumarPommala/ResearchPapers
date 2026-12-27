# Varāha and the record in stone

[Chapter findings](https://jayakumarpommala.github.io/ResearchPapers/index.html#findings) · [782 reviews](https://jayakumarpommala.github.io/ResearchPapers/index.html#review) · [Eight-question CSV](docs/review/assessment.csv)

Join by ID to [docs/texts/combined.csv](docs/texts/combined.csv). Shared chapter answers cover passage groups. Twelve records retain partial context. Commentary coverage is reported by unit and does not certify independent witnesses for each verse.

**[Frozen research methodology](docs/METHODOLOGY.md)** · Apply all eight questions before any geological comparison. Record unresolved points explicitly.

[Upper Victor Bay](docs/atlas.html#ice) · [Snow and omens](docs/atlas.html#omens) · [Six junctions](docs/atlas.html#icecheck) · [Age comparisons](docs/ice/comparison.csv)

Run `python docs/ice/test.py` to reproduce the comparison using the frozen six-junction table.

[Victor Bay chronology](docs/atlas.html#victor) · [Independent transgressions](docs/atlas.html#seaways) · [Off-island inventory](docs/atlas.html#offisland)

After bangiomorpha.py run `python analysis/victor.py` before atlas.py. It uses the checked-in samples, date register and contact links. Optional upstream check with pandas, pyshp and Shapely 2 via `python analysis/victor_snapshot.py CACHE`. CACHE holds the two [pinned files](docs/victor/sources.csv) and the extracted Natural Earth 5.1.1 land shapefile. Retain the source hashes when checking the snapshot against changing services.

[Bangiomorpha and 1,047 Ma](docs/atlas.html#bangiomorpha) · [Borden Basin](docs/atlas.html#borden) · [Craton coverage](docs/atlas.html#craton1047)

Run `python analysis/bangiomorpha.py` (NumPy and SciPy) after six.py and before atlas.py. It uses the checked-in snapshot and recomputes the correlated Re–Os regressions from [Table DR1](https://doi.org/10.1130/2018030). For a separate upstream data check, run `python analysis/baffin_snapshot.py CACHE SIX_CACHE GLOBAL_TECTONICS` with pandas, pyshp and Shapely 2. CACHE holds ml, dmnew and su. SIX_CACHE holds anc and old.csv from the pinned six-junction export. GLOBAL_TECTONICS is the Hasterok repository at 6cdcbf021178e9adf65e7f9c3d77c5497a976bf4. [Source URLs and checksums](docs/bangiomorpha/sources.csv) identify the inputs. Dynamic exports can change.

[430 Ma highstand](docs/atlas.html#wenlock) · [Six fixed junctions](docs/atlas.html#six) · [NASA and oxygen](docs/atlas.html#nasasea)

Rebuild the six-junction comparison with `python analysis/six.py` after flood.py and before atlas.py. The checked-in samples and tables suffice. For a separate upstream refresh, `python analysis/snapshot_six.py CACHE SERIES_CSV SOURCES_JSON` takes the raw files named in docs/six/sources.csv and the geology archive’s data/series.csv and sources.json. The PBDB collection exports include two header preamble rows. Refreshing a dynamic database can change counts. Preserve the pinned inputs when reproducing this edition.

[Light, water and grahas](docs/atlas.html#flood) · [Mahāyuga and Manvantara endings](docs/atlas.html#transitions) · [Global flooding](docs/atlas.html#floodtest) · [Readings](docs/flood/readings.csv) · [Boundary register](docs/flood/windows.csv)

Run `python analysis/flood.py` before `python analysis/atlas.py`. The added Sanskrit transcriptions and translations are in `analysis/junctions.csv`. Exposed and flooded continental areas in `analysis/land.csv` follow Marcilly et al. (2022), [Table 1](https://doi.org/10.1016/j.gr.2022.05.011). The generator checks every completed junction against the original map grid and keeps nearest snapshots separate.

[Opening comparison](docs/atlas.html#overview) · [Three and four dissolutions](docs/atlas.html#pralaya) · [Before this kalpa](docs/atlas.html#beforekalpa). Run `python analysis/origins.py` before rebuilding the atlas. The aligned readings supplement the frozen register.

[Tsuchiya et al. · figure audit and independent mantle solver](docs/atlas.html#tsuchiya) · [Live study](https://jayakumarpommala.github.io/ResearchPapers/#tsuchiya). Rebuild in order with `python analysis/thermal.py`, `python analysis/tsuchiya.py`, then `python analysis/atlas.py`. NumPy is required. For offline use pass the ObsPy prem.nd file as the solver’s first argument. The solver checks its hash. The two input tables are manual figure readings and eight reference endmembers from BurnMan SLB_2011.py (SHA-256 b49fc45779a6f35f22a90131fbf8a110abf44ef83cf438a7f391340d6191241f). Figures 2 and 3 are held out of the physics calculation. The reconstruction is approximate and does not recover the published amplitudes.

[Unified research atlas](docs/atlas.html) · [Website](https://jayakumarpommala.github.io/ResearchPapers/) · [Thermal history](https://jayakumarpommala.github.io/ResearchPapers/#thermal). Start with the unified document for all eight menus and their subtopics. From this directory run `python analysis/thermal.py` followed by `python analysis/atlas.py`. The builder embeds all five earlier studies in the atlas. The frozen original remains at docs/index.html in the research tree. On Pages, use docs/atlas.html as index.html, the original as frozen.html and each atlas-link.html as its folder's index.html to preserve legacy bookmarks.

[One yojana · the deep Earth](docs/mantle/index.html) · [Published](https://jayakumarpommala.github.io/ResearchPapers/mantle/). Run `python analysis/mantle.py` from the repository root with NumPy. A CRUST1.0 archive may be passed as the first argument. The atlas reads the earlier studies and preserves the frozen inputs.

[Nīlakaṇṭha · compaction, lithification and volume](docs/packing/index.html) · [Published](https://jayakumarpommala.github.io/ResearchPapers/packing/). Run `python analysis/packing.py` with NumPy and the existing Gola 8 outputs. Pass a local CRUST1.0 tarball as the first argument for an offline build. The verified boundary grid and published coefficients are held fixed.

[Āryabhaṭīya 4.8 · global rate study](docs/gola8/index.html) · [Published](https://jayakumarpommala.github.io/ResearchPapers/gola8/). Rebuild from the repository root with `python analysis/gola8.py`. Source files are retrieved into ../rate and verified before use.

[Frozen textual coverage](docs/texts/index.html#coverage) · [92 supplementary readings](docs/texts/clues.csv) · [Combined register](docs/texts/combined.csv). Verify with `sha256sum -c texts-frozen.sha256`. The six selected rows and original 690 records are frozen separately from later findings.

[Sanskrit concordance](docs/texts/index.html) · [Live reader](https://jayakumarpommala.github.io/ResearchPapers/texts/) · 690 records including 90 additions. Rebuild with `python analysis/texts.py`.

[1,974 Ma • interactive mineral comparison](docs/coincidence/index.html) · [Live addendum](https://jayakumarpommala.github.io/ResearchPapers/coincidence/) · Rebuild with `python analysis/coincidence.py .. --clean` using the pinned cache. The original atlas and all 75 frozen files remain unchanged. The published landing page adds a navigation link.

An exploratory comparison of two fixed traditional epochs with geological records from 2,500 to 1,800 Ma. The [interactive report](docs/index.html) includes Sanskrit passages, the Joffre Earth–Moon reconstruction, sampling limits, alternative widths and full references. Open docs/index.html in a browser. The gh-pages branch mirrors the contents of docs at its root.

## Results

In 588 comparison pairs, 30 have mean upper-terrain estimates as high as the targets. Leaving out one modern sampling cell substantially reduces the later estimate. Neither interval shows the proposed increase in high terrain across the boundary. The evidence cannot establish a worldwide event. Exposure and sea level are especially poorly constrained.

## Reproduction

Use Python 3 with numpy, pandas and scipy. From this branch root run

```sh
python analysis/precession.py
python analysis/test_dates.py
```

The second script retrieves four SHA-256-pinned public inputs in cache/ or accepts an existing directory containing heights.csv, samples.gz, grains.gz and prior.csv. It writes CSV results to docs/data. The comparison application embeds a copy of summary.csv as a JSON array for offline use. Refresh the page after running the mineral tests below. Each control file is named for the integer part of the target and the half-width in Myr. Row zero is the target. Ages decrease forward in time. All controls are translated pairs with the same separation. Directional changes are younger minus older.

The two dynamical calculations use different methods. The script implements Waltham equations 13–15 with stated physical constants and a solar-day conversion. Lantink et al. interpolated a Waltham grid and used Berger et al. for day length. The independent code checks the central values and does not claim to reproduce every uncertainty. See the report for numerical differences.

## Data and attribution

- [Puetz et al. (2024)](https://doi.org/10.6084/m9.figshare.24852987), CC BY 4.0, via [EarthByte](https://github.com/EarthByte/GPlately-pyGMT-tutorials/tree/ed9ee24ac9eac42496e5756bc5c089664f200407/data/hf_nd_isotopes). Derived zircon counts, ratios and medians retain [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [Terrain reconstruction](https://github.com/EarthByte/Paleo-topography-in-deep-time/tree/9ffd37bfc7cb5f36da16d62f583f509418161141). Modern 5° cells reduce locality duplication. They do not reconstruct ancient positions.
- [Prior study and credits](https://github.com/JayaKumarPommala/ResearchPapers/tree/fba736dfb0651d89122051286ca1aa0de775a7db/Earth_Across_Kalpas/evidence/Earth_Record_Audit/data). Regional Macrostrat volume and geochemical context are retained at native temporal resolution. The sulfate samples cannot resolve these two epochs.
- [Lantink et al.](https://doi.org/10.1073/pnas.2117146119) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9546617.1/pnas.2117146119.sapp.pdf). The text and controls are exploratory. The research question and prior highland results were known before these checks.

## Research atlas update · 26 December 2026

[Published atlas](https://jayakumarpommala.github.io/ResearchPapers/) · [Sanskrit reader](https://jayakumarpommala.github.io/ResearchPapers/#reader) · [Independent tests](https://jayakumarpommala.github.io/ResearchPapers/#explorer)

After running test_dates.py, use the same input cache for the new analyses.

```sh
python analysis/roots.py
python analysis/refresh.py
```

The atlas/ directory contains source fragments, translations, styles and interactive behavior. refresh.py builds docs/index.html with embedded summary tables. Preserve the complete docs/data directory for linked downloads. The page keeps the original paired comparison alongside three independent single-date tests (half-width 5, 10 and 20 Myr). New controls are non-overlapping full blocks counted from 1800 Ma, excluding any overlap with either target. A and B share the same reference distribution, so their statistics are correlated. Tables contain estimates and exploratory frequencies with no adjustment for multiple comparisons.

The trace source is [C. Verdel's compilation](https://github.com/cverdel/zircon_petrochronology/tree/dd7da35e477fee208fa1b04e0d023e107b5e42c8). Only derived summaries are redistributed. The readings in atlas/verses.txt are selected digital Sanskrit excerpts with links assembled by refresh.py. They are not a complete critical edition.

- epochs and ranks give window statistics and tail counts. blocks holds the unrelated comparisons. profile uses the entire grid, including intervals near the dates.
- studies, sensitivity and ds24 document study balance, leave-one-out comparisons and the shared Mongolian granite gneiss. The 14 DS24 labels in the two primary windows were checked against Bold et al., Lithosphere, Fig. 6A.
- halves and contrasts compare younger and older observations. The source archives contain unmatched grains, so the findings apply to population statistics. We make no inference that a low-Lu spot and a negative εHf grain occurred in the same zircon.
- The earlier shifted-date analysis and Earth–Moon checks are unchanged. The atlas adapts the navigation and reading workflow of the Lagadha reference. The calendar-specific day, tithi and observational tools are represented here by interval, proxy and sensitivity controls.

## Verse alignment and craton audit

[Aligned readings](https://jayakumarpommala.github.io/ResearchPapers/#sequence) · [Spatial tests](https://jayakumarpommala.github.io/ResearchPapers/#cratons) · [Age register](https://jayakumarpommala.github.io/ResearchPapers/#minerals) · [Final tables](https://jayakumarpommala.github.io/ResearchPapers/#register)

The reader has 542 numbered source entries, 39 quotation blocks from the two [reference manuscripts](https://github.com/JayaKumarPommala/ResearchPapers/tree/fba736dfb0651d89122051286ca1aa0de775a7db/Earth_Across_Kalpas/reference) and 19 earlier annotated selections. Overlap is deliberate. Source links and English guides by range are in docs/data/passages.csv. GRETIL texts are transliterated, Wikisource transcriptions normalized, and the manuscripts retain their own numbering. Wikisource contributors are credited via the edition links and page histories, subject to [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/) where applicable.

For the expanded comparison install pyreadr, openpyxl, shapely 2 and pyshp in addition to the dependencies above. Keep the raw files from test_dates.py and roots.py. Download the [EarthChem workbook](https://ecl.earthchem.org/view.php?id=1316) as cache/brown.xlsx. In the repository root run

```sh
git clone https://github.com/dhasterok/global_tectonics cache/prov
git -C cache/prov checkout 6cdcbf021178e9adf65e7f9c3d77c5497a976bf4
git clone https://github.com/spielmanlab/dragon cache/dragon
git -C cache/dragon checkout 00cd07f4e807e5814b1a94cd7a9a2b3c4752b2ec
python analysis/cratons.py cache --clean
python analysis/occurrences.py cache
python analysis/refresh.py
```

Clean tables use the unchanged A and B and exclude DS24 throughout trace calculations. The Hf sample metadata permit a conservative geographic exclusion only. All 114 Hasterok features are retained by file order, including two identically named Kibaran entries. Missing records are separate from negative results. Craton polygons cannot locate the sources of transported sediment. The [MED cache in DRAGON](https://doi.org/10.3389/feart.2020.585087) records occurrence ranges without coordinates. It is tested independently of the direct dates in atlas/minerals.csv. Repeated ages and localities are correlated. The direct chronometers are selected case studies, with no claim of a complete mineral chronology for every craton.

## Frozen eight-field scope · 26 December 2026

[Fields and controls](https://jayakumarpommala.github.io/ResearchPapers/#fields) · [Direct age audit](https://jayakumarpommala.github.io/ResearchPapers/#direct) · [Full translation table](docs/data/passages.csv)

The English column covers 542 source units, 39 manuscript quotations and 19 earlier selections. They overlap. Each entry has an English rendering, distinct from the contextual guide. These are working translations based on the displayed digital readings, with tentative readings marked. The textual scope is the atlas corpus.

The frozen specification in atlas/freeze.json retains both target values and the original widths, chemical screen and controls. This is a retrospective scope freeze. Source tables and formulas stay available for future studies. Use a new revision for changes. After the input preparation above, run

```sh
python analysis/frozen.py cache
python analysis/refresh.py
python analysis/verify_scope.py
sha256sum -c frozen.sha256
```

The published archive contains a static snapshot of the Onega evidence and the three searches per polygon in docs/data/onega.csv and search-audit.csv. Search counts are records returned in a limited search, including duplicates and irrelevant results. They are not counts of unique studies. Direct ages are listed by field setting. A shared belt or a hit in a regional search does not assign an age to a craton interior. The 38 entries include 35 in the comparison domain and three younger records. Control counts for them describe the curated register only. The comparison is affected by literature selection.

Derived P–T data credit Brown and Johnson, 2019, [EarthChem 1316](https://doi.org/10.1594/IEDA/111316), CC BY-SA 4.0. The compiled sulfate, sulfur, soil and preserved volume series retain the prior study's temporal resolution. The worldwide height model has no specimen labels. A conservative regional omission is documented in the fields chapter. The modelled heights are not measurements of summits.
