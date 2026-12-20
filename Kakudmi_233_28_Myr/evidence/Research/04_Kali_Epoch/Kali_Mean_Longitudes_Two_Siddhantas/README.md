# Do the two sets of Kali mean longitudes recur?

Modern starting time is 16 December 2026 at 00:00 UTC. There is no ancient civil date in the search. The calendar association and the mathematical initial conditions are separate questions. This is a new test of the classical mean arguments using the present mean phases from Physical_Sky_Yuga_Reverse_2026-12-16.zip. Each text supplies its own rates. The physical orbit calculation in the earlier archive is separate.

## Reconstructing the tabulated numbers

For each count N in a kalpa, calculate 360° times the fractional part of N times elapsed model years divided by 4,320,000,000. The 'elapsed' field is used only to verify the tables and create the unrounded alternatives. The published search uses the supplied angles. Neither the number of years since Kali nor an ancient date is supplied to the fit.

The Sūrya Siddhānta 1.45–47 gives 1,953,720,000 years elapsed at the end of Kṛta after the creation adjustment. Add 1,296,000 and 864,000 years for 1,955,880,000. Verse 1.57 explicitly speaks of the end of Kṛta. The further half-mahāyuga advances all seven arguments by integer turns. The lunar apogee gains an odd half-turn and the node an integer number of turns. The 387 solar apogee turns per kalpa give 77.13°. The seven arguments include the śīghroccas for Mercury and Venus.

For Bhāskara use the full kalpa count through six sets of 71 mahāyugas, seven 1,728,000 year junctions, another 27 mahāyugas and 3,888,000 years, giving 1,972,944,000 model years. The reconstructed entries round to the user-supplied values. The positive node count gives 153.216° as accumulated westward travel modulo a turn. With common zero, the retrograde east-positive longitude is 206.784°. They cannot be treated interchangeably. Both readings are tested. The digital Sanskrit transcription has inconsistent numerals, so counts were checked with number words and parallel tables. This is an arithmetic reconstruction, not a manuscript collation.

## Test design

Today's mean values are J2000-referenced arguments. The Sun uses the Earth–Moon barycentre mean longitude plus 180°. The planets use heliocentric mean arguments as proxies for classical phases. Lunar angles are ERFA mean arguments. No choice of absolute ancient zero of Aries was made. To compare shapes, subtract the Sun's mean longitude from each reconstructed angle at the same instant. The Sun's displayed zero follows by definition. Neither it nor an imposed mean new moon is independent evidence. The starting model excludes true-geocentric and topocentric corrections.

The strict test enumerates every mean Sun–Moon conjunction in 6,000 Julian years by solving the relative speed equation, for 74,211 events per model. Minimize the largest absolute wrapped departure from the model targets. The two best seven-argument events differ by 8.97 hours and their worst errors are 8.83° and 18.31°. They share modern inputs and similar rates. Neither reproduces the required geometry.

| Mean argument | Sūrya target | Sūrya best seven | Bhāskara target | Bhāskara best seven |
|---|---:|---:|---:|---:|
| Sun | 0°00′00″ | 0°00′00″ | 0°00′00″ | 0°00′00″ |
| Moon | 0°00′00″ | 0°00′00″ | 0°00′00″ | 0°00′00″ |
| Mars | 0°00′00″ | 1°28′51″ | 359°03′50″ | 3°32′58″ |
| Mercury śīghrocca | 0°00′00″ | 353°33′54″ | 357°24′29″ | 15°43′02″ |
| Jupiter | 0°00′00″ | 354°57′35″ | 359°27′36″ | 353°20′26″ |
| Venus śīghrocca | 0°00′00″ | 351°10′12″ | 358°42′14″ | 344°37′36″ |
| Saturn | 0°00′00″ | 5°55′36″ | 358°46′34″ | 7°25′42″ |
| Solar apogee | 77°07′48″ | 78°37′29″ | 77°45′36″ | 79°49′43″ |
| Lunar apogee | 90°00′00″ | 83°42′20″ | 125°29′46″ | 126°19′05″ |
| Rahu | 180°00′00″ | 175°40′02″ | 153°12′58″ | 208°14′34″ |

The strict seven-point search gives 5,127.789722 and 5,127.788699 Julian years before the modern instant. Adding both apsides and Rāhu keeps the same Sūrya optimum. With Bhāskara's printed 153°12′58″ treated as east-positive, Rāhu misses by 55.03° at the seven-point optimum. The best strict ten-point result then moves to 2,686.84 years ago with a 46.47° worst error. Using 206°47′02″ for the east-positive node restores the seven-point event and leaves an 18.31° worst error. The node alone then misses by about 1.46°. The numbers describe model sensitivity, with no corresponding historical date established.

The unconstrained test minimizes the covering arc of the target-subtracted phases with a free rotation and without forcing conjunction. The stored tests 7, 9 and 10 omit both apsides and the node, omit only the solar apogee, or include all ten respectively. The earlier 14.05° residual width is reproduced. This is a different criterion from the maximum Sun-relative error at exact conjunction. The stored 'previous_candidate' test uses the prior output for comparison after the fresh searches. The previous candidate does not select any new result.

## Reproduction

Run python3 test.py with NumPy. The script reads now.json and writes comparison.json. The model arrays use the order of the phases object. Signed counts are per kalpa. A Julian year is 365.25 days. Extra decimals support reproducibility only.

## Sources

- [Sūrya Siddhānta, chapter 1, especially 29–47 and 53–58](https://sa.wikisource.org/wiki/सूर्यसिद्धान्तः/अध्यायः_१)
- [Siddhānta Śiromaṇi, Madhyamādhikāra, Bhagaṇādhyāya 1–9 and the accompanying commentary](https://sa.wikisource.org/wiki/सिद्धान्तशिरोमणिः.pdf)
- [Comparative apsidal counts in the notes to Somasiddhānta, p. 129](https://www.namami.gov.in/sites/default/files/Prakshika/Somsiddhanta-29-12%20%281%29_0.pdf#page=139)
- [Indian Astronomy, a Primer, table of dhruvakas](https://www.scribd.com/document/796472847/Indian-Astronomy-a-Primer)
- [S. Barik, comparative table, p. 68](https://www.cijhar.in/pdf/2021_Vol_11_No_36_Vol_11_No_37.pdf#page=68)
- [Modern mean element definitions](https://ssd.jpl.nasa.gov/planets/approx_pos.html)
