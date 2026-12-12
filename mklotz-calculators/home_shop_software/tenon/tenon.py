"""
Mill a square, hexagonal or other regular tenon on the end of round stock held in an indexing fixture. Touch the cutter on the stock, lower it by the
depth of cut, mill a flat, index and repeat.

Tenons with an even number of sides are sized across the flats. With an odd number there are no opposite flats, so give the diameter
of the circle round the corners instead. A five-sided one makes a key for tamper-proof screws.

### How it works

`depth = stock radius - distance from centre to flat`, where that distance is half the size across flats, or
`(corner circle / 2) cos(180/N)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    n = v.n
    need(n >= 3 and v.ds > 0, "Use three or more sides.")
    c = cosd(180 / n)
    if n % 2:
        dc, x = v.dc, v.dc / 2 * c
    else:
        dc, x = v.daf / c, v.daf / 2
    need(0 < x < v.ds / 2, "The flats would be outside the stock.")
    out.main("Depth of cut", v.ds / 2 - x)
    out.main("Angle between flats", 360 / n, "deg", 2)
    out.value("Circle through tenon corners (diameter)", dc)
    out.value("Width of each flat", 2 * x * tand(180 / n))
    if dc > v.ds + 1e-9:
        out.warn("The corners are outside the stock, so they will be cut off by the round surface.")
    out.x = x


def draw(v, out):
    g = Drawing("End view of tenon")
    R, n, x = v.ds / 2, v.n, out.x
    r = x / cosd(180 / n)
    g.circle(0, 0, R, PART2)
    pts = [(r * cosd(90 + 180 / n + 360 / n * i), r * sind(90 + 180 / n + 360 / n * i)) for i in range(n)]
    g.poly([(p[0] * min(1, R / r), p[1] * min(1, R / r)) for p in pts], PART)
    g.line(-1.25 * R, x, 1.25 * R, x, TOOLINK, 1.2, DASH)
    g.line(0, R, 1.2 * R, R, DIM, .8)
    g.dim(1.15 * R, x, 1.15 * R, R, f"cut {fx(R - x)}", 0)
    g.dim(-R * cosd(60), -R * sind(60), R * cosd(60), R * sind(60), f"ø {fg(v.ds)}")
    g.caption = f"Index {fg(360 / n)}° between cuts"
    return g


calc = Calculator(
    "Polygonal tenon",
    "Depth of cut for milling a square, hex or other tenon on round stock.",
    [Num("ds", "Diameter of stock", 0.5), Int("n", "Number of sides on tenon", 5),
     Num("daf", "Distance across flats", 0.25, show=lambda v: v.n % 2 == 0), Num("dc", "Diameter of circle round the corners", 0.25, show=lambda v: v.n % 2 == 1)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
