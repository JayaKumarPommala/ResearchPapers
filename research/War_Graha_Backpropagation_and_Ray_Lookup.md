# War graha back-propagation — all 17 archived phase families

## Scope and provenance
Run relative to the existing Kṛṣṇa birth-phase model (day axis zero is the archived phase origin, not an absolute civil date). Existing Sūrya Siddhānta table-mode FreePhase, DBM constraints and Lagadha calendar unchanged. No historical year, modern ephemeris, bīja, tuned planetary constants or commentary-derived coordinates. Replayed 17 archived phase seeds, 306 natal DBM base cells from 11 conditional exaltation families, 192 joined local cells (96 B2, 96 B3). Archive reports 2,570 earlier natal witnesses; raw earlier individual witness file unavailable, so this count is metadata rather than fresh independent validation. Location archive checksum verified. Core code hashes identical before and after the run.

## Primary rules
- [Mahābhārata CE 6.3.13](https://ambuda.org/texts/mahabharatam/6.3): मघास्वङ्गारको वक्रः श्रवणे च बृहस्पतिः — Mars retrograde among Maghā, Jupiter in Śravaṇa. Use [120,133⅓) and [280,293⅓) degrees on the model's equal sidereal nakṣatra grid.
- [CE 5.141.7](https://ambuda.org/texts/mahabharatam/5.141): प्राजापत्यं हि नक्षत्रं ... शनैश्चरः पीडयति — Saturn afflicts the Prajāpati-associated mansion. Rohiṇī identity supported independently by Taittirīya Brāhmaṇa 1.5.1.1 (प्रजापते रोहिणी). Operational conjunction-sector proxy [40,53⅓), not a literal measured longitude. The verb pīḍayati does not establish exact conjunction, and the dialogue is not the same narration as 6.3.13.
- CE 5.141.8: Mars retrograde at Jyeṣṭhā toward Anurādhā; separate observation. CE 6.3.14: Saturn afflicting Bhāgya; tested optionally as Pūrva Phalgunī, not merged with Rohiṇī.
- Sūrya Siddhānta 2.43–51: native corrected planet and bhukti procedures, as implemented in existing kernel. Also check finite-difference motion separately. SS 8.1–9: native star dhruvaka and vikṣepa; distinguish from equal sectors and modern ecliptic coordinates. Rohiṇī 49°30′ / −5°, Maghā 129° / 0°, Śravaṇa 280° / +30° native reference values. No silent substitution of these offsets as ecliptic latitudes.
- Lagadha's five-year model: 1830 days, 62 mean synodic months; used as **calendar**, not as a second planetary ephemeris.

## Three-layer lookup
Earth origin → symbolic graha sphere (radius 1) → symbolic star sphere (radius 2).
For known longitude λ and latitude β, direction u=(cosβ cosλ, cosβ sinλ, sinβ); shell intersections u, 2u.
Ray geometry identifies direction and adjacent longitude references; it cannot independently recover unknown planetary orbital phases. All graha positions are generated from the frozen model phase and time, then ordered east/west by wrapped angular distance. Native Sun latitude 0, Moon latitude 4.5 times native sine of longitude minus mean node; other graha latitudes unavailable in archived kernel and left null. Native dhruvaka nearest-reference distances are longitude proxies; no physical 3D conjunction asserted. For supplied anchor, model residual is wrapped model minus observed, no phase fit or constant adjustment.

Example: family 5 at K birth, Sun 128.983569° Maghā 3, east Jupiter 131.433039°, west Mercury 117.080279°; Moon 44.630670° Rohiṇī 2, latitude +2.138787°, east Venus 93.543202°, west Rāhu 16.231795°. All nine anchor lookups in pair_refinement.json.

## Method and results
Diagnostic native planetary search relative days [0,40000]; pre-existing broad observation window [24970,28030]. Root-refine longitude boundaries after 0.5 and 0.25 day scans; all longitude windows agree. Earlier source scenario (conditional age/reign assumptions from prior audit, not exact historical textual facts) gives deliberately permissive hull SS [25273.916351,27011.617392], VJ [25327.387097,27066.483871]. These are obtained using Y assigned −740..0, completed 108–109 calendar years, reign 35–36 years, additional 0–6 moons, 18–48 days to mourning and one mean lunar month to coronation, and ±30 days for observation. Separate serial/overlap variants and tight joined B2/B3 DBM filters were also replayed. No assumption of 125-year lifespan.
 
All 49 lifetime J/M position-overlap intervals were retested for retrogradation at 45 and 22.5 minute grid (sign transitions bisected). Both resolutions agree for each of the 17 family pair checks. Some unrelated original whole-lifetime retrograde diagnostics have grid count differences (8 logged); no instability affects the positional rejection, nor the focused pair tests. Root residual ~1.24e−11 degrees is arithmetic precision, not astronomical accuracy. Numerical search, not a formal global completeness proof.

| Filter | Count |
|---|---:|
| Archived phase families tested | 17 |
| Lifetime J/M sector intervals | 49 |
| Lifetime J/M/S sector intervals before retrograde | 4 |
| Lifetime J/M retrograde intervals, native bhukti | 8 |
| Lifetime J/M retrograde intervals, finite difference | 8 |
| Lifetime triple + retrograde (either motion criterion) | 0 |
| Broad observation-window families with J/M position | 4 |
| Broad observation-window families with J/M retrograde | 2 |
| Chronologically admissible J/M position intervals SS | 0 |
| Chronologically admissible J/M position intervals VJ | 0 |
| B2/B3 surviving joined cells | 0/0 |

The broad search gives:
| Family | J/M retro interval relative day | Jupiter sample | Mars sample | Saturn sample | Minimum earlier Saturn Rohiṇī lead |
|---|---|---|---|---|---|
|2|27918.291697–27946.003999|283.254037°|124.987037°|67.320982°|599.304890 days|
|11|27960.127795–27975.917694|291.929775°|131.053595°|54.620657°|269.776359 days|

These begin >1302 and >1344 days beyond their own most permissive SS chronology bounds; VJ calendar bounds likewise fail. Saturn comparison is deliberately optional; no rescue is possible in the inherited chronology even if Saturn and retrograde are both removed. Family 5 has no native J/M retrograde overlap anywhere in the tested 40,000-day span. B2 and B3 remain unresolved rather than selecting one.

## Reproduce
From repository root, existing Python requirements and DBM shared library build as per project setup:
```sh
cd engine
python ray_lookup.py
python war_graha_backprop.py
python war_graha_pair_refine.py
```
The replay expects the prior appendix/exaltation and grammar results and the chunked location archive. Results and diagnostic JSON/log are packed in base64 gzip chunks with manifest (decoder below). The payload predates the optional generalized ray helper refactor; the independent focused replay uses the helper with row 5 lookups for every anchor, and original results retain their earlier ray fields. No change to astronomy kernels.

```python
import base64, gzip, hashlib, json
from pathlib import Path
p=Path('engine/derived/war_graha_backprop')
m=json.loads((p/'manifest.json').read_text())
for n,v in m.items():
    raw=gzip.decompress(base64.b64decode(''.join((p/f).read_text() for f in v['parts'])))
    assert hashlib.sha256(raw).hexdigest()==v['sha256']
    (p/n).write_bytes(raw)
```

**Interpretation:** negative result within archived phases and explicitly stated chronology scenario, not evidence that a particular historical date is impossible. Next substantive test: revisit earlier phase generation completeness and the independently attested age/reign and war chronology; check a different text-supported chronological branch before pruning. No target-year tuning.
