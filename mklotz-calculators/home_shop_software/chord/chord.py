"""
Set your dividers to this distance and they will step round a circle in exactly the number of
divisions you want. Useful for marking out bolt holes, spokes or clock dials directly on the work.

### How it works

Each division subtends `360 / N` degrees at the centre, so the straight-line distance between
neighbouring points is `D × sin(180 / N)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.n >= 2 and v.d > 0, "Use two or more divisions and a diameter greater than zero.")
    out.c = v.d * sind(180 / v.n)
    out.main("Chord length", out.c)
    out.value("Angle of each division", 360 / v.n, "deg")


def draw(v, out):
    g = Drawing("Stepping off a circle")
    r, n = v.d / 2, int(v.n)
    g.circle(0, 0, r, PART)
    pts = [(r * cosd(90 - 360 / v.n * i), r * sind(90 - 360 / v.n * i)) for i in range(min(n, 120) + (v.n == n))]
    g.path(pts, DIM, 1.4)
    for p in pts[:n]:
        if n <= 60:
            g.dot(*p)
    g.cross(0, 0)
    g.dim(*pts[0], *pts[1], fx(out.c), 18)
    g.dim(-r, 0, r, 0, f"ø {fg(v.d)}")
    return g


calc = Calculator(
    "Chord length for dividing a circle",
    "Divider setting that steps off a circle into equal parts.",
    [Num("n", "Number of divisions", 5), Num("d", "Diameter of circle", 1.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
