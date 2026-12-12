"""
Flat pattern for rolling a cone or tapered tube from sheet - funnels, chimney caps, reducers and lamp
shades.

Mark two arcs from one centre, cut out the sector between them and roll it up. The overlap allowance
is extra length round the large edge for a soldered, riveted or welded seam.

### How it works

Rolled flat, the frustum becomes part of a ring. With half-angle `A = atan((D2 - D1) / (2 H))` the ring
radii are `D1 / (2 sin A)` and `D2 / (2 sin A)`, and the sector angle is the large circumference
(plus overlap) divided by the larger radius.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.h > 0 and v.d1 >= 0 and v.d2 > 0, "Dimensions must be greater than zero.")
    need(v.d2 > v.d1, "The large diameter must be bigger than the small one (equal diameters make a plain rectangle).")
    t = atand((v.d2 - v.d1) / 2 / v.h)
    r1, r2 = v.d1 / 2 / sind(t), v.d2 / 2 / sind(t)
    z2 = (PI * v.d2 + v.olap) / r2
    z1 = (PI * v.d1 + v.olap) / r1 if r1 else 0
    out.main("Angle of pattern", z2 * DPR, "deg")
    out.main("Smaller radius of pattern", r1)
    out.main("Larger radius of pattern", r2)
    out.value("Length of edge (slant height)", r2 - r1)
    out.value("Chord of smaller radius", 2 * r1 * math.sin(z1 / 2))
    out.value("Arc length for smaller radius", z2 * r1)
    out.value("Chord of larger radius", 2 * r2 * math.sin(z2 / 2))
    out.value("Arc length for larger radius", z2 * r2)
    out.value("Small circumference", PI * v.d1)
    out.value("Large circumference", PI * v.d2)
    out.value("Cone half-angle (side to axis)", t, "deg")
    if z2 > TWOPI:
        out.warn("The pattern is more than a full circle, so it will have to be made in two or more pieces.")
    out.r1, out.r2, out.ang = r1, r2, z2 * DPR


def draw(v, out):
    a, r1, r2 = min(out.ang, 359.9), out.r1, out.r2
    g = Drawing("Flat pattern")
    s = 90 - a / 2
    g.sector(0, 0, r2, s, s + a, PART, inner=r1)
    ov = v.olap / r2 * DPR
    if ov:
        g.line(r1 * cosd(s + ov), r1 * sind(s + ov), r2 * cosd(s + ov), r2 * sind(s + ov), TOOLINK, 1.2, DASH)
    g.cross(0, 0)
    g.line(0, 0, r1 * cosd(s), r1 * sind(s), SOFT, 1, DASH)
    g.line(0, 0, r1 * cosd(s + a), r1 * sind(s + a), SOFT, 1, DASH)
    g.angle(0, 0, s, s + a, f"{fx(out.ang, 2)}°", 30)
    m = 90 + a * 0.2
    if r1:
        g.dim(0, 0, r1 * cosd(m), r1 * sind(m), f"{fx(r1, 3)}")
    m = 90 - a * 0.2
    g.dim(0, 0, r2 * cosd(m), r2 * sind(m), f"{fx(r2, 3)}")
    c = Drawing("Finished cone")
    c.poly([(-v.d2 / 2, 0), (v.d2 / 2, 0), (v.d1 / 2, v.h), (-v.d1 / 2, v.h)], PART2)
    c.axis(0, -v.h * .05, 0, v.h * 1.05)
    c.dim(-v.d2 / 2, 0, v.d2 / 2, 0, f"ø {fg(v.d2)}", -16)
    if v.d1:
        c.dim(-v.d1 / 2, v.h, v.d1 / 2, v.h, f"ø {fg(v.d1)}", 16)
    c.dim(v.d2 / 2, 0, v.d2 / 2, v.h, f"{fg(v.h)}", -16)
    return [g, c]


calc = Calculator(
    "Cone flat pattern",
    "Sheet-metal layout for rolling a cone or frustum.",
    [Num("d1", "Small diameter of cone", 3.0), Num("d2", "Large diameter of cone", 5.0),
     Num("h", "Height of cone", 10.0), Num("olap", "Overlap allowance for joining", 0.25)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
