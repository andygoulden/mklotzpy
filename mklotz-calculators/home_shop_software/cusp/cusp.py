"""
A ball-nose cutter leaves ridges (cusps) between passes when it is used to machine a flat or gently
curved surface. This tells you how far to step over between passes to keep the ridges below a chosen
height.

### How it works

Two circles of radius `R` whose centres are `S` apart cross at height `C` above their lowest points.
Solving for the step-over gives `S = 2 sqrt(2 R C - C²)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    r = v.b / 2
    need(r > 0 and 0 < v.c <= r, "The cusp height must be between zero and the cutter radius.")
    out.s = 2 * math.sqrt(2 * r * v.c - v.c ** 2)
    out.main("Spacing between successive cuts", out.s, "in")
    out.value("Step-over as a fraction of cutter diameter", 100 * out.s / v.b, "%", 1)


def draw(v, out):
    r = v.b / 2
    c = max(v.c, 0.12 * r)
    s = 2 * math.sqrt(2 * r * c - c * c)
    g = Drawing("Cusps left by a ball cutter", caption="" if c == v.c else "Cusp height exaggerated for clarity")
    half = asnd(s / 2 / r)
    n = 4
    pts = []
    for i in range(n):
        pts += [(i * s + r * sind(t), r - r * cosd(t)) for t in [-half + 2 * half * j / 16 for j in range(17)]]
    g.poly(pts + [(pts[-1][0], -0.5 * r), (pts[0][0], -0.5 * r)])
    for i, a in ((1, True), (2, False)):
        g.circle(i * s, r, r, TOOL if a else "", TOOLINK, 1.4, None if a else DASH)
        g.cross(i * s, r)
    g.dim(s, r, 2 * s, r, f"step {fx(out.s)}", 12)
    g.dim(pts[-1][0] + .1 * r, 0, pts[-1][0] + .1 * r, c, f"cusp {fg(v.c)}", -14)
    g.dim(s, r, s + r * cosd(150), r + r * sind(150), f"R {fg(r)}")
    return g


calc = Calculator(
    "Ball-mill cusp height",
    "Step-over for a ball-nose cutter that keeps ridges below a chosen height.",
    [Num("b", "Ball mill diameter", 0.25, "in"), Num("c", "Desired cusp height", 0.001, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
