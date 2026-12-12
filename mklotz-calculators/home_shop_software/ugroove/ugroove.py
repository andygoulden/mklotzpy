"""
Cut a semicircular groove round a disc, as for a pipe-bending die or pulley, with a smaller round-nosed tool. The groove is made by a series of plunge cuts, each at a
distance `X` from the centre of the groove and to a depth `DOC` below the surface. Do both sides. Roughing out first makes life easier.

### How it works

The centre of the tool follows a circle of radius `groove radius - tool radius`. Equal steps in angle leave smaller cusps near the sides than equal steps
across.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    rm = v.dm / 2
    r = v.rw - rm
    need(rm > 0 and r >= 0, "The tool must be smaller than the groove.")
    if v.by == "l":
        need(v.dx > 0 and r / v.dx < 5000, "The linear increment is too small.")
        xs = [r - k * v.dx for k in range(int(r / v.dx + 1e-9) + 1)]
    else:
        need(.05 <= v.dt <= 90, "Use an angle step from 0.05 to 90 degrees.")
        xs = [r * cosd(t) for t in frange(0, 90, v.dt)]
    out.rows = [(x + 0.0, math.sqrt(max(0, r * r - x * x)) + rm) for x in xs]
    out.value("Groove radius", v.rw, "in")
    out.value("Tool diameter", v.dm, "in")
    out.main("Plunge cuts in all (both sides)", 2 * len(xs) - (1 if abs(xs[-1]) < 1e-9 else 0))
    out.table(["X", "Depth of cut"], out.rows, 3, "Cuts from one side to the middle (in)")


def draw(v, out):
    g = Drawing("Groove and tool positions")
    R, rm = v.rw, v.dm / 2
    W = 1.35 * R
    g.poly([(-W, 0)] + g.arc_pts(0, 0, R, 180, 360) + [(W, 0), (W, -1.25 * R), (-W, -1.25 * R)])
    every = max(1, math.ceil(len(out.rows) / 16))
    for i, (x, d) in enumerate(out.rows):
        if i % every == 0:
            for s in ((1, -1) if x > 1e-9 else (1,)):
                g.circle(s * x, rm - d, rm, "", TOOLINK, .9)
    i = len(out.rows) // 2
    x, d = out.rows[i]
    g.circle(x, rm - d, rm, TOOL, TOOLINK)
    g.axis(0, .25 * R, 0, -1.1 * R)
    g.dim(0, 0, x, 0, f"X {fx(x, 3)}", 24)
    g.dim(x, -d, x, 0, f"DOC {fx(d, 3)}", -(1.15 * W - x) / W * 110)
    return g


calc = Calculator(
    "Turning a U-shaped groove",
    "Plunge cuts for a semicircular groove made with a smaller round tool.",
    [Num("rw", "Groove radius", 1.0, "in"), Num("dm", "Lathe tool diameter", 0.25, "in"), Choice("by", "Steps", [("a", "Equal angles"), ("l", "Equal distances")]),
     Num("dt", "Angular increment", 5.0, "deg", show=lambda v: v.by == "a"), Num("dx", "Linear increment", 0.0625, "in", show=lambda v: v.by == "l")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
