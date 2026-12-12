"""
Round over an edge in the milling machine with a ball-end mill, when the part cannot be turned or pivoted. The ball is stepped
round the edge, touching the wanted curve at each position. The small scallops left behind come off with a file.

Start with the ball just touching the top of the edge, above the centre of the radius. For each step, move sideways by
`A` and down by `D`. `B` and `C` are the same positions measured from other starting points. Rough the corner off with a
hacksaw first, leaving your reference surface intact.

### How it works

The ball's centre stays `R + r` from the centre of the curve: `A = (R+r) sin t`, `B = (R+r) cos t`,
`C = (R+r)(1 - sin t)` and `D = (R+r)(1 - cos t)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.rw > 0 and v.dm > 0 and .05 <= v.step <= 90, "Use sizes greater than zero, and an angle step from 0.05 to 90 degrees.")
    r = v.rw + v.dm / 2
    out.rows = [(t, r * sind(t), r * cosd(t), r * (1 - sind(t)), r * (1 - cosd(t))) for t in frange(0, 90, v.step)]
    out.value("Radius of ball's path (R + r)", r, "in")
    c = r * cosd(v.step / 2)
    out.value("Height of scallops left to file", (c - math.sqrt(max(0, (v.dm / 2) ** 2 - (r * sind(v.step / 2)) ** 2)) - v.rw)
              if r * sind(v.step / 2) < v.dm / 2 else "the cuts do not overlap - use a smaller step", "in" if r * sind(v.step / 2) < v.dm / 2 else "")
    out.table(["Angle", "A across", "B", "C", "D down"], out.rows, [1, 3, 3, 3, 3], "Position of ball-end mill")


def draw(v, out):
    g = Drawing("Ball positions round the edge")
    R, rm = v.rw, v.dm / 2
    g.poly([(-.5 * R, 0), (-.5 * R, R)] + g.arc_pts(0, 0, R, 90, 0) + [(R, -.45 * R), (-.5 * R, -.45 * R)])
    every = max(1, math.ceil(len(out.rows) / 20))
    for i, (t, a, b, *_) in enumerate(out.rows):
        if i % every == 0:
            g.circle(a, b, rm, TOOL if i == every * 4 else "", TOOLINK, 1.6 if i == every * 4 else .8)
    i = min(every * 4, len(out.rows) - 1)
    t, a, b, *_ = out.rows[i]
    top = R + rm
    g.line(0, 0, a, b, SOFT, 1, DASH)
    g.axis(0, -.1 * R, 0, top + 1.6 * rm)
    g.dim(0, top, a, top, f"A {fx(a, 3)}", 22)
    g.dim(a, b, a, top, f"D {fx(top - b, 3)}", -14)
    g.angle(0, 0, 90 - t, 90, f"{fg(t)}°", 60)
    g.leader(R * cosd(8), R * sind(8), f"R {fg(R)}", -70, 10)
    return g


calc = Calculator(
    "Rounding over with a ball-end mill",
    "Cutter positions for milling a rounded edge in steps.",
    [Num("rw", "Workpiece radius", 1.0, "in"), Num("dm", "Ball-end mill diameter", 0.25, "in"), Num("step", "Angular increment", 5.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
