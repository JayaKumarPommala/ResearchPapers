r"""Chapter 09 • The narrowest planetary arc

Find the tightest cluster without choosing its centre in advance.

Run from any directory with Python 3.10 or newer.
    python -X utf8 09_narrowest_arc.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/09_narrowest_arc.html in the extracted folder.

09.01  Cutting a circle at its largest gap
    g_i=x_{i+1}-x_i,\quad x_{n+1}=x_1+360^\circ,\quad W=360^\circ-\max_i g_i

    Reduce all longitudes to a single turn and sort them. Include the gap across
    zero. An empty interval can be removed without losing any member of the set.

    A shorter covering arc would require a larger empty gap, contradicting the
    maximum. Begin the arc at the first point after the largest gap. Its midpoint is
    that start plus W/2, reduced modulo 360°.

    For 359°, 0° and 1° the width is 2°. In the seven-argument fit it is 14.049420°,
    giving a midpoint 23.151834° and a smallest possible maximum radius of 7.024710°
    at that instant.


09.02  Why pair crossings are sufficient
    d_{ij,k}=\frac{u_i-u_j+360^\circ k}{w_i-w_j}

    Equal directions require (uᵢ−uⱼ)−(wᵢ−wⱼ)d to be a multiple of 360°. Choosing the
    sign of the integer k gives the expression shown. Pairs with equal rates do not
    create isolated crossings.

    Between successive crossings the cyclic order stays fixed. Each gap is affine in
    d. Its maximum over the interval is reached at an endpoint. Taking the largest of
    those maxima preserves that property.

    Enumerate integer k values inside the search window and include the two
    endpoints. The free seven-body calculation tests 787,728 candidates. Nonlinear
    true-position trajectories need a different search.


09.03  Circular mean and chord loss
    Z=\frac1n\sum_j e^{i x_j},\quad c=\arg Z,\qquad L_{\min}=2-2\lvert Z\rvert

    Use radians inside the complex exponential. The circular mean is atan2 of the sum
    of sines and the sum of cosines. It is undefined when the resultant is zero.

    Expand each squared distance between a unit direction and a trial unit vector at
    c. Averaging gives 2 − 2 Re(exp(−ic) Z). Choosing c along Z maximizes the real
    part.

    The seven-argument mean is 23.712894°, about 0.56106° from the midpoint. The mean
    uses every point. The minimum enclosing arc depends on its extremes. Removing
    Venus moves the fixed-time midpoint to 24.70429°.

Reference output with the supplied inputs
-----------------------------------------
    Width 14.049420   midpoint 23.151834   circular mean 23.712894 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    import math

    # Start from the stored winning epoch. The full compare.py repeats
    # the search over every order change. Here we check its geometry.
    x = [
        24.67915132222697,
        30.176543947309256,
        25.951738003990613,
        19.645023721270263,
        19.23202779260464,
        16.12712396075949,
        30.17654394483543,
    ]

    def covering(points):
        """Return the width and midpoint in degrees, including the gap across zero."""
        v = sorted(a % 360 for a in points)
        gaps = [b - a for a, b in zip(v, v[1:] + [v[0] + 360])]
        i = gaps.index(max(gaps))
        width = 360 - gaps[i]
        return width, (v[(i + 1) % len(v)] + width / 2) % 360

    width, mid = covering(x)
    # The vector average and the midpoint solve different optimization problems.
    angles = list(map(math.radians, x))
    mean = (
        math.degrees(
            math.atan2(sum(map(math.sin, angles)), sum(map(math.cos, angles)))
        )
        % 360
    )
    print(f"Width {width:.6f}   midpoint {mid:.6f}   circular mean {mean:.6f} deg")
    assert covering([359, 0, 1]) == (2, 0)
    assert abs(mid - 23.151834) < 1e-6


if __name__ == "__main__":
    main()
