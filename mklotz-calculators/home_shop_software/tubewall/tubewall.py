"""
An ordinary micrometer reads too thick on the wall of a tube, because its flat anvil bridges the curve of the bore. Enter the anvil's diameter and the
tube's outside diameter, and this corrects the reading.

### How it works

With anvil radius `a`, outside radius `R` and reading `m`, the edges of the anvil touch the bore, whose radius is
`r = sqrt(a² + (R - m)²)`. The wall is `R - r`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    a, R = v.a2 / 2, v.d / 2
    need(0 < a < R and 0 < v.m < R, "The anvil must fit inside the tube, and the reading must be less than the tube's radius.")
    r = math.hypot(a, R - v.m)
    need(r < R, "That reading is impossible: the anvil alone would hold the micrometer further apart.")
    out.main("Tube wall thickness", R - r)
    out.value("Tube inside diameter", 2 * r)
    out.value("Micrometer reads too much by", v.m - (R - r))
    out.r = r


def draw(v, out):
    g = Drawing("Flat anvil inside a tube")
    a, R, r, m = v.a2 / 2, v.d / 2, out.r, v.m
    h = min(80, asnd(min(1, 1.9 * a / R)))
    g.poly(g.arc_pts(0, 0, R, 90 - h, 90 + h) + g.arc_pts(0, 0, r, 90 + h, 90 - h))
    g.rect(-a, R - m, a, R - m - .9 * a, TOOL, TOOLINK)
    g.rect(-a, R, a, R + .7 * a, TOOL, TOOLINK)
    g.text(0, R - m - .45 * a, "anvil", size=11)
    g.text(0, R + .35 * a, "spindle", size=11)
    g.line(a, R, 2.1 * a, R, DIM, .8)
    g.line(a, R - m, 2.1 * a, R - m, DIM, .8)
    g.dim(2 * a, R - m, 2 * a, R, f"reads {fg(m)}", -30)
    g.dim(R * sind(-h * .8), R * cosd(h * .8), r * sind(-h * .8), r * cosd(h * .8), fx(R - r), 26)
    return g


calc = Calculator(
    "Tube wall thickness by micrometer",
    "Correct a flat-anvil micrometer reading for the curve of a tube.",
    [Num("a2", "Micrometer anvil diameter", 0.249), Num("d", "Tube outside diameter", 0.879), Num("m", "Micrometer reading", 0.0625)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
