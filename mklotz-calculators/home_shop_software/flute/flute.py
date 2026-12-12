"""
Mill tapered flutes, as on an engine column, with a plain ball-nose cutter. The column is tilted
slightly so that the cutter goes deeper, and so cuts wider, as it moves along.

### How it works

A ball of radius `R` cuts a groove of half-width `r` when it is `R - sqrt(R² - r²)` deep. The difference
between the depths at the two ends, divided by the length, gives the tangent of the tilt.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    r = v.d / 2
    need(min(v.rs, v.rf, v.l) > 0, "Dimensions must be greater than zero.")
    need(max(v.rs, v.rf) <= r, f"The flute radii must not be more than the ball mill radius ({fg(r)}).")
    zs, zf = r - math.sqrt(r * r - v.rs ** 2), r - math.sqrt(r * r - v.rf ** 2)
    t = atand((zf - zs) / v.l)
    out.main("Depth of cut at small end", zs, "in")
    out.main("Depth of cut at large end", zf, "in")
    out.main("Workpiece inclination angle", t, "deg")
    out.value("", dms(t))
    out.zs, out.zf, out.t = zs, zf, t


def draw(v, out):
    g = Drawing("Flute seen from above")
    L, a, b = v.l, v.rs, v.rf
    h = 2 * max(a, b)
    g.rect(-2 * a, -h, L + 2 * b, h)
    t = asnd((b - a) / L) if abs(b - a) < L else 0
    g.poly(g.arc_pts(0, 0, a, 90 + t, 270 - t) + g.arc_pts(L, 0, b, -90 - t, 90 + t), HOLE)
    g.axis(-2.4 * a, 0, L + 2.4 * b, 0)
    g.dim(0, 0, 0, a, f"r {fg(a)}", 12)
    g.dim(L, 0, L, b, f"r {fg(b)}", 12)
    g.dim(0, -h, L, -h, f"{fg(L)}", -14)
    c = Drawing("Cutter depth at each end")
    r = v.d / 2
    for i, (z, w, n) in enumerate(((out.zs, a, "small end"), (out.zf, b, "large end"))):
        x = i * 3 * v.d
        g0 = asnd(min(1, w / r))
        c.poly([(x - 1.2 * v.d, 0), (x - w, 0)] + c.arc_pts(x, r - z, r, 270 - g0, 270 + g0) + [(x + 1.2 * v.d, 0), (x + 1.2 * v.d, -.7 * v.d), (x - 1.2 * v.d, -.7 * v.d)])
        c.path([(x - r, 1.3 * r + r)] + c.arc_pts(x, r - z, r, 180, 360) + [(x + r, 1.3 * r + r)], TOOLINK, 1.6)
        c.dim(x + 1.05 * v.d, -z, x + 1.05 * v.d, 0, f"{fx(z)}", -14)
        c.line(x, -z, x + 1.05 * v.d, -z, DIM, .8)
        c.text(x, -.7 * v.d, n, dy=12, size=11, color=SOFT)
    return [g, c]


calc = Calculator(
    "Tapered flutes with a ball mill",
    "Depths of cut and tilt angle for milling tapered flutes.",
    [Num("d", "Ball mill diameter", 0.5, "in"), Num("rs", "Flute radius at small end", 0.1, "in"),
     Num("rf", "Flute radius at large end", 0.2, "in"), Num("l", "Length of flute", 3.0, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
