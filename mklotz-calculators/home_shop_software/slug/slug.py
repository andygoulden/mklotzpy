"""
Cut a large hole in plate by drilling a ring of nearly touching holes and knocking out the slug. Drilling removes metal faster
than anything else in a small shop. The hole is then finished to size with a boring head or in the lathe.

To cut out a round *plate* instead, use PLATE.

### How it works

The holes are centred on a circle of diameter `hole - 2 × allowance - drill`. As many are fitted as will leave at least the web
you asked for, and the web is then adjusted so that they are evenly spaced. A larger drill means fewer holes to drill.

Lay them out by stepping a pair of dividers round the circle, or use BOLTCIRC for coordinates.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.d1 > 0 and v.h >= 0 and v.dh > 0 and v.w >= 0, "The hole and drill diameters must be greater than zero.")
    d3 = v.d1 - 2 * v.h - v.dh
    need(d3 > v.dh, "The drill is too big for a hole this size.")
    r3 = d3 / 2
    theta = 2 * math.asin(v.dh / 2 / r3)
    n = math.floor(TWOPI / (theta + v.w / r3) + 1e-9)
    need(n >= 3, "Fewer than three holes fit. Use a smaller drill.")
    om = TWOPI / n
    out.main("Number of holes", n)
    out.main("Diameter of drilling circle", d3, "in", 3)
    out.value("Final web thickness", r3 * (om - theta), "in", 3)
    out.value("Angle between adjacent holes", DPR * om, "deg", 3)
    out.main("Straight distance between adjacent holes", d3 * math.sin(om / 2), "in", 3)
    out.n, out.d3 = n, d3


def draw(v, out):
    g = Drawing("Chain-drilled hole")
    R = v.d1 / 2
    g.rect(-1.35 * R, -1.25 * R, 1.35 * R, 1.25 * R, PART)
    g.circle(0, 0, R, "", DIM, 1.4, DASH)
    for i in range(out.n):
        a = TWOPI * i / out.n
        g.circle(out.d3 / 2 * math.cos(a), out.d3 / 2 * math.sin(a), v.dh / 2, HOLE)
    g.dim(-R, 0, R, 0, f"finished ø {fg(v.d1)}")
    g.text(0, 0, "slug", dy=30, color=SOFT)
    return g


calc = Calculator(
    "Chain drilling a large hole",
    "Ring of holes for removing a slug from plate.",
    [Num("d1", "Diameter of final hole", 3.0, "in"), Num("h", "Radial allowance for finish machining", 0.05, "in"),
     Num("dh", "Drill diameter", 0.25, "in"), Num("w", "Approximate web thickness", 0.05, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
