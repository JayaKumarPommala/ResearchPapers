r"""Chapter 01 • Kakudmī and the four numbers

What does the Sanskrit count, and where does the arithmetic interpretation
begin?

Run from any directory with Python 3.10 or newer.
    python -X utf8 01_kakudmi.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/01_kakudmi.html in the extracted folder.

01.01  Pairing the opening numbers
    100\cdot10=10^{2+1}=1000,\qquad 3\cdot9=3^{1+2}=27

    The first four durations in the Padma passage have numerical coefficients 100,
    10, 3 and 9. Remove the unit before examining their pattern.

    Write each coefficient as a power of its pair’s base. Multiplying powers with the
    same base adds exponents, so each pair yields a cube.

    This is a reading of coefficients. Multiplying the durations themselves would
    produce squared kalpas. Adding the four durations would give 122 kalpas. The
    textual list continues after the fourth entry.


01.02  Kakudmī’s elapsed interval
    t_K=27M=116{,}640{,}000\ \mathrm{yr},\quad 100\,t_K/K=2.7

    Use M for a mahāyuga and K for a day of Brahmā. The commentators’ reading
    supplies 27 cycles independently of the coefficient pattern.

    Multiply 27 by 4,320,000 classical solar years per cycle. Divide by K = 1,000 M.
    The common M cancels, leaving 27/1,000.

    Multiply the fraction by 100 to express 2.7 percent. A duration becomes a
    particular orbital angle only after choosing a model in chapter 5.

Reference output with the supplied inputs
-----------------------------------------
    Adjacent products: 1000 27
    Additive control (kalpas): 122
    Elapsed solar years: 116,640,000
    Percentage of one kalpa: 2.7
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # Keep coefficients separate from the units of the original durations.
    from fractions import Fraction

    opening = (100, 10, 3, 9)
    a, b, c, d = opening
    print("Adjacent products:", a * b, c * d)
    print("Additive control (kalpas):", sum(opening))
    # The elapsed count comes from the commentary. Test the proposed product
    # against it instead of using that product as the source of the duration.
    cycles = 27
    fraction = Fraction(cycles, 1000)
    print("Elapsed solar years:", f"{cycles*4_320_000:,}")
    print("Percentage of one kalpa:", float(100 * fraction))
    assert c * d == cycles and a * b == 1000


if __name__ == "__main__":
    main()
