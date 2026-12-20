r"""Chapter 15 • The Galactic orbit test

Ask whether a single physical orbit and a single starting point predict both
target angles.

Run from any directory with Python 3.10 or newer.
    python -X utf8 15_orbit.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/15_orbit.html in the extracted folder.

15.01  Plane, pole and centre
    b=\arcsin(\mathbf p\cdot\mathbf g),\qquad d_c=\arccos(\mathbf p\cdot\mathbf c)

    Use unit vectors p for the moving pole, g for Galactic north and c for the centre
    direction. The dot products first measure cosines of separations.

    Latitude above the plane is the complement of the separation from g. The angle
    from the centre remains an ordinary separation. Use the same reference frame for
    all three vectors.

    For 2026 the latitude is 26.987° and the centre is 119.024° away. Being near a
    band would not establish alignment with a particular point along it.


15.02  Fitting astrometric motion
    \hat x=\arg\min_x\Vert W^{1/2}(Ax-y)\Vert ^2,\quad C=(A^T W A)^{-1}

    Stack east and north offsets. Fit one intercept and slope for each coordinate and
    one shared coefficient multiplying the two Earth-parallax projections. A row
    receives weight 1/σ².

    Divide each row and observation by σ. A least-squares solver finds the
    coefficients. Rotate the two slopes to Galactic coordinates with a tangent-plane
    matrix Q. Rotate their covariance as Q Cᵥ Qᵀ.

    The bundled 26-epoch refit gives 6.365998 ± 0.017176 mas/year in longitude. The
    later orbit input uses the separately reported combined magnitude 6.391. These
    are distinct inputs.


15.03  From proper motion to tangential speed
    v_t=4.74047\,\mu R,\qquad P_{\mathrm{inst}}=1296/\mu\ \mathrm{Myr}

    An angle of 1 mas at 1 kpc corresponds to 1 AU. Dividing an AU in kilometres by a
    Julian year in seconds gives about 4.74047 km/s. Use μ in mas/year and R in kpc.

    At R = 8.2759 and μ = 6.391 the tangential speed is about 250.73 km/s. A full
    circle has 1,296,000,000 mas. Divide by the rate and by one million.

    The local constant-rate equivalent is about 202.8 Myr. At that rate 28.4877″
    takes roughly 4,457.47 years. The rate changes as the radius changes, so a full
    integrated turn has a different duration.


15.04  Central-force evolution
    h=R^2\dot\phi=Rv_t,\quad \dot\phi=h/R^2,\quad \ddot R=h^2/R^3-V_c(R)^2/R

    For an axisymmetric planar force the azimuthal torque vanishes. Specific angular
    momentum h is constant. The radial component of acceleration in polar coordinates
    is R̈ − Rφ̇².

    The radial gravity that supports a circular orbit at speed Vc is −Vc²/R. Equate
    the accelerations and substitute h/R². For kpc and Myr multiply each km/s speed
    by 31,557,600 × 10⁶ / (3.08567758 × 10¹⁶).

    The adopted rotation curve is linearly interpolated in the shared-start test.
    Integrate R, radial speed and unwrapped φ together. Halving or reducing the time
    step tests numerical sensitivity. The example implements an independent
    fourth-order Runge–Kutta integration.


15.05  Force normalization in the three-component check
    m(x)=\ln(1+x)-\frac{x}{1+x},\quad h_z=\sqrt{z^2+b^2}

    The earlier dimensionless comparison uses a spherical halo with enclosed profile
    m. Its derivative is x/(1+x)², so integrating the scaled radial shell term from
    zero gives this form. Divide by its value at the reference radius.

    Add a spherical bulge using the normalized lower incomplete gamma mass. The disc
    uses a softened distance squared R² + (a + h_z)². Differentiating its inverse
    square root gives the radial factor R and vertical factor z(a + h_z)/h_z, each
    divided by distance cubed.

    The weights 0.05, 0.35 and 0.60 sum to one at R = 1, z = 0. The comparison script
    checks unit inward acceleration there. This earlier scaled model and the
    empirical speed curve are distinct tests.


15.06  Radial period and mean azimuthal period
    P_\phi=\frac{2\pi(t_2-t_1)}{\phi(t_2)-\phi(t_1)},\quad e_R=\frac{R_{\max}-R_{\min}}{R_{\max}+R_{\min}}

    Take two consecutive pericentres, both crossings from negative to positive radial
    speed. The interval between them is the radial period. Divide unwrapped angular
    travel by this interval to obtain mean angular speed.

    Invert the mean speed and multiply by 2π. The adopted orbit has radial period
    177.80259 Myr and azimuthal mean 232.40480 Myr. The dimensionless radial
    excursion eᴿ compares its half-range with its midrange.

    A second estimator fits a slope to the unwrapped angle over a long baseline. Its
    slope is Σ(t−t̄)(φ−φ̄)/Σ(t−t̄)². A first turn from today need not take the mean
    period.


15.07  One starting epoch for both angles
    E(s)=\max\left(\lvert\Delta_{27}(s)-180^\circ\rvert,\lvert\Delta_{54}(s)-360^\circ\rvert\right)

    Define Δₙ(s) = φ(s + nT) − φ(s) in degrees with T = 4.3201035674 Myr per
    classical mahāyuga. A full turn must remain 360°, so do not wrap away completed
    revolutions.

    Evaluate both errors at each of 4,096 starts across one radial cycle. Select the
    smallest worst error, then refine around its neighbours. Independent start
    choices would discard the common-start prediction.

    At the refined adopted start, about 98.6844 Myr into the trajectory, the errors
    are +5.61084° and −5.61084°. Their signed sum is nearly zero while the worst
    absolute discrepancy remains 5.61084°. A close mean duration cannot eliminate it.


15.08  Numerical integration and conservation
    y_{n+1}=y_n+\frac{\Delta t}{6}(k_1+2k_2+2k_3+k_4)

    For a state satisfying y′ = f(y), use k₁ = f(y), k₂ = f(y + Δt k₁/2), k₃ = f(y +
    Δt k₂/2) and k₄ = f(y + Δt k₃). The two middle slopes evaluate different
    estimates of the midpoint.

    Integrate the slope across the step. The symmetric weights sum to one.
    Substituting Taylor expansions of these four slopes matches the first four orders
    of the exact solution for a smooth field. The chapter example compares two step
    sizes. The research run uses adaptive DOP853.

    For an independent diagnostic use the specific energy ½Ṙ² + h²/(2R²) + Φ(R), with
    Φ′(R) = Vc²/R. Differentiating and substituting the radial equation gives zero.
    Interpolation knots can limit numerical order, so inspect measured differences.


15.09  The gravitational control
    \ddot{\mathbf r}_i=\sum_{j\ne i}Gm_j\frac{\mathbf r_j-\mathbf r_i}{\Vert \mathbf r_j-\mathbf r_i\Vert ^3}

    For each attracting body form the displacement from i to j. Divide by its norm to
    obtain a unit vector and multiply by the inverse-square acceleration. Sum the
    vectors in a common inertial frame.

    The REBOUND control initializes positions and velocities in AU and days from the
    archived project’s DE421 dependency. Translate to the centre of mass, integrate
    to a negative time, subtract Earth’s position and take atan2 of projected y and
    x.

    The two tolerances test numerical stability. At the overlap epoch the saved lunar
    residual against the separate geometric ephemeris is about 22.25°. Integration
    accuracy does not address differences in physical modelling.

Reference output with the supplied inputs
-----------------------------------------
    64 steps per cycle: 180.512344 deg and 370.975437 deg
    128 steps per cycle: 180.512344 deg and 370.975437 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import degrees
    from bisect import bisect_right

    # Copied from the adopted piecewise-linear curve in test_wheel.py.
    # Radius is kpc, circular speed km/s, time million Julian years.
    radii = [
        6.58,
        7.49,
        8.48,
        9.50,
        10.52,
        11.42,
        12.50,
        13.50,
        14.46,
        15.21,
        15.88,
        17.58,
    ]
    speeds = [
        242.92,
        239.31,
        236.54,
        232.36,
        229.97,
        233.57,
        233.38,
        237.05,
        237.11,
        237,
        231.03,
        224.03,
    ]
    K = 31557600e6 / 3.0856775814913673e16
    h = 8.2759 * 250.73 * K

    def rate(state):
        """Return radial velocity, radial acceleration and unwrapped angular speed."""
        r, v, angle = state
        i = bisect_right(radii, r) - 1
        if not 0 <= i < len(radii) - 1:
            raise ValueError("Radius outside curve")
        f = (r - radii[i]) / (radii[i + 1] - radii[i])
        vc = speeds[i] + f * (speeds[i + 1] - speeds[i])
        return (v, h * h / r**3 - (vc * K) ** 2 / r, h / r**2)

    def advance(y, k, dt):
        """Shift the three state components by one trial slope."""
        return tuple(a + dt * b for a, b in zip(y, k))

    def integrate(n):
        """Take n equal steps per mahayuga. Record both target angles from one start."""
        dt = 1577917828 / 365.25 / 1e6 / n
        y = (8.2759, -11.1 * K, 0.0)
        out = []
        for i in range(1, 54 * n + 1):
            # The second midpoint uses a different slope from the first midpoint.
            a = rate(y)
            b = rate(advance(y, a, dt / 2))
            c = rate(advance(y, b, dt / 2))
            d = rate(advance(y, c, dt))
            y = advance(
                y, [(x + 2 * u + 2 * v + w) / 6 for x, u, v, w in zip(a, b, c, d)], dt
            )
            if i % (27 * n) == 0:
                out.append(degrees(y[2]))
        return out

    for n in [64, 128]:
        half, full = integrate(n)
        print(f"{n} steps per cycle: {half:.6f} deg and {full:.6f} deg")
        assert abs(half - 180.512344) < 0.0001 and abs(full - 370.975437) < 0.0001


if __name__ == "__main__":
    main()
