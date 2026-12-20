AYANA CYCLES AND THE PROPOSED LONG PERIOD
Vedic Discovery  |  16 December 2026

Question
Does a 32,400-cycle period follow independently from the mean planetary
motions in the Surya Siddhanta? Are 27 and 54 mahayugas distinct as tests
of return to an initial direction?

Sources and scope
The source links are in test_cycles.py. I.13–17 sets 360 solar years per
divine year and 12,000 divine years per mahayuga. I.28 defines the angular
units. I.29–33 gives mean rates for a mahayuga. I.40–44 gives the kalpa
scale and the slower apsidal and nodal rates. Apses specify orbital axes
and nodes mark the intersections of orbital planes.

The reading of III.9–10 used here follows the Sanskrit commentary that
takes 30 times 20 as 600 per mahayuga. The continuous 360-degree phase
has a period of 7,200 mean solar years, or 20 divine years. The signed
correction calculated from that phase ranges between -27 and +27 degrees.
Counting full phase turns preserves direction of movement as well as angle.
The seasonal half-year termed ayana in XIV.9 is six solar months. Half
a divine year is 180 solar years, a different interval. Neither is the
7,200-year phase period.

Tests
All rates are signed turns per kalpa. The Sun group includes the mean
points of Mercury and Venus and the sighras of the three outer planets
in I.29. Equal rates count once. The seven basic distinct rates include
the separate Mercury and Venus sighras. The other rates are the two
lunar auxiliaries, the Ayana phase, six apses and five planetary nodes.
The question concerns returns to initial mean directions, independent of
initial longitude. No calculation of true sky positions or dates is used.

Let L = 1,000 × 600 = 600,000 phase periods per kalpa. A motion with k
signed turns per kalpa advances k/L of a turn in one phase period. Its
first positive return sampled at whole phase periods occurs after
L/gcd(L,abs(k)) samples. A difference of two phases uses k1 minus k2.
The joint return of several phases is the least common multiple of their
periods. All such periods divide L. Neither 16,200 nor 32,400 divides L.
This is a general obstruction to either count being a minimal common
return for these phases, even for integer linear combinations of them.

A check specific to 27 and 54 mahayugas
For a return at m mahayugas, 1,000 must divide k times m. At m=27,
k must be a multiple of 1,000. At m=54, k must be a multiple of 500.
The only way to get an exact half-turn at 27 followed by a return at
54 is k congruent to 500 modulo 1,000. None of the 21 single rates or
210 pair differences meets that condition. Both intervals return the
same 10 rates and the same 45 differences. Their residual angles for
the other motions need not agree. The Bhagavata Purana 9.3.32 gives
an elapsed 27 caturyugas without a corresponding angle.

Conditional model
Let b be the proposed arcseconds of additional uniform motion per divine
year. Then a phase period advances 20b arcseconds and the additional
motion takes 1,296,000/(20b) phase periods per turn. Setting b=2 yields
40 arcseconds in 7,200 years, 400 arcminutes in one mahayuga, and
32,400 phase periods per turn. Choosing one half of the 800 arcminute
nakshatra interval from II.64 as a step per mahayuga is equivalent to
choosing b=2. The cited passages do not supply this time assignment.
No assumption about the physical nature of the proposed motion enters
the return tests. A separate postulated motion could have a different
period. If imposed, it would complete 500 turns in 27 kalpas.

Reproduction
Run python3 test_cycles.py (Python 3.9+). No packages or internet needed.
groups.csv lists the four cumulative first returns. The other three
tables cover individual and relative phases, all whole mahayugas up to
one kalpa, and three alternative rate assumptions. Fractions are exact.
