r"""Chapter 06 • Two classical Kali configurations

Reconstruct the tabular angles without discarding the slow arguments or the
convention for the lunar node.

Run from any directory with Python 3.10 or newer.
    python -X utf8 06_kali_angles.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/06_kali_angles.html in the extracted folder.

06.01  Integer reduction before angular conversion
    \lambda=360^\circ\frac{(N E)\bmod K}{K}

    Here N is the number of revolutions per kalpa, E is elapsed years from the
    model’s own origin and K = 4,320,000,000 years. N E / K counts completed and
    partial turns.

    Only the fractional turn controls longitude. Compute the integer remainder first
    to avoid reducing a very large floating-point angle. Use E = 1,955,880,000 for
    Sūrya and 1,972,944,000 for Bhāskara in the stored model.

    For 387 solar apsidal turns and the first E the angle is 77.13°. The second model
    uses 480 and yields 77.76°. Both are independent of the mean Sun’s zero.


06.02  The parity rule
    \Delta\lambda=360^\circ N_M\frac{3+2}{10}\equiv180^\circ(N_M\bmod2)

    Tretā plus Dvāpara spans half a mahāyuga. An argument completing an integer Nₘ
    revolutions in one such cycle advances Nₘ/2 turns.

    Even counts supply whole turns. An odd count adds a half-turn. The seven
    principal Sūrya means have even counts. The lunar apogee has 488,203 and changes
    from 270° to 90°.

    The solar apse has a fractional count per mahāyuga, so this shortcut cannot
    replace the full kalpa calculation. The starting directions are model inputs.


06.03  DMS and westward travel
    s=\operatorname{round}(3600\lambda)\bmod1296000,\qquad \lambda_E=(-\lambda_W)\bmod360^\circ

    Convert the whole angle to seconds and round once. Divide by 3,600 to get whole
    degrees, then divide the remainder by 60 to obtain minutes and seconds.

    For the Bhāskara node the printed travelled arc is 153°12′58″. Subtract it from a
    full turn to express the same displacement as an east-positive angle.

    The complement is 206°47′02″ at the displayed precision. A sign conversion
    changes which target is compared. Record the convention before fitting.

Reference output with the supplied inputs
-----------------------------------------
    Surya Sun Moon Mars Mercury Jupiter Venus Saturn SunAp MoonAp Node
    0.00000 0.00000 0.00000 0.00000 0.00000 0.00000 0.00000 77.13000 90.00000 180.00000
    East-positive node: 180.000000 deg
    Bhaskara Sun Moon Mars Mercury Jupiter Venus Saturn SunAp MoonAp Node
    0.00000 0.00000 359.06400 357.40800 359.46000 358.70400 358.77600 77.76000 125.49600 153.21600
    East-positive node: 206.784000 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    # Two model-specific elapsed counts. Retain integers through the
    # modulo operation so the discarded full turns cannot affect precision.
    K = 4_320_000_000
    pairs = [
        (
            "Surya",
            1955880000,
            [
                4320000000,
                57753336000,
                2296832000,
                17937060000,
                364220000,
                7022376000,
                146568000,
                387,
                488203000,
                -232238000,
            ],
        ),
        (
            "Bhaskara",
            1972944000,
            [
                4320000000,
                57753300000,
                2296828522,
                17936998984,
                364226455,
                7022389492,
                146567298,
                480,
                488105858,
                -232311168,
            ],
        ),
    ]
    for name, elapsed, counts in pairs:
        # Absolute values reproduce the printed node convention only.
        result = [(abs(n) * elapsed % K) * 360 / K for n in counts]
        print(name, "Sun Moon Mars Mercury Jupiter Venus Saturn SunAp MoonAp Node")
        print(" ".join(f"{x:.5f}" for x in result))
        print(f"East-positive node: {(-result[-1])%360:.6f} deg")
        assert result[:2] == [0, 0]


if __name__ == "__main__":
    main()
