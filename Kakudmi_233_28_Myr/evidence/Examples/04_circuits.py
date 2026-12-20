r"""Chapter 04 • Celestial circles and the Seven Sages

Convert turn counts to lengths only where the classical construction supplies
the extra distance rule.

Run from any directory with Python 3.10 or newer.
    python -X utf8 04_circuits.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/04_circuits.html in the extracted folder.

04.01  Lunar calibration and the solar circuit
    L=C_m N_m\,1000,\qquad C_i=\frac{L}{1000\lvert N_i\rvert}

    Take the lunar path Cₘ = 324,000 yojanas and 57,753,336 lunar turns per mahāyuga.
    Their product is the distance assigned to one mahāyuga in this scheme.

    A kalpa has 1,000 cycles, giving L = 18,712,080,864,000,000 yojanas. Divide the
    common path by the corresponding number of turns. For the Sun this gives
    4,331,500.2 yojanas.

    The procedure assumes the common path rule. The Mercury śīghra calculation rounds
    to 1,043,208 against 1,043,209 in the table. The separate stellar rule is derived
    in chapter 11. Apply the same count to time. The solar apse completes 387 turns
    per kalpa, so its mean period is 4,320,000,000/387 ≈ 11,162,791 years.


04.02  Saptarṣi assignment rate
    P_s=27\cdot100=2700\ \mathrm{yr},\quad 360^\circ/P_s=8'/\mathrm{yr}

    Count a century per assigned nakṣatra for 27 stations. This defines the complete
    chronological count.

    For uniform interpolation divide the circle by 27 to get 800 arcminutes per
    station. Divide by 100 years to get eight arcminutes per year.

    The rate describes the interpolated assignment scheme. It does not measure the
    proper motion of an individual star.


04.03  The common repeat
    P_{\mathrm{joint}}=\frac{2700\cdot7200}{\gcd(2700,7200)}=21600\ \mathrm{yr}

    Seek the smallest positive duration that is a whole number of both cycle lengths.
    Use the same kind of year for each.

    The common divisor is 900. Dividing each period by it leaves the coprime factors
    3 and 8. The least common multiple is 900 × 3 × 8.

    Eight Saptarṣi counts and three ayana phases both reach 21,600 years. Shared
    divisibility establishes neither the starting phase nor a date.


04.04  Conditional distance at an added period
    C(P)=L\frac{P}{K},\qquad \frac{K}{54M}=\frac{500}{27}

    Assume the common length L per kalpa from the calibration also applies to the new
    motion. Its inferred speed in the same units would be L/K.

    Multiply by P = 54 M. The fraction of the total path is 54/1,000 = 27/500 and the
    inferred length is 1,010,452,366,656,000 yojanas.

    This extrapolation adds a common-speed hypothesis. It neither calibrates a yojana
    in kilometres nor chooses the physical centre.

Reference output with the supplied inputs
-----------------------------------------
    Solar circuit 4,331,500.2 yojanas
    Stellar circuit 259,890,012 yojanas
    Joint years, Saptarsi turns, ayana turns: 21600 8 3
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import lcm
    from fractions import Fraction

    # The common travelled path is a classical rule in yojanas.
    length = 324000 * 57_753_336 * 1000
    solar = Fraction(length, 4_320_000 * 1000)
    print(f"Solar circuit {float(solar):,.1f} yojanas")
    print(f"Stellar circuit {int(60*solar):,} yojanas")
    # The least common multiple repeats starting phases. It has no absolute epoch.
    sages = 27 * 100
    joint = lcm(sages, 7200)
    print(
        "Joint years, Saptarsi turns, ayana turns:",
        joint,
        joint // sages,
        joint // 7200,
    )
    assert joint == 21600 and solar * 60 == 259890012


if __name__ == "__main__":
    main()
