r"""Chapter 05 • Ayana and the proposed Galactic cycle

Follow the folded angular rule first. Then identify the extra assumption that
turns a grid into a proposed orbit.

Run from any directory with Python 3.10 or newer.
    python -X utf8 05_ayana.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/05_ayana.html in the extracted folder.

05.01  Auxiliary phase and the folded correction
    P_A=M/600=7200,\quad x=360^\circ t/P_A,\quad A=0.3(90^\circ-\lvert((x+90^\circ)\bmod360^\circ)-180^\circ\rvert)

    The selected commentary counts 600 phases per mahāyuga. Dividing gives the years
    per phase and another division by four gives 1,800 years per quadrant.

    Shift the angle by 90°, wrap it, then measure its distance from 180°. Subtract
    that distance from 90° to make a signed triangular wave. Scaling by three tenths
    gives 0°, 27°, 0°, −27°, 0° at successive quadrant boundaries.

    At year 600 the phase is 30°. The rule gives 9°, whereas a smooth projection 27°
    sin x gives 13.5°. Matching extrema does not establish the path between them.


05.02  Accumulated travel and signed displacement
    s_A=4(27^\circ)=108^\circ,\quad v_A=\frac{108\cdot3600}{7200}=54''/\mathrm{yr}

    The phase advances at 360°/7,200 years, or 180 arcseconds per year. The
    three-tenths multiplier fixes the magnitude of each branch slope.

    Sum the absolute distances of the four legs. One complete phase gives 108° of
    travel and zero net correction. Multiply the travel by 600 to get 64,800°, or
    3,888,000′, or 233,280,000″.

    Dividing 64,800° by 360° gives 180 equivalent turns of accumulated travel. The
    angular count alone supplies no number of years. A 30-cycle reading would give
    2.7″ per year instead.


05.03  Why the opposite points give 54
    q=\gcd(800',10800')=400',\qquad n=21600'/q=54

    Mark the 27 equal boundaries at multiples of 800′. Add a half-turn of 10,800′ to
    each.

    Since 10,800 = 13 × 800 + 400, each opposite lies exactly midway between two
    original marks. The union has spacing 400′. A uniform grid also resolving signs
    has spacing gcd(400, 1,800) = 200′.

    This gives 54 directions, or 108 on the finer grid. No elapsed time has yet been
    assigned to a step.


05.04  The half-turn hypothesis
    G=2(27M)=233{,}280{,}000\ \mathrm{yr},\quad B=G/1{,}296{,}000=180\ \mathrm{yr/arcsec}

    Assume Kakudmī’s 27 cycles correspond to 180° of a uniform orbit. A full turn
    then takes twice as long. Equivalently assign one mahāyuga to each 400′ interval.

    Divide the full duration by 360, then by 60, then by 60 again. The resulting
    scales are 648,000 years per degree, 10,800 per arcminute and 180 per arcsecond.

    Multiplying an assumed 28.4877″ by 180 gives 5,127.786 classical years. This
    inversion inherits both the chosen rate and the input offset. It is not an
    independent epoch measurement.


05.05  Boundary map and inverse
    a=(a_0+t/B)\bmod C,\qquad t=B((a-a_0)\bmod C)+kG

    Use arcseconds throughout with C = 1,296,000. A complete turn erases the integer
    k. A single measurement therefore leaves the whole-turn count undetermined.

    Multiply the sector width 400′ by the four weights divided by ten. The resulting
    160′, 120′, 80′ and 40′ sum to 400′. Record four starts for each of 54 sectors,
    giving 216 unique boundaries.

    With sector 1 starting at zero, sector 28 starts at 27 × 400′ = 180°. Its Kali
    starts 360′ later at 186°. One kalpa advances 1,000 sector steps. This generates
    54/gcd(54,1,000) = 27 possible phases.


05.06  Testing a proposed return
    P_i=L/\gcd(L,\lvert k_i\rvert),\qquad P_{\mathrm{all}}=\operatorname{lcm}_i P_i

    Let L be the number of sampling intervals per kalpa and kᵢ an integer number of
    turns in that kalpa. A return requires m kᵢ to be divisible by L. Cancelling the
    gcd gives the smallest m.

    With L = 600,000 ayana phases per kalpa, the stored groups return after 150, 300,
    600 and finally 600,000 phases as slower arguments enter. Pairwise returns use
    the difference of two counts.

    The proposed duration is 54 × 600 = 32,400 phases. For the solar apse, 387 × 54 /
    1,000 = 20.898 turns, leaving 323.28°. A complete return of that argument has not
    occurred.

Reference output with the supplied inputs
-----------------------------------------
       0 yr  folded    0.00 deg  sine    0.00 deg
     600 yr  folded    9.00 deg  sine   13.50 deg
    1800 yr  folded   27.00 deg  sine   27.00 deg
    3600 yr  folded    0.00 deg  sine    0.00 deg
    5400 yr  folded  -27.00 deg  sine  -27.00 deg
    7200 yr  folded    0.00 deg  sine   -0.00 deg
    Directions, boundaries, years per arcsecond: 54 216 180.0
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import gcd, sin, radians

    # Keep the auxiliary phase continuous before folding. Using integer
    # quarter periods makes a full return easy to test.
    for t in (0, 600, 1800, 3600, 5400, 7200):
        x = t * 360 / 7200
        a = 0.3 * (90 - abs((x + 90) % 360 - 180))
        print(f"{t:4} yr  folded {a:7.2f} deg  sine {27*sin(radians(x)):7.2f} deg")
    # The angular grid follows from opposite points. Assigning one epoch
    # interval per step is a new modelling assumption.
    step = gcd(800, 10800)
    n = 21600 // step
    years = n * 4320000
    widths = [step * w // 10 for w in (4, 3, 2, 1)]
    starts = [i * step + sum(widths[:k]) for i in range(n) for k in range(4)]
    print(
        "Directions, boundaries, years per arcsecond:",
        n,
        len(starts),
        years / 1296000,
    )
    assert len(set(starts)) == 216 and starts[111] == 186 * 60


if __name__ == "__main__":
    main()
