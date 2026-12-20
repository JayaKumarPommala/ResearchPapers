r"""Chapter 08 • The 5828 and 2230 BCE intervals

Explain the three-minute discrepancy with integer arithmetic and test what
actually repeats.

Run from any directory with Python 3.10 or newer.
    python -X utf8 08_lunar_month.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/08_lunar_month.html in the extracted folder.

08.01  Synodic month as a fraction
    P=\frac{1577917828}{57753336-4320000}=\frac{394479457}{13358334}\ \mathrm{d}

    The Moon gains 53,433,336 revolutions on the Sun in one mahāyuga. Divide the
    total days by that relative count.

    Cancel the gcd of four. The resulting 29.5305879461 days per month is a mean
    period. When subtracting two conjunction times from chapter 7 the starting phase
    cancels.

    The difference between indices 97,129 and 63,423 is 33,706. Multiplying by the
    exact fraction prevents a rounded month length from dominating the final seconds.


08.02  Distance to a whole day
    \epsilon_s=86400\,[kP-\operatorname{round}(kP)]

    First compute the continuous gap for k = 33,706. This gives 995,357.9973102934
    days. Its closest integer is 995,358.

    Subtract before conversion to seconds. The signed discrepancy is −232.39066
    seconds, or about 3 min 52.39 s short. The 10,796-month interval gives
    318,812.227466 days.

    The calendar midnights and the fitted events answer different questions. The
    earlier Sūrya solution has a worst seven-angle mismatch of 130.67° despite its
    near-integer day count.


08.03  First exact whole-day recurrence
    P=p/q,\quad \gcd(p,q)=1\ \Longrightarrow\ kP\in\mathbb{Z}\ \Leftrightarrow\ q\mid k

    For the product kp/q to be an integer, q must divide kp. Coprimality means p
    cannot supply a missing factor of q.

    The smallest positive k therefore equals q = 13,358,334 mean months. At that
    point the elapsed day count is the numerator 394,479,457.

    This is a rational-calendar recurrence. It supplies no guarantee that a planetary
    or stellar direction also repeats.

Reference output with the supplied inputs
-----------------------------------------
    33,706 months   995,357.99731029 days   -232.3907 s
    10,796 months   318,812.22746579 days   +19653.0443 s
    13,358,334 months   394,479,457.00000000 days   +0.0000 s
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from fractions import Fraction as F

    # Keep the synodic month as a fraction. Rounding a single month
    # to six decimals can bias a multi-millennial gap by many minutes.
    period = F(1577917828, 57753336 - 4320000)
    for count in [97129 - 63423, 10796, period.denominator]:
        days = count * period
        residual = (days - round(days)) * 86400
        print(
            f"{count:,} months   {float(days):,.8f} days   {float(residual):+.4f} s"
        )
    assert (period * period.denominator).denominator == 1
    assert round(period * 33706) == 995358


if __name__ == "__main__":
    main()
