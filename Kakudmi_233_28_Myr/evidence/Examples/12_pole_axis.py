r"""Chapter 12 • What a changing Dhruva means

Translate each textual claim into a distinct test before assigning a star or a
period.

Run from any directory with Python 3.10 or newer.
    python -X utf8 12_pole_axis.py

No files, network access or third-party packages are required. Inputs are fixed
so the printed output can be compared with the chapter. Change one value at a
time in a copy. The assertions check the original benchmark and may need to
change with your inputs.

Reading the calculation
-----------------------
Below are the chapter equations in TeX and their derivations. The code demonstrates
selected steps. For the rendered equations and the complete research scripts, open
Book/12_pole_axis.html in the extracted folder.

12.01  Direction of a rotating axis
    \frac{d\mathbf p}{dt}=\boldsymbol\omega\times\mathbf p,\qquad \left\lVert\frac{d\mathbf p}{dt}\right\rVert=\omega\sin\theta

    This is a modern geometric interpretation of the hub analogy. A point on a unit
    sphere at angle θ from the rotation axis follows a circle of radius sin θ.

    Its linear speed on that sphere is radius times angular speed. Along the axis θ =
    0, so the direction stays put even while the rest of the sphere turns.

    A nearby marker moves through a small daily circle. A slowly changing axis
    requires a separate motion. The Sanskrit passages do not assign a numerical
    precession rate to the hub image.


12.02  Identical daily rotation preserves separation
    (Q\mathbf a)\cdot(Q\mathbf b)=\mathbf a^{T}Q^{T}Q\mathbf b=\mathbf a\cdot\mathbf b

    Represent a common rotation by an orthogonal matrix Q. Its columns are mutually
    perpendicular unit vectors, so QᵀQ is the identity.

    The dot product of two unit vectors is the cosine of their separation. A shared
    rotation therefore preserves the angle even if each star moves relative to the
    horizon.

    As a daily model, 360°/30 muhūrtas gives 12° per muhūrta. That number cannot date
    a changing marker. The proper-motion and pole models in chapter 14 add the time
    dependence that a rigid rotation lacks.

Reference output with the supplied inputs
-----------------------------------------
    Rotation   0 deg   separation 2.81905518 deg
    Rotation  12 deg   separation 2.81905518 deg
    Rotation  90 deg   separation 2.81905518 deg
    Rotation 180 deg   separation 2.81905518 deg
    Rotation 360 deg   separation 2.81905518 deg
"""


def main():
    """Evaluate the worked example and print intermediate quantities in their stated units."""
    from math import sin, cos, radians, acos, degrees

    # Synthetic demonstration of a rigid rotation. This is a geometric
    # reading of the hub analogy, not a star identification or dated event.
    def ray(distance, azimuth):
        """Convert angular distance from the axis and position angle to a unit vector."""
        d, a = map(radians, (distance, azimuth))
        return (sin(d) * cos(a), sin(d) * sin(a), cos(d))

    def separation(a, b):
        """Clamp the unit-vector dot product to absorb roundoff at ±1."""
        return degrees(acos(max(-1, min(1, sum(x * y for x, y in zip(a, b))))))

    before = separation(ray(1, 10), ray(3, 80))
    for turn in [0, 12, 90, 180, 360]:
        after = separation(ray(1, 10 + turn), ray(3, 80 + turn))
        print(f"Rotation {turn:3} deg   separation {after:.8f} deg")
        assert abs(before - after) < 1e-10


if __name__ == "__main__":
    main()
