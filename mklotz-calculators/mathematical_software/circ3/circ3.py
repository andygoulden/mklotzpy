"""
Find the circle that passes through three points when you can measure only the distances between them. It is ideal for finding the original diameter of a broken gear or
flywheel from a fragment.

Mark three points on the edge, number them 1 to 3 in any order and measure between each pair. Space them as widely as you can, because the result is very sensitive to
measuring errors when they are close together.

To find the centre, set a compass to the radius and strike an arc from each point. They cross at the centre. If you know the coordinates of the points instead, use CIRC3C.

### How it works

`radius = a b c / (4 × area)`, where `a`, `b` and `c` are the distances and the area of their triangle comes from Heron's formula.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    a, b, c = v.d12, v.d13, v.d23
    need(min(a, b, c) > 0, "The distances must be greater than zero.")
    z = sorted((a, b, c))
    need(z[0] + z[1] > z[2] * (1 + 1e-12), "No circle fits those distances - check your measurements. The two shorter ones must add up to more than the longest.")
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    out.r = a * b * c / 4 / area
    out.main("Radius", out.r)
    out.main("Diameter", 2 * out.r)


def draw(v, out):
    from mklotz.circles import through
    a, b, c = v.d12, v.d13, v.d23
    x = (a * a + b * b - c * c) / 2 / a
    p = [(0, 0), (a, 0), (x, math.sqrt(max(0, b * b - x * x)))]
    xc, yc, r = through(*p)
    g = Drawing("Circle through the points")
    g.circle(xc, yc, r, "", SOFT, 1.2, DASH)
    g.poly(p, PART)
    for (i, j), d, o in (((0, 1), a, -14), ((0, 2), b, 14), ((1, 2), c, -14)):
        g.dim(*p[i], *p[j], fg(d), o)
    for i, q in enumerate(p):
        g.dot(*q, 4, TOOLINK)
        u = math.hypot(q[0] - xc, q[1] - yc)
        g.text(*q, str(i + 1), dx=(q[0] - xc) / u * 16, dy=-(q[1] - yc) / u * 16, bold=True)
    g.cross(xc, yc)
    return g


calc = Calculator(
    "Circle through three points (distances)",
    "Radius of an arc from the distances between three points on it.",
    [Num("d12", "Length 1-2", 2.0), Num("d13", "Length 1-3", 1.1), Num("d23", "Length 2-3", 1.1)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
