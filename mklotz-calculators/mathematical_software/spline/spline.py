"""
Draw a smooth curve through a set of points, as a draughtsman would by bending a flexible strip (a *spline*) round pins. List the points as `x, y` in any order.

The DOS program only drew the curve. This one also lists points along it, so that you can plot or machine it.

### How it works

Each gap between points is bridged by a cubic curve, chosen so that slope and curvature match on both sides of every point. The curvature is zero at the two ends (a "natural" spline).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.curves import spline


def compute(v, out):
    p = sorted((atof(r[0]), atof(r[1])) for r in data_rows(v.data) if len(r) > 1)
    need(len(p) >= 2, "List at least two points as x, y.")
    need(all(b[0] > a[0] for a, b in zip(p, p[1:])), "Two points have the same x.")
    f = spline(p)
    out.f, out.p = f, p
    out.value("Number of points", len(p))
    if v.x is not None:
        need(p[0][0] <= v.x <= p[-1][0], f"x must be between {fg(p[0][0])} and {fg(p[-1][0])}.")
        out.main(f"y at x = {fg(v.x)}", f(v.x))
    need(1 <= v.n <= 2000, "Use between 1 and 2000 steps.")
    xs = [p[0][0] + (p[-1][0] - p[0][0]) * i / v.n for i in range(v.n + 1)]
    out.table(["x", "y"], [(x, f(x)) for x in xs], 4, "Points along the curve")


def draw(v, out):
    g = Chart("Smooth curve through the points", "x", "y")
    a, b = out.p[0][0], out.p[-1][0]
    xs = [a + (b - a) * i / 240 for i in range(241)]
    g.line(xs, [out.f(x) for x in xs], "spline")
    g.points([p[0] for p in out.p], [p[1] for p in out.p], "your points")
    return g


calc = Calculator(
    "Cubic spline through points",
    "Smooth curve through a list of points.",
    [Num("x", "Find y at this x", None, optional=True, help="Leave blank if not needed"), Int("n", "Steps in the table", 20), Data("data", "Points: x, y", "SPLINE.DAT", height=12)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
