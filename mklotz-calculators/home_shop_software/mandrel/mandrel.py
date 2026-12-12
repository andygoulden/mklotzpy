"""
A spring springs open when it comes off the mandrel, so the mandrel must be smaller than the bore you want.
This gives a starting size for cold-wound springs, from Kozo Hiraoka's article in *Home Shop
Machinist*, July/August 1987.

### How it works

`mandrel = k × Dav - d`, where `d` is the wire diameter, `Dav` is the average coil diameter and `k` falls as
the spring index `x = Dav/d` rises:

* music wire: `k = 0.980364 - 0.012436 x`
* phosphor bronze: `k = 0.987 - 0.011 x`

Wire varies, so wind a short test piece first.

### Correction to the original

The DOS program had the wrong constants for phosphor bronze (`0.012436 - 0.11018 x`), which gave a
*negative* mandrel size. The figures used here are another published fit to the same article, and agree with
the original's slope once its misplaced decimal point is corrected.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


K = {"0": (0.980364, -0.012436), "1": (0.987, -0.011)}


def compute(v, out):
    need(v.dw > 0 and v.id > 0, "Dimensions must be greater than zero.")
    ds = v.id + v.dw
    a, b = K[v.wt]
    x = ds / v.dw
    out.dm = (a + b * x) * ds - v.dw
    need(out.dm > 0, "The formula does not work for a spring this slack: the coil is too large for its wire.")
    out.main("Recommended mandrel diameter", out.dm, "in", 3)
    out.value("Average spring diameter", ds, "in")
    out.value("Outside diameter of spring", ds + v.dw, "in")
    out.value("Spring index (average diameter / wire)", x, places=2)
    if x > 25:
        out.warn("The spring index is very high, so treat this size as a guess.")


def draw(v, out):
    g = Drawing("Winding, and the finished spring")
    d = v.dw
    def coil(x0, bore, n, p, label):
        r = (bore + d) / 2
        for i in range(n):
            g.poly([(x0 + i * p - d / 2, r), (x0 + i * p + d / 2, r), (x0 + (i + .5) * p + d / 2, -r), (x0 + (i + .5) * p - d / 2, -r)], PART2, INK, .8)
        for i in range(n):
            g.circle(x0 + i * p, r, d / 2, TOOL, TOOLINK, 1)
            g.circle(x0 + (i + .5) * p, -r, d / 2, TOOL, TOOLINK, 1)
        g.text(x0 + (n / 2 - .25) * p, -r - d / 2, label, dy=18, size=12)
    n, p = 6, 1.35 * d
    g.rect(-3 * d, -out.dm / 2, (n + 1) * p + d, out.dm / 2, PART)
    coil(0, out.dm, n, p, "on the mandrel")
    x0 = (n + 4) * p + 4 * d
    coil(x0, v.id, n, p, "released")
    g.dim(-3 * d, -out.dm / 2, -3 * d, out.dm / 2, fx(out.dm, 3), 14)
    xe = x0 + n * p
    g.line(x0 + (n - .5) * p, v.id / 2, xe + d, v.id / 2, DIM, .8)
    g.line(x0 + (n - .5) * p, -v.id / 2, xe + d, -v.id / 2, DIM, .8)
    g.dim(xe + d, -v.id / 2, xe + d, v.id / 2, fg(v.id), -10)
    return g


calc = Calculator(
    "Spring winding mandrel",
    "Mandrel diameter that gives the wanted spring bore after springback.",
    [Choice("wt", "Wire type", [("0", "Music wire"), ("1", "Phosphor bronze")]), Num("dw", "Wire diameter", 0.040, "in"),
     Num("id", "Spring inside diameter", 0.203, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
