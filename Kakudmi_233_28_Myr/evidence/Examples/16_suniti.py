r"""Chapter 16 • Dhruva and Sunīti

Separate the date of closest approach from the interval during which two stars
share a cap.

Run from any directory with Python 3.10 or newer.
    python -X utf8 16_suniti.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/16_suniti.html in the extracted folder.

16.01  A duration in an alternative account
    3000\ \mathrm{divine\ years}\times360=1{,}080{,}000\ \mathrm{human\ years}

    In the cited alternative narrative 3,000 counts divine years of austerity. Use
    the same 360 conversion as chapter 2.

    The other account separately places a six-month austerity in childhood and
    describes a 36,000-year reign. The two tellings describe different sequences.

    No independent initial year is supplied. Adding these durations to the epoch of a
    computed pole minimum would create a chronology without a supplied starting
    condition.


16.02  Two intervals and a common disc
    I=[\max(a_1,a_2),\min(b_1,b_2)],\quad r(t)=\max(d_1(t),d_2(t))

    Put both entry and exit dates on a forward astronomical time axis. The
    intersection starts only when both stars are inside and ends when the first one
    leaves. Require a strictly positive duration.

    The smallest disc centred on the pole that covers both has radius equal to the
    larger distance. Evaluate its minimum using both curves. If one is falling and
    the other rising, an interior exchange of the larger one can give the minimum.

    The 1° intervals intersect for about 30.841 years, displayed as 2652–2621 BCE.
    Equal distances of about 0.975° occur near 2626 BCE. Thuban’s individual minimum
    near 2797 BCE lies outside that interval.


16.03  Nearest neighbour and brightness cut
    j_*=\arg\min_{j\ne i,\ V_j\le V_{\mathrm{lim}}}d(\mathbf s_i,\mathbf s_j)

    Fix the primary star’s closest epoch first. Propagate the entire catalogue to
    that same epoch. Exclude the primary itself, otherwise it would always win with
    distance zero.

    Filter by apparent magnitude, then rank sky separations using the unit-vector
    angle. The nearest apparent neighbour of Thuban in the sample is 10 Draconis at
    1.51644°.

    Twelve pairs overlap inside 1° at V ≤ 6.5. Only this pair survives when both
    magnitudes must be at most 5. These thresholds come from the test. The Sanskrit
    supplies proximity without a numerical bound.

Reference output with the supplied inputs
-----------------------------------------
    Overlap 2652 to 2621 BCE, 30.841 years
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # Continuous Julian epochs from the pair search. Year zero is 1 BCE.
    # Perform the intersection before rounding or adding civil-year labels.
    a = (-2972.5843213906955, -2620.0916803980685)
    b = (-2650.9322160355614, -2568.6237158751123)
    start = max(a[0], b[0])
    end = min(a[1], b[1])
    duration = max(0, end - start)
    print(f"Overlap {1-round(start)} to {1-round(end)} BCE, {duration:.3f} years")
    # The individual Thuban minimum is outside the simultaneous window.
    minimum = -2796.377876
    assert not start <= minimum <= end
    assert abs(duration - 30.84053564) < 1e-6


if __name__ == "__main__":
    main()
