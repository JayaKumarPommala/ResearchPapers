r"""Chapter 11 • Dhruva and the moving sky

Use a rotating frame to separate daily rotation, orbital progression and
positional symmetry.

Run from any directory with Python 3.10 or newer.
    python -X utf8 11_wheel.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/11_wheel.html in the extracted folder.

11.01  A rotating reference frame
    N_{\mathrm{west}}=N_\star-N_i,\quad t_{27}=\frac{D}{27\lvert N_i\rvert}

    Measure the common turn westward and a body’s own longitude eastward. Adding
    signed rotations gives the difference when both are projected onto one circle.

    For the Sun the difference is D turns in D days. In the stellar frame, a single
    station is 1/27 turn. Divide by the magnitude of the body’s turns per day to
    obtain the station time.

    For Mars use 2,296,832 turns in D days to get about 25.444 days per station. A
    negative count increases the net westward motion. Inclined reference planes
    require a rotation in three dimensions.


11.02  What the factor sixty determines
    C_\star=60C_\odot=259{,}890{,}012,\quad \frac{T_\star}{T_\odot}=60\frac{v_\odot}{v_\star}

    Apply the textual multiplier to 4,331,500.2 yojanas. This is a ratio of lengths.
    A travel time for a particular path is its length divided by speed.

    Divide the two path-time equations. The factor 60 survives alone only if the
    speeds are equal. Here T denotes travel around these assigned paths, distinct
    from the observed daily rotation.

    The solar apsidal period comes from another count, K/387 ≈ 11.163 million years.
    Treating the circumference multiplier as that apsidal or Galactic period would
    mix different inputs.


11.03  Reversed pairs of stations
    f(i)=27-i,\quad f(f(i))=i,\quad i+f(i)=27

    With Abhijit at index zero, the 28 labels run from 0 through 27. Reflecting the
    ordered list sends the first item to the last and the second to the next-to-last.

    The map is its own inverse. A fixed point would require i = 13.5, impossible for
    an integer. Hence 28 distinct positions form fourteen pairs.

    The six named pairs and eight reconstructed rib pairs have the same index sum by
    construction. This proves the indexing property alone. The fourteen positions of
    chapter 17 follow another list.


11.04  Classical latitude approximation
    \beta_{\mathrm{Moon}}=I\sin(\lambda-\Omega),\qquad \beta_{\mathrm{planet}}=I\sin(a-\Omega)/h

    In a plane inclined by I the vertical component varies with the sine of the angle
    from the node Ω. For small inclinations the latitude is approximately linear in
    I.

    Use the corrected lunar longitude for λ. The comparison code uses the corrected
    orbital argument a for each planet and divides by the normalized resultant
    distance h from the fast correction. The mean descending node is the ascending
    node plus 180°.

    The model takes I in degrees and uses a dimensionless sine. It is an
    approximation to sky latitude. For exact angular separation the comparison uses
    the spherical identity in chapter 14.


11.05  A near-sixty-year comparison
    t_J=5M/N_J,\quad t_S=2M/N_S,\quad t_{JS}=3M/(N_J-N_S)

    Use Jupiter’s 364,220 and Saturn’s 146,568 mean revolutions per mahāyuga. Divide
    M by each count to obtain a sidereal period in classical years.

    Multiply by five and two, respectively. Subtracting their counts gives the
    relative turn count. Use three relative turns to obtain the third quantity.

    The three values are about 59.30, 58.95 and 59.54 years. These are near one
    another but distinct. The length multiplier in the stellar-circuit rule is a
    separate statement.

Reference output with the supplied inputs
-----------------------------------------
    Sun +0.985603 deg/day   13.528 days/station   1,577,917,828 net turns
    Moon +13.176352 deg/day   1.012 days/station   1,524,484,492 net turns
    Mars +0.524019 deg/day   25.444 days/station   1,579,940,996 net turns
    Node -0.052985 deg/day   251.644 days/station   1,582,470,066 net turns
    First and last pairs: (0, 27) (13, 14)
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # Positive counts progress eastward relative to the stellar wheel.
    # Subtract them from westward stellar rotations to get net motion.
    N = 1582237828
    D = 1577917828
    for name, n in [
        ("Sun", 4320000),
        ("Moon", 57753336),
        ("Mars", 2296832),
        ("Node", -232238),
    ]:
        print(
            name,
            f"{360*n/D:+.6f} deg/day   {D/(27*abs(n)):.3f} days/station   {N-n:,} net turns",
        )
    # Reversing a list pairs positions without fixing their angular widths.
    pairs = [(i, 27 - i) for i in range(14)]
    print("First and last pairs:", pairs[0], pairs[-1])
    assert sorted(v for pair in pairs for v in pair) == list(range(28))


if __name__ == "__main__":
    main()
