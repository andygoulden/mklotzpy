"""
Given three circles that all touch each other, find the circle that just surrounds them (the outer Soddy circle)
and the small one that fits in the gap between them (the inner Soddy circle). Use it with PLUG to find the size
of hole that any three pins will fit.

### How it works

Descartes' circle theorem relates the curvatures `k = 1/r` of four touching circles:
`(k1 + k2 + k3 + k4)² = 2 (k1² + k2² + k3² + k4²)`. Frederick Soddy rediscovered it in 1936 and published it as a poem.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.circles import soddy, soddy_centre, three


def compute(v, out):
    need(min(v.d1, v.d2, v.d3) > 0, "All diameters must be greater than zero.")
    ds = (v.d1, v.d2, v.d3)
    out.si = soddy(*ds, outer=False)
    k = [1 / d for d in ds]
    wraps = sum(k) < 2 * math.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0]) - 1e-12
    if wraps:
        out.so = soddy(*ds)
        out.main("Diameter of outer Soddy circle", out.so, places=7)
    else:
        out.so = None
        out.warn("One circle is so small that it sits in the gap between the others, so no circle surrounds all three and touches each of them.")
    out.main("Diameter of inner Soddy circle", out.si, places=7)


def draw(v, out):
    ds = (v.d1, v.d2, v.d3)
    g = Drawing("Soddy circles")
    if out.so:
        x, y = soddy_centre(ds, out.so)
        g.circle(x, y, out.so / 2, "#ffffff", TOOLINK, 2)
        g.leader(x + out.so / 2 * cosd(40), y + out.so / 2 * sind(40), f"outer ø {fx(out.so)}", 50, -16, TOOLINK)
    for (cx, cy), d in zip(three(*ds), ds):
        g.circle(cx, cy, d / 2)
        g.text(cx, cy, fg(d), size=12)
    xi, yi = soddy_centre(ds, out.si, False)
    g.circle(xi, yi, out.si / 2, TOOL, TOOLINK)
    g.leader(xi, yi, f"inner ø {fx(out.si)}", -170, -40, TOOLINK)
    return g


calc = Calculator(
    "Soddy circles",
    "The circles that touch three mutually touching circles, outside and in the gap.",
    [Num("d1", "Diameter of first circle", 0.245), Num("d2", "Diameter of second circle", 0.249), Num("d3", "Diameter of third circle", 0.253)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
