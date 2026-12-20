r"""Chapter 07 • Reversing mean positions and reading the clock

Separate the calendar subtraction, a strict conjunction search, a nine-angle fit
and the Ujjain conversion.

Run from any directory with Python 3.10 or newer.
    python -X utf8 07_conjunctions.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/07_conjunctions.html in the extracted folder.

07.01  Calendar day count
    d=JD_{\mathrm{reference}}-JD_{\mathrm{epoch}}=2461390.5-588465.5=1872925

    Julian dates change integer label at noon. Both calendar midnights have the same
    half-day component, which cancels in the difference.

    Use the proleptic Julian date for the ancient convention and Gregorian date for
    the modern reference. In astronomical year numbering 3102 BCE is −3101 because 1
    BCE is zero.

    Dividing the interval by 365.25 gives Julian years. Dividing by D/4,320,000 gives
    classical years. This check uses an adopted calendar origin and must be
    distinguished from searching the mean arguments.


07.02  Generating every mean lunation
    d_k=\frac{[(u_m-u_s)\bmod360^\circ]+360^\circ k}{w_m-w_s}

    At lookback d each phase is uᵢ − wᵢd. A Sun–Moon conjunction requires the
    difference to be an integer number of revolutions. Rearrange for d and choose k
    starting at zero.

    The initial difference is 81.8822351541°. Increase k until the lookback exceeds
    8,000 × 365.25 days. Each increment adds one synodic month.

    This gives 98,949 trial events in each stored model. For the Sūrya fit k = 63,423
    yields 1,872,925.196055 days. The runnable example enumerates both searches.


07.03  Scoring seven arguments
    e_i=\operatorname{wrap}_{180}\big[(u_i-u_s)-(w_i-w_s)d-b_i\big],\quad E_\infty=\max_i\lvert e_i\rvert

    Subtract the Sun’s direction and the specified tabular offset bᵢ. Define
    wrap₁₈₀(x) = ((x + 180) mod 360) − 180 in degrees to select the short difference.

    At each allowed d, compute all seven errors. Use the largest absolute error so
    one poor agreement cannot be hidden by averaging. Choose the trial giving the
    smallest such maximum.

    The Sūrya winner still misses by up to 8.83006°. Both models round to the same
    day while giving different continuous times. A zero date discrepancy at day
    resolution is not an exact angular conjunction.


07.04  From orbital elements to phase
    u=(\Omega+\omega+M_a)\bmod360^\circ,\quad r=\frac{a(1-e^2)}{1+e\cos\nu}

    Longitude of the ascending node Ω plus argument of periapsis ω gives the
    orientation of periapsis. Add mean anomaly Mₐ to obtain the mean-longitude proxy.
    Reverse the Earth–Moon barycentre direction by 180° for the mean Sun.

    For the separate geometric check use true anomaly ν. The ellipse has semilatus
    rectum a(1−e²). Divide by 1 + e cos ν for distance. Project the in-plane
    direction u′ = ω + ν as Ω + atan2(cos i sin u′, cos u′).

    The supplied Horizons snapshot is JD 2461390.0 TDB. It precedes the other date’s
    midnight by about half a day. Mixing the two reference instants changes the
    resulting date.


07.05  Fitting an unknown origin
    \delta d=\frac{\sum_i (w_i-\bar w)(b_i-\bar b)}{\sum_i(w_i-\bar w)^2},\qquad \mathrm{RMS}=\sqrt{\sum_i e_i^2/n}

    In this fit b denotes a locally unwrapped residual at a trial crossing. Minimize
    the sum of squared bᵢ − wᵢ δd − c. Differentiating in c yields c = mean(b) −
    mean(w) δd.

    Substitute that intercept and differentiate in δd. The remaining linear equation
    gives the displayed projection. Refit on other winding branches, since this
    quadratic only holds before the wrap changes. Equal rates would make time and
    origin inseparable.

    The nine-angle Horizons run gives 1,872,924.583020 days, an origin of 22.87008°
    and RMS 4.89961°. Its search allows 432,000 classical years and fits a different
    objective from the strict seven-angle run.


07.06  Ujjain mean time
    JD_{\mathrm{local}}=JD_{\mathrm{TT}}+\frac{L_E/15-\Delta T}{86400}

    Here Lᴇ is east longitude in arcseconds. Earth turns 15 angular seconds per mean
    solar second, so 75°46′03″ gives 272,763/15 = 18,184.2 seconds east of UT1.

    Approximate the stored TDB value by TT for this check. With ΔT = TT − UT1,
    subtract the extrapolated offset. The adopted polynomial −20 + 32((y−1820)/100)²
    at y = −3100.875 gives 77,468.03445 seconds.

    From JD 588465.4169802144, adding the net correction yields about 05:32:23 on 17
    February 3102 BCE Julian. Alternative stored trends give 05:14:32 and 05:53:52.
    The spread illustrates model dependence.


07.07  Converting calendar fields to a Julian day
    J=d+\left\lfloor\frac{153m+2}{5}\right\rfloor+365y+\lfloor y/4\rfloor-32083

    For a Julian calendar date with year Y in astronomical numbering and month M, set
    a = floor((14−M)/12), y = Y + 4800 − a and m = M + 12a − 3. This starts the
    arithmetic year in March so a leap day comes last.

    Count 365 days for each year and one leap day in four. The grouped 153-day blocks
    reproduce the month lengths. The constant aligns the count with Julian day
    numbering. For Gregorian dates add −floor(y/100) + floor(y/400) and replace
    −32083 with −32045.

    J labels noon. For midnight subtract 0.5. The inverse code in ujjain.py
    decomposes 1,461-day blocks and then 153-day blocks. Changing calendar rule and
    converting the time scale are separate operations.

Reference output with the supplied inputs
-----------------------------------------
    Surya: 98,949 events, 1,872,925.196055 days, worst 8.83006 deg
    Bhaskara: 98,949 events, 1,872,924.822283 days, worst 18.30911 deg
    Ujjain, separate fit 05:32:23
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # This is a complete strict seven-angle enumeration. The arrays below
    # reproduce the first seven entries in inputs.json, in the order Sun,
    # Moon, Mars, Mercury, Jupiter, Venus, Saturn. Each count is per kalpa.
    u = (
        264.279774418892,
        346.16200957294495,
        114.81317743635736,
        223.3751053232554,
        132.427800696379,
        115.75591683504535,
        19.483660640674998,
    )
    models = [
        (
            "Surya",
            1577917828000,
            [
                4320000000,
                57753336000,
                2296832000,
                17937060000,
                364220000,
                7022376000,
                146568000,
            ],
            [0] * 7,
        ),
        (
            "Bhaskara",
            1577916450000,
            [
                4320000000,
                57753300000,
                2296828522,
                17936998984,
                364226455,
                7022389492,
                146567298,
            ],
            [
                0,
                0,
                359 * 3600 + 3 * 60 + 50,
                357 * 3600 + 24 * 60 + 29,
                359 * 3600 + 27 * 60 + 36,
                358 * 3600 + 42 * 60 + 14,
                358 * 3600 + 46 * 60 + 34,
            ],
        ),
    ]
    for label, days, rev, target_seconds in models:
        w = [360 * (r - rev[0]) / days for r in rev]
        a = [phase - u[0] - b / 3600 for phase, b in zip(u, target_seconds)]
        # Every integer k gives exactly one Sun–Moon crossing in this mean model.
        k = 0
        best = (float("inf"), 0)
        while True:
            d = (a[1] + 360 * k) / w[1]
            if d > 8000 * 365.25:
                break
            # Compare worst discrepancies on the shortest signed branch.
            score = max(abs((b - v * d + 180) % 360 - 180) for b, v in zip(a, w))
            best = min(best, (score, d))
            k += 1
        print(f"{label}: {k:,} events, {best[1]:,.6f} days, worst {best[0]:.5f} deg")
        assert k == 98949 and round(best[1]) == 1872925
    # The local clock uses a different reference snapshot and a nine-phase fit.
    # Work in seconds from Julian calendar midnight to avoid a noon offset.
    dt = -20 + 32 * ((-3100.875 - 1820) / 100) ** 2
    east = (75 * 3600 + 46 * 60 + 3) / 15
    clock = round(((588465.4169802144 + 0.5) % 1) * 86400 - dt + east) % 86400
    print(f"Ujjain, separate fit {clock//3600:02}:{clock//60%60:02}:{clock%60:02}")


if __name__ == "__main__":
    main()
