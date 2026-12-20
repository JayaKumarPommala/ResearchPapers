r"""Chapter 18 • Saṃvatsara and seasonal crossings

Derive the sunrise test and examine how a small change of latitude changes the
inferred year.

Run from any directory with Python 3.10 or newer.
    python -X utf8 18_equinox.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/18_equinox.html in the extracted folder.

18.01  From equatorial coordinates to altitude
    \sin h=\sin\phi\sin\delta+\cos\phi\cos\delta\cos H

    Write the observer’s zenith as a unit vector at declination φ and right ascension
    equal to local sidereal angle θ. The star has right ascension α and declination
    δ.

    Their dot product is the cosine of zenith distance, which equals sin h. Expand
    the horizontal terms and combine with cos(θ−α). The hour angle is H = θ − α.

    At H = 180° this reduces to the lower culmination relation. Solving for H gives
    cos H = (sin h − sin φ sin δ)/(cos φ cos δ). Check the range before inversion.
    Values outside [−1,1] indicate no ordinary crossing.


18.02  The Sun sets the sidereal angle
    \alpha_\odot=\operatorname{atan2}(\sin L\cos\varepsilon,\cos L),\quad \delta_\odot=\arcsin(\sin L\sin\varepsilon)

    Rotate the ecliptic unit vector (cos L, sin L, 0) by ε about the x-axis. Take
    atan2 of the equatorial y and x coordinates and inverse sine of the vertical
    coordinate.

    Use the negative hour-angle root for morning and the positive root for evening.
    Form θ = α☉ + H☉. Subtract the stellar right ascension to evaluate the star at
    exactly the solar event.

    At September equinox L = 180°, the ideal Sun has α = 180° and δ = 0°. Atmospheric
    assumptions still change its hour angle. The stellar direction of crossing is
    determined separately.


18.03  The geometric equinox latitude
    \tan\phi=-\sin\alpha\cot\delta

    For geometric sunrise on the September equinox, H☉ = −90° so θ = 90°. The star’s
    hour angle is 90° − α and its cosine equals sin α.

    Set stellar altitude to zero in the first equation. Divide through by cos φ sin δ
    when nonzero. Solve for the northern latitude and check the rising branch.

    At 2800 BCE use α = 260.9389082° and δ = 72.2851561° for 19 Draconis. This gives
    about 17.50736° N for geometric centres. The usual apparent horizon uses
    different thresholds.


18.04  Finding the season directly
    a\cos L+b\sin L=C\cos(L-L_0)=\sin h_\odot

    Fix a rising or setting stellar hour angle. The corresponding sidereal angle θ
    fixes the observer’s zenith. Its dot product with the solar vector has a = cos φ
    cos θ and b = cos φ sin θ cos ε + sin φ sin ε.

    Write C = hypot(a,b) and L₀ = atan2(b,a). If C is positive and the ratio is in
    range, L = L₀ ± arccos(sin h☉/C). Select morning or evening from the sign of the
    Sun’s hour angle.

    At 17° N and 2800 BCE the rising-at-sunrise solution for 19 Draconis is
    179.47460°, about 0.52540° before the September equinox. The companion script
    reconstructs it directly.


18.05  Refraction, conditioning and visibility
    F(t,\phi,r)=h_\star(t,\phi,h_\odot)+r/60,\qquad \frac{dt}{d\phi}=-\frac{F_\phi}{F_t}

    Let r be refraction in arcminutes. With a 16′ solar radius take the solar centre
    at −(r + 16)/60 degrees and the star at −r/60 degrees. A simultaneous apparent
    crossing means F = 0.

    Differentiate F along a sequence of roots. A small time derivative makes the
    inferred epoch sensitive to latitude. With r = 34′ the dates at 16.9° and 17.1° N
    differ by 267 years, about 1,335 years per degree across this bracket.

    At 17° N the crossing year is about 2771 BCE. Around that date the star’s true
    altitude at sunrise is about −0.57°. The time below the ideal apparent horizon is
    24(1 − H₀/π) sidereal hours for a normal crossing with positive limiting hour
    angle H₀ in radians. A calculated crossing alone does not demonstrate naked-eye
    visibility.

Reference output with the supplied inputs
-----------------------------------------
    Geometric latitude 17.507363 deg N
    Sunrise longitude 179.474601 deg, equinox offset -0.525399 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import sin, cos, acos, atan2, degrees, radians, tan, atan, hypot

    # Inputs from equinoctial_latitude.csv for 19 Draconis in 2800 BCE.
    # All angles in the trigonometric expressions are in radians.
    a, d, e, f = map(radians, [260.9389082, 72.2851561, 24.0013941, 17])
    geom = degrees(atan(-sin(a) / tan(d)))
    print(f"Geometric latitude {geom:.6f} deg N")
    # Use the rising branch at the apparent stellar horizon.
    h = radians(-34 / 60)
    H = -acos((sin(h) - sin(f) * sin(d)) / (cos(f) * cos(d)))
    theta = a + H
    A = cos(f) * cos(theta)
    B = cos(f) * sin(theta) * cos(e) + sin(f) * sin(e)
    # Solve both solar longitudes, then select the morning one.
    L0 = atan2(B, A)
    D = acos(sin(radians(-50 / 60)) / hypot(A, B))
    for L in [L0 + D, L0 - D]:
        alpha = atan2(sin(L) * cos(e), cos(L))
        if sin(theta - alpha) < 0:
            longitude = degrees(L) % 360
            print(
                f"Sunrise longitude {longitude:.6f} deg, equinox offset {longitude-180:+.6f} deg"
            )
            assert abs(longitude - 179.4746) < 0.0001
    assert abs(geom - 17.50736) < 0.0001


if __name__ == "__main__":
    main()
