r"""Chapter 13 • Precession and the 54-cycle proposal

Test the exact integer relation, its alternatives and its dependence on the
definition of a year.

Run from any directory with Python 3.10 or newer.
    python -X utf8 13_precession.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/13_precession.html in the extracted folder.

13.01  From angular rate to period
    P=\frac{1{,}296{,}000}{r},\qquad \Delta a=360^\circ P/G

    Take r in angular seconds per year. At a constant 50″/year one degree takes
    3,600/50 = 72 years. A full turn therefore takes 25,920 years.

    During one such interval the hypothetical Galactic circle advances by P/G of a
    turn. This is 0.04°, or 144″. During 72 years it advances 0.4″.

    The J2000 coefficient 5,028.796195″ per century gives 50.28796195″ per Julian
    year. Its local constant-rate equivalent is approximately 25,771.575 years. A
    varying physical rate need not complete a cycle in that interval.


13.02  Divisibility and uniqueness
    \frac{nM}{25{,}920}=\frac{500n}{3}\in\mathbb{Z}\quad\Longleftrightarrow\quad 3\mid n

    Reduce the ratio 4,320,000/25,920 by their common divisor 8,640. The numerator
    and denominator left over are 500 and 3.

    Because 3 does not divide 500, only multiples of three give an integer.
    Substituting 27 and 54 gives 4,500 and 9,000. Substituting 3 and 6 already gives
    500 and 1,000.

    Changing the assumed period to 26,000 years gives 8,972.30769 turns for 54
    cycles. Integer agreement at 25,920 cannot uniquely select 54.


13.03  Matching year units
    G_J=\frac{54D}{365.25}=233{,}285{,}592.64\ \mathrm{Julian\ years}

    D is the number of classical civil days per mahāyuga. Assign 86,400 seconds to
    both civil and Julian days for this conversion.

    The 54 cycles contain 85,207,562,712 days. Divide by 365.25 rather than the
    classical year length. Dividing the result by 25,920 Julian years gives
    9,000.215765.

    Converting both physical durations to another unit preserves their ratio. This
    changed ratio appears because the number 25,920 was applied to a different kind
    of year.

Reference output with the supplied inputs
-----------------------------------------
     1 cycles   500/3 ideal turns
     3 cycles   500 ideal turns
     6 cycles   1000 ideal turns
    27 cycles   4500 ideal turns
    54 cycles   9000 ideal turns
    Converted target 233,285,592.641 Julian years
    At 25920 Julian years per turn: 9000.215765
    Local rate equivalent 25771.575 years
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from fractions import Fraction

    # An exact cancellation is meaningful only if the year labels match.
    M = 4320000
    for n in [1, 3, 6, 27, 54]:
        ratio = Fraction(n * M, 25920)
        print(f"{n:2} cycles   {ratio} ideal turns")
        assert (ratio.denominator == 1) == (n % 3 == 0)
    julian = 54 * 1577917828 / 365.25
    print(f"Converted target {julian:,.3f} Julian years")
    print(f"At 25920 Julian years per turn: {julian/25920:.6f}")
    print(f"Local rate equivalent {1296000/50.28796195:.3f} years")


if __name__ == "__main__":
    main()
