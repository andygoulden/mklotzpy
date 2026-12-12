"""
All the properties of a regular polygon (one with equal sides and angles) from any one of its measurements.

With an even number of sides you can enter the distance across the flats. With an odd number, enter the distance from a flat to the opposite corner instead.

### How it works

Everything follows from the radius `r` of the circle through the corners and half the central angle, `h = 180/N`: side = `2 r sin h`, inscribed radius = `r cos h` and area = `N r² sin h cos h`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    n, x = v.n, v.x
    need(3 <= n <= 100000, "A polygon needs at least three sides.")
    need(x > 0, "The size must be greater than zero.")
    c, s = cosd(180 / n), sind(180 / n)
    r = {"side": x / 2 / s, "flat": x / (2 * c) if n % 2 == 0 else x / (1 + c), "out": x / 2, "in": x / 2 / c}[v.known]
    out.value("Angle at centre", 360 / n, "deg")
    out.value("Angle at each corner", 180 - 360 / n, "deg")
    out.main("Length of side", 2 * r * s)
    out.main("Across flats" if n % 2 == 0 else "Flat to opposite corner", 2 * r * c if n % 2 == 0 else r * (1 + c))
    out.main("Diameter of circle round the corners", 2 * r)
    out.main("Diameter of largest circle inside", 2 * r * c)
    out.value("Perimeter", 2 * n * r * s)
    out.value("Area", n * r * r * s * c)
    out.r = r


def draw(v, out):
    g = Drawing(f"Polygon with {v.n} sides")
    n, r = min(v.n, 360), out.r
    h = 180 / n
    f = r * cosd(h)
    g.circle(0, 0, r, "", SOFT, 1, DASH)
    g.poly([(r * cosd(-90 + h + 2 * h * i), r * sind(-90 + h + 2 * h * i)) for i in range(n)])
    g.circle(0, 0, f, "", TOOLINK, 1.2, DASH)
    g.cross(0, 0)
    w = r * sind(h)
    g.dim(-w, -f, w, -f, f"side {fx(2 * w)}", -20)
    top = f if v.n % 2 == 0 else r
    x = 1.18 * r
    g.line(0, top, x, top, DIM, .8)
    g.line(w, -f, x, -f, DIM, .8)
    g.dim(x, -f, x, top, fx(top + f), -6)
    g.line(0, 0, r * cosd(90 + h), r * sind(90 + h), SOFT, 1) if v.n % 2 == 0 else g.line(0, 0, 0, r, SOFT, 1)
    return g


calc = Calculator(
    "Regular polygon",
    "Every dimension of a regular polygon from one of them.",
    [Int("n", "Number of sides", 6),
     Choice("known", "What do you know?", [("side", "Length of a side"), ("flat", "Across flats (odd: flat to opposite corner)"), ("out", "Diameter of circle round the corners"), ("in", "Diameter of circle inside")]),
     Num("x", "Its size", 1.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
