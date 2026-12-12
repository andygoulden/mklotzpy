"""
Find the radius and centre of the circle that passes through three points whose x and y coordinates you know, for instance from the dials of a milling machine.

If you can measure only the distances between the points, use CIRC3.

### How it works

The centre is where the perpendicular bisectors of the lines joining the points cross.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.circles import through


def compute(v, out):
    p = [(v.x1, v.y1), (v.x2, v.y2), (v.x3, v.y3)]
    cross = (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0])
    size = max(math.dist(p[0], p[1]), math.dist(p[0], p[2]), math.dist(p[1], p[2]))
    need(size > 0 and abs(cross) > 1e-12 * size * size, "The three points lie in a straight line, so no circle passes through them.")
    out.c = through(*p)
    out.main("Radius of circle", out.c[2])
    out.value("Diameter of circle", 2 * out.c[2])
    out.main("Centre x", out.c[0])
    out.main("Centre y", out.c[1])


def draw(v, out):
    x, y, r = out.c
    g = Drawing("Circle through the points")
    g.circle(x, y, r)
    g.cross(x, y)
    g.text(x, y, f"({fx(x)}, {fx(y)})", dy=20, size=12)
    for i, q in enumerate([(v.x1, v.y1), (v.x2, v.y2), (v.x3, v.y3)]):
        g.dot(*q, 4, TOOLINK)
        g.text(*q, f"{i + 1}  ({fg(q[0])}, {fg(q[1])})", dx=(q[0] - x) / r * 14, dy=-(q[1] - y) / r * 18, anchor="w" if q[0] > x + .2 * r else "e" if q[0] < x - .2 * r else "c", size=12)
    g.line(x, y, v.x1, v.y1, DIM, 1, DASH)
    return g


calc = Calculator(
    "Circle through three points (coordinates)",
    "Radius and centre of a circle from the coordinates of three points on it.",
    [Num("x1", "Point 1 - x", 3.121), Num("y1", "Point 1 - y", 4.121), Num("x2", "Point 2 - x", 1.0), Num("y2", "Point 2 - y", 5.0),
     Num("x3", "Point 3 - x", -1.121), Num("y3", "Point 3 - y", 4.121)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
