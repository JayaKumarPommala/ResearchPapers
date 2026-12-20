r"""Chapter 17 • Fourteen positions of Śiśumāra

Test the four tail stars independently from the more uncertain outline.

Run from any directory with Python 3.10 or newer.
    python -X utf8 17_tail_stars.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/17_tail_stars.html in the extracted folder.

17.01  A circumpolar star
    h_{\min}=\phi+\delta-90^\circ=\phi-d

    For a northern star let d = 90° − δ. At lower culmination the hour angle is 180°.
    Insert cos H = −1 into the altitude relation of chapter 18.

    The resulting sine is −cos(φ + δ). For northern latitude and northern declination
    the physical altitude branch is φ + δ − 90°. A positive value places the star
    above a level geometric horizon throughout its daily circle.

    The limiting tail star is at d = 15.986659°. At 17° N the minimum altitude is
    1.013341°. Geometric clearance can be smaller than terrain or extinction effects.


17.02  Exactly four or at least four
    \max_{i\in T} d_i<\phi<\min_{j\notin T}d_j

    To keep all four tail stars T above the horizon, latitude must exceed the largest
    of their distances. This is sufficient for at least those four.

    For every other member to set, each remaining distance must exceed latitude. Take
    the smallest remaining distance as the upper limit. Exclude Sunīti because she
    lies outside the fourteen-role list.

    The illustrative outline gives 15.987° to 19.129° N. The upper limit moves if the
    tentative body assignments change. Equality gives a grazing horizon and is
    excluded by the strict test.


17.03  Projection and shape checks
    x=d\frac{\mathbf s\cdot\mathbf e}{\sin d},\qquad y=d\frac{\mathbf s\cdot\mathbf u}{\sin d}

    Project a reference star onto the pole’s tangent plane and normalize it to obtain
    e. A perpendicular unit vector u fixes the orientation. The tangent projection of
    s has length sin d.

    Divide both components by sin d and multiply by angular radius d. Then √(x²+y²) =
    d. At the pole assign the origin by continuity. Distances between two off-centre
    points require the original spherical formula.

    Fourteen points make 14 × 13 / 2 = 91 unordered pairs. The largest endpoint
    separation change between 3102 and 2626 BCE is about 5.36′. A shared rotation
    cancels by chapter 12.

Reference output with the supplied inputs
-----------------------------------------
    Exactly-four latitude band 15.986659 to 19.129265 deg N, endpoints excluded
    15 N   2 never set   lowest tail altitude -0.986659 deg
    17 N   4 never set   lowest tail altitude 1.013341 deg
    23 N   7 never set   lowest tail altitude 7.013341 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # These are the fourteen polar distances from roles.csv, in body order.
    # The extra Suniti row is intentionally excluded from the four-star test.
    d = [
        32.004302,
        28.631239,
        28.007455,
        32.295224,
        19.129265,
        29.452494,
        30.790402,
        23.913491,
        22.768223,
        20.690023,
        15.986659,
        15.615679,
        10.917938,
        0.097647,
    ]
    low = max(d[-4:])
    high = min(d[:-4])
    print(
        f"Exactly-four latitude band {low:.6f} to {high:.6f} deg N, endpoints excluded"
    )
    for lat in [15, 17, 23]:
        print(
            f"{lat} N   {sum(x<lat for x in d)} never set   lowest tail altitude {lat-low:.6f} deg"
        )
    assert low < 17 < high
    assert len(d) * (len(d) - 1) // 2 == 91


if __name__ == "__main__":
    main()
