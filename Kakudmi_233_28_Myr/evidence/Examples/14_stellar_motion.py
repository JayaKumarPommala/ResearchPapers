r"""Chapter 14 • Finding the stars nearest the poles

Build a star vector, propagate its motion and locate each entrance and exit from
the chosen polar cap.

Run from any directory with Python 3.10 or newer.
    python -X utf8 14_stellar_motion.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/14_stellar_motion.html in the extracted folder.

14.01  A position and its two tangents
    \mathbf s_0=(\cos\delta\cos\alpha,\cos\delta\sin\alpha,\sin\delta)

    Convert catalogue right ascension from hours to degrees by multiplying by 15.
    Convert both angular coordinates to radians for trigonometry. Project a unit
    direction onto the equatorial plane, where its radius is cos δ.

    Differentiate with respect to α and normalize to obtain the east tangent (−sin α,
    cos α, 0). Differentiating in δ gives (−cos α sin δ, −sin α sin δ, cos δ).

    The tangents and the direction are mutually perpendicular. The catalogue’s
    eastward proper motion already includes cos δ. Multiplying by it again would
    distort the high-declination sample.


14.02  Rectilinear stellar propagation
    \mathbf v=\mu_{\alpha *}\mathbf e_\alpha+\mu_\delta\mathbf e_\delta+(v_r/d)\mathbf s_0,\quad \mathbf s(t)=\frac{\mathbf s_0+\tau\mathbf v}{\Vert \mathbf s_0+\tau\mathbf v\Vert }

    Set τ = t − 2000 Julian years. Convert milliarcseconds per year to radians per
    year by multiplying by π/(180 × 3,600,000). Divide linear radial velocity by
    distance in compatible units.

    For km/s and parsecs, multiply radial speed by 31,557,600 seconds per Julian year
    and divide by d × 3.08567758 × 10¹³ km. Add the tangent and radial contributions.
    Advance once and renormalize.

    The unit-length denominator removes the changing distance. A missing or
    unreliable radial term is set to zero. Long extrapolations omit acceleration,
    binaries and time-dependent brightness.


14.03  Pole separation and cap crossings
    d=\operatorname{atan2}(\Vert \mathbf p\times\mathbf s\Vert ,\mathbf p\cdot\mathbf s),\quad f(t)=d(t)-\rho

    The ERFA mean-pole routine supplies p(t). Use its negative for the southern pole.
    For normalized vectors the cross-product length is sin d and the dot product is
    cos d.

    atan2 uses both parts and avoids losing small separations when cosine rounds
    close to one. Find local maxima of the dot product, refine minima of d, then
    bracket the roots of f on either side.

    For ρ = 1° there are 91 northern passages for 80 distinct stars and 105 southern
    passages for 97. A boundary-clipped minimum need not represent the closest
    approach outside the window.


14.04  Pole motion on a cone
    \cos d=\cos^2\varepsilon+\sin^2\varepsilon\cos\Delta\psi,\qquad d\approx\sin\varepsilon\,\lvert\Delta\psi\rvert

    Place two unit pole directions at common tilt ε and longitudes separated by Δψ.
    Take their dot product. The parallel components supply cos² ε and the transverse
    components supply the cosine term.

    For small angles use cos x ≈ 1 − x²/2 on both sides. Cancelling constant terms
    and taking the positive root gives the local displacement.

    At 23.44° tilt, about 50.29″ of longitude becomes about 20″ of pole motion. The
    full model gives 20.040″ in 2026–2027. The fixed cone cannot predict the
    multi-millennial return by itself.


14.05  Separation of two sky positions
    \sin^2(d/2)=\sin^2(\Delta\beta/2)+\cos\beta_1\cos\beta_2\sin^2(\Delta\lambda/2)

    Take the dot product of two unit vectors expressed in longitude λ and latitude β.
    Use cos(β₁−β₂) to collect terms.

    Replace 1 − cos x with 2 sin²(x/2). Solve by taking the nonnegative square root
    and twice the inverse sine, clamping tiny floating-point overshoots to one.

    This is the comparison script’s spherical error. For equal zero latitudes it
    reduces to the short longitude difference. Near a pole a large longitude change
    can correspond to a small sky separation.


14.06  Numerical agreement and residuals
    e_i=\operatorname{wrap}_{180}(x_i-y_i),\qquad {\mathrm{MAE}}=\frac{1}{n}\sum_i\lvert e_i\rvert,\quad {\mathrm{RMS}}=\sqrt{\frac1n\sum_i e_i^2}

    Compare the same body at the same instant and in the same reference frame. For
    errors in change since an origin, remove the initial discrepancy and wrap again.

    Absolute values prevent signed cancellation. Squaring before averaging gives
    larger discrepancies more influence. The peak is the largest absolute value and
    the median is the middle ordered value or mean of the middle pair.

    For errors −1° and +3°, the signed mean is 1°, MAE is 2° and RMS is √5°.
    Convergence between two grids only estimates sensitivity to discretization.

Reference output with the supplied inputs
-----------------------------------------
    One-year cone displacement 20.004784 arcsec
    Linear estimate 20.004784 arcsec
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import radians, sin, cos, atan2, degrees, hypot

    # An ideal cone lets us isolate the local geometry. The long-term
    # catalogue uses a moving ecliptic and ERFA instead of this approximation.
    tilt = radians(23.44)
    s, c = sin(tilt), cos(tilt)
    a = radians(50.29 / 3600)
    p = (s, 0, c)
    q = (s * cos(a), s * sin(a), c)
    # The vector cross product retains a small signal even if cos d is near 1.
    x, y, z = p
    u, v, w = q
    cross = hypot(y * w - z * v, z * u - x * w, x * v - y * u)
    dot = x * u + y * v + z * w
    motion = 3600 * degrees(atan2(cross, dot))
    print(f"One-year cone displacement {motion:.6f} arcsec")
    print(f"Linear estimate {50.29*s:.6f} arcsec")
    assert abs(motion - 50.29 * s) < 1e-5


if __name__ == "__main__":
    main()
