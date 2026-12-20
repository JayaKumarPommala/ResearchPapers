# Ujjain local mean solar time for the unrounded planetary fit

Run python3 ujjain.py to reproduce times.csv with the standard library. EMB.txt supplies the reference instant. ranks.csv supplies the original fit durations. Both files were checked byte for byte against Kali_Epoch_Jya_NASA_Backcast.zip. No traditional date is an input. Literature comparisons are separate from the code.

## How to read the numbers

The primary Horizons9 row gives 17 February 3102 BCE in the proleptic Julian calendar, about 05:32 Ujjain local mean solar time using NASA's extrapolated polynomial. The program retains precision until the displayed second. The printed seconds are arithmetic only. The calculation treats each fitted day as 86,400 uniform seconds and TDB as TT for this purpose. A different convention for the duration would require a fresh time-scale calculation.

For Ujjain use the old observatory meridian 75°46′03″ E. Apply UT1 = TT − ΔT and add 05:03:04.2. This is mean solar time at that meridian, without a modern zone or an equation of time. The date uses a midnight boundary. The alternate Mean9 row comes from the original mean-element sensitivity test. It shifts the inferred instant about 4 hours 52 minutes earlier.

The decimal astronomical year comes from the computed Julian date using the month midpoint. All three long-term curves are extrapolations. The NASA polynomial here refers to the unadjusted general parabola. No correction for an individual eclipse catalogue's lunar theory is used. Huber's illustrative rotation uncertainty is about 9,622 seconds (2 h 40 min) at the recovered epoch, separate from the choice of planetary fit. The polynomial spread does not bound the historical error. The earlier search's nine-angle RMS was 4.90 degrees and some subsets favored different recurrences. No unique historical start time follows.

## Sources

- [Ujjain observatory coordinates, printed page 51](https://ignca.gov.in/Asi_data/15251.pdf#page=84)
- [NASA polynomial](https://eclipse.gsfc.nasa.gov/SEhelp/deltatpoly2004.html) and [Huber uncertainty estimate](https://eclipse.gsfc.nasa.gov/SEcat5/uncertainty.html)
- [Stephenson et al. 2016, equation 4.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5247521/) and [Morrison et al. 2021 trend as quoted by Hayakawa et al., figure 9](https://iopscience.iop.org/article/10.1088/1538-3873/ac6b56/pdf#page=14)

## Earlier approaches

- [Saha and Lahiri, discussed in the Indian Journal of History of Science](https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/Vol50_2015_2_Art13.pdf#page=2) examined extrapolation of Āryabhaṭa's planetary means.
- [Raymond Mercier, 1987, sections 2 and 3](https://doi.org/10.1017/S0252921100105913) used the same nine types of longitude, included ΔT and removed a common angular offset in relative least squares. He estimated the year and geographical reference meridian of astronomical canons. The present calculation fits an elapsed interval from one modern reference instant to an ideal classical phase pattern and converts to Ujjain time afterward.
- [Taktikos and Müller, 2026 online manuscript](https://www.academia.edu/176557274/A_Candidate_Astronomical_Configuration_for_the_Kali_Yuga_Epoch_Retrocalculation_and_Historical_Transmission) used a five-planet DE441 search near Revatī. The search criteria differ from our nine-phase fit.

These precedents establish overlap in technique. No identical end-to-end example was found in the sources checked.
