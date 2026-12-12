"""
A protractor with the accuracy of a sine bar. Two bars are hinged together and each carries a precision pin at the
same radius from the hinge. Measure between the pins with a caliper to find the angle, or set the caliper to
set an angle.

### How it works

With pins of diameter `d` at radius `R`, and a gap `g` between them when the bars are closed:

* angle between pins when closed: `Z = 2 asin((d + g) / 2R)`
* protractor angle for a gap `D`: `2 asin((d + D) / 2R) - Z`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.r > 0 and v.d > 0 and v.delta >= 0 and (v.d + v.delta) < 2 * v.r, "The pins must fit within the radius.")
    z = 2 * asnd((v.d + v.delta) / 2 / v.r)
    if v.find == "a":
        need(v.d + v.D <= 2 * v.r, "The pins cannot be that far apart at this radius.")
        D, t = v.D, 2 * asnd((v.d + v.D) / 2 / v.r) - z
    else:
        t = v.theta
        need(0 <= t <= 180 - z, "The angle is too large for this protractor.")
        D = 2 * v.r * sind((t + z) / 2) - v.d
    out.value("Protractor angle", t, "deg", main=v.find == "a")
    out.value("", dms(t))
    out.value("Gap between pins", D, "in", main=v.find == "d")
    out.value("Measurement over the pins", D + 2 * v.d, "in")
    out.value("Angle between pins when closed", z, "deg")
    c = cosd((t + z) / 2)
    if c > 1e-6:
        out.value("Angle error for 0.001 in error in the gap", .001 * DPR / (v.r * c), "deg")
    out.z, out.t, out.D = z, t, D


def draw(v, out):
    g = Drawing("Hinged protractor")
    R, rp, z = v.r, v.d / 2, out.z
    w = max(R * sind(z / 2), rp * 1.6)               # each pin sits this far in from its bar's inner edge
    for a, s, f in ((90, 1, PART2), (90 + out.t, -1, PART)):
        ux, uy, nx, ny = cosd(a), sind(a), sind(a) * s, -cosd(a) * s
        q = lambda l, t: (l * ux + t * nx, l * uy + t * ny)
        g.poly([q(-.12 * R, 0), q(1.15 * R, 0), q(1.15 * R, 2 * w), q(-.12 * R, 2 * w)], f)
    p = [(R * cosd(90 - z / 2), R * sind(90 - z / 2)), (R * cosd(90 + out.t + z / 2), R * sind(90 + out.t + z / 2))]
    for x, y in p:
        g.circle(x, y, rp, TOOL, TOOLINK)
        g.line(0, 0, x, y, SOFT, 1, DASH)
    k = v.d / 2 / math.hypot(p[1][0] - p[0][0], p[1][1] - p[0][1])
    e = [(p[i][0] + k * (p[1 - i][0] - p[i][0]), p[i][1] + k * (p[1 - i][1] - p[i][1])) for i in (0, 1)]
    g.dim(*e[1], *e[0], f"{fx(out.D)}", 0 if out.D > .15 * R else 30)
    g.circle(0, 0, .04 * R, HOLE)
    if out.t > 4:
        g.angle(0, 0, 90, 90 + out.t, f"{fx(out.t, 2)}°", 80)
    return g


calc = Calculator(
    "Sine-bar style protractor",
    "Set or read a hinged protractor with a caliper across two pins.",
    [Num("r", "Radius on which pins are mounted", 3.0, "in"), Num("d", "Pin diameter", 0.25, "in"),
     Num("delta", "Gap between pins when closed", 0.22, "in"),
     Choice("find", "Find", [("a", "Angle from gap between pins"), ("d", "Gap between pins from angle")]),
     Num("D", "Gap between pins", 1.0, "in", show=lambda v: v.find == "a"), Num("theta", "Angle", 15.0, "deg", show=lambda v: v.find == "d")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
