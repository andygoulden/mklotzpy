"""
A holder for small tools, such as jeweller's screwdrivers, shaped like the cylinder of a revolver: a ring of equal holes
bored in a round block on a central spindle. Enter the hole size, the space wanted between holes and the wall
outside them.

Allow for the heads of the tools if they are wider than their bodies. For holes of different sizes, use VREV.

### How it works

The holes lie on a circle of radius `(space + hole) / (2 sin(180/N))`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.n >= 2 and v.d > 0 and v.space >= 0 and v.t >= 0, "Use at least two holes, with sizes greater than zero.")
    out.rc = (v.space + v.d) / (2 * sind(180 / v.n))
    out.main("Radius for hole placement", out.rc, "in", 3)
    out.main("Required stock diameter", 2 * (out.rc + v.d / 2 + v.t), "in", 3)
    out.value("Angle between holes", 360 / v.n, "deg", 3)
    out.value("Solid core diameter inside the holes", 2 * out.rc - v.d, "in", 3)


def draw(v, out):
    g = Drawing("Cylinder from above")
    rc, rh = out.rc, v.d / 2
    R = rc + rh + v.t
    g.circle(0, 0, R)
    g.circle(0, 0, rc, "", SOFT, 1, CENTRE)
    for i in range(min(v.n, 200)):
        a = 90 - 360 / v.n * i
        g.circle(rc * cosd(a), rc * sind(a), rh, HOLE)
    g.circle(0, 0, max(0, min(.12 * R, .5 * (rc - rh))), HOLE)
    g.dim(-R, 0, R, 0, f"ø {fx(2 * R, 3)}", -(R * 1.12) / R * 150)
    a = 90 - 360 / v.n
    u = math.hypot(rc * cosd(a), rc * sind(a) - rc)
    p = lambda s: (s * rc * cosd(a) / u, rc + s * (rc * sind(a) - rc) / u)
    g.dim(*p(rh), *p(u - rh), fg(v.space), 0)
    g.dim(0, 0, rc * cosd(250), rc * sind(250), f"R {fx(rc, 3)}")
    return g


calc = Calculator(
    "Revolver-style tool holder",
    "Lay out a ring of equal holes for holding small tools.",
    [Int("n", "Number of holes", 6), Num("d", "Diameter of holes", 0.25, "in"), Num("space", "Spacing between hole edges", 0.5, "in"),
     Num("t", "Wall outside the holes", 0.25, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
