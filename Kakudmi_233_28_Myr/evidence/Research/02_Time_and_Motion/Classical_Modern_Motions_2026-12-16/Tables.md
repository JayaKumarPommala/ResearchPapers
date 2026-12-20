# Results for 16 December 2026 at 00:00 UTC

Fixed J2000 ecliptic and equinox. Differences are classical minus modern. SS denotes classical motion with modern initial phases. See README.md for reference frames, sources and limitations.

## Geocentric longitude and daily motion

Angles in degrees. The day covers December 15 to 16, both at 00:00 UTC. A negative value of motion indicates westward movement.

| Body | SS longitude | Modern longitude | Error | SS 24 h | Modern 24 h | Motion error |
|---|---:|---:|---:|---:|---:|---:|
| Sun | 263.506589 | 263.654426 | -0.147837 | 1.020840 | 1.017303 | 0.003537 |
| Moon | 341.486472 | 339.466273 | 2.020199 | 12.598606 | 12.154144 | 0.444461 |
| Mercury | 253.431378 | 254.407129 | -0.975751 | 1.649040 | 1.545211 | 0.103829 |
| Venus | 221.566066 | 218.297565 | 3.268502 | 0.722243 | 0.829449 | -0.107206 |
| Mars | 157.108881 | 156.381140 | 0.727741 | 0.292683 | 0.270398 | 0.022285 |
| Jupiter | 146.906632 | 146.630605 | 0.276027 | -0.007154 | -0.008218 | 0.001064 |
| Saturn | 5.389913 | 7.575143 | -2.185230 | 0.013111 | 0.008324 | 0.004787 |
| Rahu | 323.382543 | 323.311811 | 0.070732 | -0.052985 | -0.052992 | 0.000007 |
| Ketu | 143.382543 | 143.311811 | 0.070732 | -0.052985 | -0.052992 | 0.000007 |

## Geocentric latitude and sky separation

Angles in degrees. The separation uses both coordinates. Mean nodes use the reference ecliptic by definition.

| Body | SS latitude | Modern latitude | Latitude error | Separation |
|---|---:|---:|---:|---:|
| Sun | 0.000000 | 0.003648 | -0.003648 | 0.147882 |
| Moon | 1.397852 | 1.552833 | -0.154981 | 2.025467 |
| Mercury | 0.141319 | -0.232078 | 0.373397 | 1.044754 |
| Venus | 2.516519 | 2.882048 | -0.365529 | 3.285267 |
| Mars | 2.359108 | 2.746634 | -0.387525 | 0.823851 |
| Jupiter | 0.661917 | 0.862967 | -0.201050 | 0.341465 |
| Saturn | -2.010645 | -2.524605 | 0.513960 | 2.243184 |
| Rahu | 0.000000 | 0.000000 | 0.000000 | 0.070732 |
| Ketu | 0.000000 | 0.000000 | 0.000000 | 0.070732 |

## Displacement since J2000.0

Signed net changes in degrees, including full turns. The present position error equals the initial error plus the displacement error, modulo 360°. Last column re-anchors the output longitude once at the start.

| Body | Initial error | SS net | Modern net | Net difference | Same-start forecast |
|---|---:|---:|---:|---:|---:|
| Sun | -0.009329 | 9703.138095 | 9703.276603 | -0.138508 | 263.515918 |
| Moon | -1.425130 | 129719.592678 | 129716.147349 | 3.445329 | 342.911602 |
| Mercury | -0.020379 | 9701.547035 | 9702.502407 | -0.955372 | 253.451757 |
| Venus | 1.167138 | 9698.822221 | 9696.720858 | 2.101363 | 220.398928 |
| Mars | 0.194879 | 5228.939120 | 5228.406258 | 0.532862 | 156.914002 |
| Jupiter | -0.686623 | 842.335241 | 841.372592 | 0.962649 | 147.593255 |
| Saturn | -1.756474 | 326.747836 | 327.176592 | -0.428756 | 7.146387 |
| Rahu | 0.000000 | -521.662012 | -521.732744 | 0.070732 | 323.382543 |
| Ketu | 0.000000 | -521.662012 | -521.732744 | 0.070732 | 143.382543 |

## Last 365 daily steps

Net angular changes in degrees over the last 365 days in the same run. Daily step error is the mean absolute difference between the one-day changes. Direction counts refer to the signs of these changes.

| Body | SS net | Modern net | Net difference | Daily step error | Sign matches out of 365 |
|---|---:|---:|---:|---:|---:|
| Sun | 359.735635 | 359.742152 | -0.006517 | 0.002968 | 365 |
| Moon | 4802.805512 | 4799.880184 | 2.925328 | 0.254572 | 365 |
| Mercury | 369.404668 | 369.492637 | -0.087970 | 0.176069 | 350 |
| Venus | 321.916980 | 319.581434 | 2.335546 | 0.060736 | 356 |
| Mars | 247.306713 | 246.217843 | 1.088870 | 0.006364 | 365 |
| Jupiter | 34.306478 | 33.730759 | 0.575718 | 0.004904 | 362 |
| Saturn | 12.435652 | 12.494970 | -0.059318 | 0.004343 | 359 |
| Rahu | -19.339457 | -19.342074 | 0.002618 | 0.000007 | 365 |
| Ketu | -19.339457 | -19.342074 | 0.002618 | 0.000007 | 365 |

## Daily longitude errors

Angles in degrees. The first four measures are for the last 365 end samples. The last column uses all 9,846 post-start samples.

| Body | Mean absolute | Median absolute | RMS | Maximum absolute | Full-run mean absolute |
|---|---:|---:|---:|---:|---:|
| Sun | 0.180493 | 0.186068 | 0.203985 | 0.332925 | 0.175358 |
| Moon | 0.970440 | 0.750851 | 1.262521 | 3.079725 | 1.061548 |
| Mercury | 1.689525 | 1.539341 | 2.011250 | 4.649346 | 1.633945 |
| Venus | 2.927901 | 1.678836 | 4.162634 | 10.436228 | 2.091653 |
| Mars | 0.487990 | 0.486884 | 0.566571 | 0.927201 | 0.814858 |
| Jupiter | 0.402877 | 0.346621 | 0.460814 | 0.798659 | 0.415402 |
| Saturn | 1.828034 | 1.813605 | 1.847786 | 2.227588 | 1.001824 |
| Rahu | 0.069427 | 0.069427 | 0.069431 | 0.070732 | 0.035389 |
| Ketu | 0.069427 | 0.069427 | 0.069431 | 0.070732 | 0.035389 |

## Sensitivity checks

Signed errors in degrees today except the final column, which is the change to the forecast when the sine table is replaced by continuous trigonometry. The late start uses modern mean phases on December 16, 2025. Modern means replaces all propagated angles with modern ones before running the same classical corrections.

| Body | Main run | Late start | Modern means | Smooth minus tabular |
|---|---:|---:|---:|---:|
| Sun | -0.147837 | -0.087515 | -0.085193 | -0.000044 |
| Moon | 2.020199 | 2.069582 | 2.071478 | -0.002134 |
| Mercury | -0.975751 | -0.883475 | -0.879922 | -0.002550 |
| Venus | 3.268502 | 3.410567 | 3.416239 | 0.026352 |
| Mars | 0.727741 | 0.870039 | 0.875516 | 0.011239 |
| Jupiter | 0.276027 | 0.177420 | 0.173617 | 0.001428 |
| Saturn | -2.185230 | -1.879636 | -1.867870 | -0.010972 |
| Rahu | 0.070732 | 0.002618 | 0.000000 | 0.000000 |
| Ketu | 0.070732 | 0.002618 | 0.000000 | 0.000000 |

## Mean angular rates and accumulated differences

Rates in degrees per 86,400-second day. Drift in degrees over the whole interval. Mercury and Venus use the fast śīghra points. For apses and nodes the comparisons are analogies between model parameters.

| Parameter | SS rate | Modern rate | Drift |
|---|---:|---:|---:|
| Sun | 0.985602655 | 0.985609102 | -0.063477791 |
| Moon | 13.176352147 | 13.176358216 | -0.059754538 |
| Mercury | 4.092318044 | 4.092338785 | -0.204199452 |
| Venus | 1.602146395 | 1.602130469 | 0.156799186 |
| Mars | 0.524019379 | 0.524032928 | -0.133396070 |
| Jupiter | 0.083096342 | 0.083086821 | 0.093744737 |
| Saturn | 0.033439308 | 0.033470051 | -0.302684275 |
| Rahu | -0.052984812 | -0.052991997 | 0.070731888 |
| Ketu | -0.052984812 | -0.052991997 | 0.070731888 |
| Moon apse | 0.111382910 | 0.111365199 | 0.174380499 |
| Sun apse | 0.000000088 | 0.000008851 | -0.086270771 |
| Mercury apse | 0.000000084 | 0.000004394 | -0.042430752 |
| Venus apse | 0.000000122 | 0.000000073 | 0.000478443 |
| Mars apse | 0.000000047 | 0.000012167 | -0.119334996 |
| Jupiter apse | 0.000000205 | 0.000005819 | -0.055266040 |
| Saturn apse | 0.000000009 | -0.000011471 | 0.113023695 |
| Mercury node | -0.000000111 | -0.000003432 | 0.032690093 |
| Venus node | -0.000000206 | -0.000007603 | 0.072825535 |
| Mars node | -0.000000049 | -0.000008010 | 0.078383971 |
| Jupiter node | -0.000000040 | 0.000005604 | -0.055566369 |
| Saturn node | -0.000000151 | -0.000007904 | 0.076327607 |

## Input counts and angular advances

Signed turns per indicated classical interval, then initial phase and total mean advances in degrees. The starting phase is taken from modern elements.

| Parameter | SS turns | Days in interval | Phase at start | SS advance | Modern advance |
|---|---:|---:|---:|---:|---:|
| Sun | 4320000 | 1577917828 | 280.464572 | 9703.751725 | 9703.815203 |
| Moon | 57753336 | 1577917828 | 218.316646 | 129727.785609 | 129727.845364 |
| Mercury | 17937060 | 1577917828 | 252.250324 | 40290.920582 | 40291.124782 |
| Venus | 7022376 | 1577917828 | 181.979099 | 15773.933617 | 15773.776817 |
| Mars | 2296832 | 1577917828 | 355.446568 | 5159.233213 | 5159.366609 |
| Jupiter | 364220 | 1577917828 | 34.396441 | 818.125105 | 818.031360 |
| Saturn | 146568 | 1577917828 | 49.954244 | 329.226732 | 329.529416 |
| Rahu | -232238 | 1577917828 | 125.044555 | -521.662012 | -521.732744 |
| Ketu | -232238 | 1577917828 | 305.044555 | -521.662012 | -521.732744 |
| Moon apse | 488203 | 1577917828 | 263.353243 | 1096.620533 | 1096.446153 |
| Sun apse | 387 | 1577917828000 | 102.937682 | 0.000869 | 0.087140 |
| Mercury apse | 368 | 1577917828000 | 257.457796 | 0.000827 | 0.043257 |
| Venus apse | 535 | 1577917828000 | 311.602467 | 0.001202 | 0.000723 |
| Mars apse | 204 | 1577917828000 | 156.056370 | 0.000458 | 0.119793 |
| Jupiter apse | 900 | 1577917828000 | 194.728480 | 0.002022 | 0.057288 |
| Saturn apse | 39 | 1577917828000 | 272.598878 | 0.000088 | -0.112936 |
| Mercury node | -488 | 1577917828000 | 48.330766 | -0.001096 | -0.033786 |
| Venus node | -903 | 1577917828000 | 76.679843 | -0.002028 | -0.074854 |
| Mars node | -214 | 1577917828000 | 49.559539 | -0.000481 | -0.078865 |
| Jupiter node | -174 | 1577917828000 | 100.473909 | -0.000391 | 0.055176 |
| Saturn node | -662 | 1577917828000 | 113.662424 | -0.001487 | -0.077815 |

## Rate-equivalent periods

Days to traverse 360° if the respective rates were held fixed. Long periods for slowly changing elements are mathematical extrapolations beyond the validity of JPL’s linear elements.

| Parameter | SS days | Modern equivalent days |
|---|---:|---:|
| Sun | 365.258756 | 365.256367 |
| Moon | 27.321674 | 27.321662 |
| Mercury | 87.969702 | 87.969256 |
| Venus | 224.698568 | 224.700801 |
| Mars | 686.997494 | 686.979732 |
| Jupiter | 4332.320652 | 4332.817128 |
| Saturn | 10765.773075 | 10755.884336 |
| Rahu | 6794.399831 | 6793.478707 |
| Ketu | 6794.399831 | 6793.478707 |
| Moon apse | 3232.093674 | 3232.607711 |
| Sun apse | 4077307049.095607 | 40674519.580378 |
| Mercury apse | 4287820184.782609 | 81937031.556403 |
| Venus apse | 2949379117.757010 | 4900327582.743791 |
| Mars apse | 7734891313.725491 | 29587484.446828 |
| Jupiter apse | 1753242031.111111 | 61869879.113536 |
| Saturn apse | 40459431487.179482 | 31383946.847434 |
| Mercury node | 3233438172.131148 | 104905975.954672 |
| Venus node | 1747417306.755260 | 47350650.272900 |
| Mars node | 7373447794.392524 | 44942563.649746 |
| Jupiter node | 9068493264.367817 | 64238272.057407 |
| Saturn node | 2383561673.716012 | 45549029.482477 |

## Other classical quantities

Stellar day from classical counts = 86164.10120312 seconds. IERS nominal Earth rotation angle turn = 86164.09890369 UT1 seconds. These compare conventional rates. Neither is a measurement of the actual length of today’s day.

Mean SS solar year = 365.258756481 days. JPL Earth–Moon barycentre mean longitude rate gives 365.256367131 days per turn. Difference = 206.44 seconds.

Ayana phase advanced 1.34774330°. The folded model travelled 0.40432299° in total. Its signed net change depends on starting phase. IAU 2006 general precession in longitude advanced 0.37656058°. These describe different angular models.

## Separate duration-only check

The earlier rounded 5,127.786 years, interpreted only as SS mean solar years, would span 1872968.737863150 days. Listed values are positive residues modulo 360° of the SS mean advances. No date or initial longitude is attached. These values were excluded from the modern comparison.

| Parameter | Advance modulo 360° |
|---|---:|
| Sun | 282.960000 |
| Moon | 175.649508 |
| Mercury | 23.762430 |
| Venus | 170.111628 |
| Mars | 111.914496 |
| Jupiter | 116.851410 |
| Saturn | 350.778204 |
| Rahu | 121.102911 |
| Ketu | 121.102911 |
| Moon apse | 176.709047 |
| Sun apse | 0.165371 |
| Mercury apse | 0.157252 |
| Venus apse | 0.228614 |
| Mars apse | 0.087172 |
| Jupiter apse | 0.384584 |
| Saturn apse | 0.016665 |
| Mercury node | 359.791470 |
| Venus node | 359.614134 |
| Mars node | 359.908554 |
| Jupiter node | 359.925647 |
| Saturn node | 359.717117 |
