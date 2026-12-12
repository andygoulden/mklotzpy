"""
Measure the radius of a convex curved edge accurately with a surface plate, gauge blocks and two equal
rollers. Rest the part on the rollers, measure the gap under its lowest point and the distance over the
rollers.

### How it works

With roller radius `r`, gap `g` and `w = m/2 - r` (half the distance between roller centres):

`R = ( (r - g)² + w² - r² ) / ( 2 (2r - g) )`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    r = v.d / 2
    w = v.m / 2 - r
    need(r > 0 and w > r, "The measurement over the rollers must be more than twice their diameter.")
    need(0 <= v.g < v.d, "The gap must be less than the roller diameter.")
    out.r = ((r - v.g) ** 2 + w * w - r * r) / (2 * (v.d - v.g))
    need(out.r > 0, "These measurements do not give a convex radius.")
    out.main("Radius of curvature", out.r)
    out.value("Diameter", 2 * out.r)


def draw(v, out):
    g = Drawing("Part resting on two rollers")
    r, R = v.d / 2, out.r
    w = v.m / 2 - r
    half = min(89, asnd(min(1, 1.15 * w / R)))
    arc = g.arc_pts(0, v.g + R, R, 270 - half, 270 + half)
    top = max(arc[0][1], v.d) + .5 * v.d
    g.poly(arc + [(arc[-1][0], top), (arc[0][0], top)])
    for s in (1, -1):
        g.circle(s * w, r, r, TOOL, TOOLINK)
    g.rect(-v.m * .62, -.35 * v.d, v.m * .62, 0, PART2)
    g.text(0, -.17 * v.d, "surface plate", size=11)
    g.dim(-v.m / 2, -.35 * v.d, v.m / 2, -.35 * v.d, f"m = {fg(v.m)}", -14)
    g.dim(0, 0, 0, v.g, f"g {fg(v.g)}", 0)
    g.text(0, top, f"R = {fx(R)}", dy=-10, bold=True)
    g.text(w, r, f"ø {fg(v.d)}", size=10)
    return g


calc = Calculator(
    "Radius of curvature from rollers",
    "Measure a convex radius with two rollers and gauge blocks.",
    [Num("d", "Diameter of rollers (d)", 0.25), Num("m", "Measurement across rollers (m)", 2.0), Num("g", "Gap (g)", 0.1)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
