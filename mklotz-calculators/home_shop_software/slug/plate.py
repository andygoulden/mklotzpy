"""
Cut a round plate from flat stock by drilling a ring of nearly touching holes and breaking through the webs between them. This gives
the number of holes and where to drill them, leaving some metal outside the finished size for turning.

To cut a large *hole* instead, use SLUG.

### How it works

The holes are centred on a circle of diameter `plate + 2 × allowance + drill`. As many are fitted as will leave at least the
web you asked for, and the web is then adjusted so that they are evenly spaced.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def ring(v, out, d3):
    need(v.dh > 0 and v.w >= 0, "The drill size must be greater than zero.")
    need(d3 > v.dh, "The drill is too big for this job.")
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


def compute(v, out):
    need(v.d1 > 0 and v.h >= 0, "The plate diameter must be greater than zero.")
    ring(v, out, v.d1 + 2 * v.h + v.dh)


def draw(v, out):
    g = Drawing("Chain-drilled plate")
    R = out.d3 / 2 + v.dh
    g.rect(-1.1 * R, -1.1 * R, 1.1 * R, 1.1 * R, PART2)
    g.circle(0, 0, v.d1 / 2, PART, DIM, 1.4, DASH)
    for i in range(out.n):
        a = TWOPI * i / out.n
        g.circle(out.d3 / 2 * math.cos(a), out.d3 / 2 * math.sin(a), v.dh / 2, HOLE)
    g.dim(-v.d1 / 2, 0, v.d1 / 2, 0, f"finished ø {fg(v.d1)}")
    return g


calc = Calculator(
    "Chain drilling a round plate",
    "Ring of holes for cutting a disc out of flat stock.",
    [Num("d1", "Diameter of final plate", 3.0, "in"), Num("h", "Radial allowance for finish machining", 0.05, "in"),
     Num("dh", "Drill diameter", 0.25, "in"), Num("w", "Approximate web thickness", 0.05, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
