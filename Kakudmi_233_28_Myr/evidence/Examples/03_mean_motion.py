r"""Chapter 03 • From elapsed time to angular position

Keep civil days, stellar turns and angular units separate while deriving the
mean rates.

Run from any directory with Python 3.10 or newer.
    python -X utf8 03_mean_motion.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/03_mean_motion.html in the extracted folder.

03.01  Dividing a turn
    C=360^\circ=21{,}600^{\prime}=1{,}296{,}000^{\prime\prime}

    Each degree contains sixty arcminutes. Each arcminute contains sixty arcseconds.
    The conversion is multiplication when moving to smaller units.

    A stellar day has 60 nāḍīs of 360 prāṇas. Dividing 21,600 arcminutes by 21,600
    prāṇas gives 1 arcminute per prāṇa. Dividing 360° by 60 gives 6° per nāḍī.

    These are angular advances on the daily stellar circle. An arcsecond of angle
    needs a specified rate before it can be expressed as elapsed time.


03.02  Signed mean motion
    w_i=360^\circ N_i/D,\qquad \lambda_i(d)=(\lambda_{i,0}+w_i d)\bmod360^\circ

    One signed count N over D days means N/D turns per day. Multiplication by 360
    converts to degrees per day.

    Multiply by elapsed days and add a starting angle in the same frame. Retain the
    sign of a retrograde node. Reduce the result after addition.

    For the Sun use N = 4,320,000 and D = 1,577,917,828. This gives 0.985602655° per
    day and D/N = 365.25875648 days per classical year. Reverse time by replacing d
    with −d.


03.03  The sidereal day
    D=N_{\star}-N_{\odot},\qquad T_{\star}=86{,}400\,D/N_{\star}

    Across a solar revolution Earth must turn once more relative to the stars than
    relative to the Sun. The recorded counts give 1,582,237,828 − 4,320,000 civil
    days.

    The duration of all D civil days is 86,400 D seconds. Divide by the number of
    stellar turns, not by the number of solar turns.

    The result is 86,164.1012 seconds, or 23 h 56 min 4.10 s. Dividing this by 21,600
    gives the duration of a prāṇa under this day convention.


03.04  Relative motion and tithi
    P_{ij}=\frac{D}{\lvert N_i-N_j\rvert},\qquad t_{\mathrm{tithi}}=\frac{P_{\mathrm{Moon,Sun}}}{30}

    Subtract two mean angular velocities to cancel their common frame. A relative
    turn accumulates when the difference reaches 360° in magnitude.

    Divide 360° by the absolute relative rate and cancel 360°. A thirtieth of this
    relative turn is 12°.

    The mean lunar month gives about 0.984353 day per tithi. If the rates coincide
    there is no isolated repeat. A true-position tithi can vary in duration.


03.05  Jyā and Koṭijyā by linear interpolation
    J(x)=J_i+f(J_{i+1}-J_i),\quad i=\lfloor x/3.75^\circ\rfloor,\quad f=x/3.75^\circ-i

    A quadrant has 90 × 60 = 5,400 arcminutes. Divide by 24 to obtain 225′ per step.
    Reduce the signed argument to its first-quadrant magnitude. The stored radius is
    3,438.

    Use the two neighbouring sine lengths. At 5° the fraction is 1/3 and the estimate
    is 225 + (449 − 225)/3 = 299.6667. At exactly 90° return the final entry. Restore
    the sine sign and use J(90°−x) for the cosine length.

    Divide by 3,438 for a normalized sine. For the inverse, interchange the table
    axes. An interpolated table can be internally invertible while differing from
    continuous trigonometry.


03.06  Manda and śīghra corrections
    r=\frac{a+(b-a)\lvert s\rvert}{360},\quad m=\arcsin(rs),\quad q=\arcsin\left(\frac{rs}{\sqrt{(1+rc)^2+(rs)^2}}\right)

    Here s and c are normalized sine and cosine of the relevant anomaly. Interpolate
    the two tabulated epicycle sizes a and b with the magnitude of the sine. Division
    by the full circumference gives a dimensionless fraction.

    For the manda branch the transverse displacement is rs. For the fast branch add
    the radial component rc to the unit baseline and use the hypotenuse as the new
    radius. Divide the transverse displacement by that radius before inversion.

    Apply the fast half correction to the mean, then the slow half correction to this
    estimate. Evaluate the full slow correction there and add it to the original
    mean. Finish with the full fast correction. The two routines in jya.py and the
    modern comparison use equivalent radius conventions.

Reference output with the supplied inputs
-----------------------------------------
    Stellar day 86164.101203 s
    Mean Sun 0.985602655 degrees/day
    Month 29.5305879461 days   tithi 0.98435293 days
    Jya at 5 degrees 299.666667 on radius 3438
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from fractions import Fraction as F

    # Use integral turn counts to avoid subtracting rounded daily speeds.
    stellar, solar, moon = 1_582_237_828, 4_320_000, 57_753_336
    days = stellar - solar
    day_seconds = F(86400 * days, stellar)
    print(f"Stellar day {float(day_seconds):.6f} s")
    print(f"Mean Sun {360*solar/days:.9f} degrees/day")
    month = F(days, moon - solar)
    print(f"Month {float(month):.10f} days   tithi {float(month/30):.8f} days")
    # First-quadrant Jyā sample. At 5 degrees the point is one third
    # of the way from table entry 1 at 3.75 to entry 2 at 7.5 degrees.
    f = (F(5) - F(15, 4)) / F(15, 4)
    j = 225 + f * (449 - 225)
    print(f"Jya at 5 degrees {float(j):.6f} on radius 3438")
    assert days == 1_577_917_828 and j == F(899, 3)


if __name__ == "__main__":
    main()
