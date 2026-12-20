r"""Chapter 10 • Meṣādi and the stellar reference

Recover a candidate longitude origin from stars without fitting the planetary
cluster.

Run from any directory with Python 3.10 or newer.
    python -X utf8 10_mesadi.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/10_mesadi.html in the extracted folder.

10.01  Reading a coded position
    b=\frac{800j+10c}{60}\ \mathrm{deg}

    Use j complete stations and an intra-station code c. A circle of 21,600′ divided
    into 27 gives 800′ per station. Each code step contributes 10′.

    Citrā gives (13 × 800 + 40 × 10)/60 = 180°. Revatī gives (26 × 800 + 79 × 10)/60
    = 359°50′.

    Subtract b from the observed direction in the chosen coordinate convention.
    Revatī is near the wrap, so reduce the difference before comparing origins.


10.02  The hour-circle intersection
    p=\operatorname{atan2}(\sin\alpha,\cos\alpha\cos\varepsilon)

    A point on the ecliptic has ecliptic coordinates (cos p, sin p, 0). Rotate around
    the common x-axis by the obliquity ε. Its equatorial x and y are cos p and sin p
    cos ε.

    Points on the same hour circle have the same right ascension α. Thus tan α = tan
    p cos ε. Solve for p with atan2 to preserve the quadrant, including near 90°.

    For Citrā take mean α = 201.298251448° and ε = 23.439279444°. The intersection
    gives 203.021188379°. Subtract 180° for 23.021188379°. For Revatī the same
    procedure yields 20.13119°.


10.03  Direct ecliptic longitude and alternative tilts
    \lambda=\operatorname{atan2}(y\cos\varepsilon+z\sin\varepsilon,x),\qquad \varepsilon_J=\arcsin(1397/3438)

    For the star itself, rotate the equatorial direction back to the ecliptic. Its z
    component contributes. The polar construction instead uses the intersection of a
    meridian with the ecliptic.

    For the hybrid case divide the maximum classical sine length by the Jyā radius to
    obtain sin ε. Inverting gives 23.97518°. Repeat the hour-circle calculation with
    this tilt or 24°.

    Citrā gives 23.84136° by direct ecliptic projection, 23.10601° with the Jyā tilt
    and 23.11000° with the nominal tilt. These differences measure choices of
    geometry.


10.04  A dated zero on one branch
    A(2000)=\frac{(2000-499)\cdot54}{3600}=22.515^\circ

    Assume a zero in 499 CE and a forward slope of 54 arcseconds per year. The
    elapsed 1,501 years lie inside the 1,800-year rising branch.

    Multiply by the branch slope and divide by 3,600 arcseconds per degree. Use the
    folded expression from chapter 5 beyond a reversal.

    The starting year is a separate convention. Proximity to a planetary midpoint
    does not derive that year.

Reference output with the supplied inputs
-----------------------------------------
    Citra at tilt 23.439279: origin 23.021188 deg
    Citra at tilt 23.975182: origin 23.106010 deg
    Citra at tilt 24.000000: origin 23.109996 deg
    Revati at tilt 23.439279: origin 20.131190 deg
    Revati at tilt 23.975182: origin 20.206830 deg
    Revati at tilt 24.000000: origin 20.210385 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import atan2, asin, sin, cos, radians, degrees

    # These are the mean right ascensions after the frame transformation
    # in origins.py. The coded positions refer to completed sectors.
    for star, ra, j, c in [
        ("Citra", 201.2982514480107, 13, 40),
        ("Revati", 18.432868058821377, 26, 79),
    ]:
        b = (800 * j + 10 * c) / 60
        for eps in [23.439279444444445, degrees(asin(1397 / 3438)), 24]:
            # atan2 retains the quadrant. Wrap the origin difference at ±180°.
            a = radians(ra)
            p = degrees(atan2(sin(a), cos(a) * cos(radians(eps)))) % 360
            delta = (p - b + 180) % 360 - 180
            print(f"{star} at tilt {eps:.6f}: origin {delta:.6f} deg")
            assert 20 < delta < 24


if __name__ == "__main__":
    main()
