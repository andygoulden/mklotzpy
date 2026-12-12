"""
Lay out a pyramid with any number of sides: a tetrahedron, a square pyramid, a lampshade or a hopper. "Polycone" was
Marv's own name for a cone whose base is a regular polygon.

Enter the number of sides, the length of one side of the base and the height to the tip. The drawing shows
the flat faces ready to mark out.

### How it works

With base radius `r` and the distance `a` from the centre to the middle of a side, each face is a triangle of height
`sqrt(h² + a²)` and its sloping edges are `sqrt(h² + r²)` long. The *interior angle* is the angle between two
neighbouring faces; bevel each face's edge at half of it.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    n, c, h = v.n, v.c, v.h
    need(n >= 3 and c > 0 and h > 0, "Use three or more sides, with a side length and height greater than zero.")
    phi, hc = 180 / n, c / 2
    r = hc / sind(phi)
    a = r * cosd(phi)
    b, e = math.hypot(h, a), math.hypot(h, r)
    gam, tb = acsd(hc / e), acsd(a / b)
    dot = sind(tb) ** 2 * cosd(2 * phi) + cosd(tb) ** 2
    beta = acsd(max(-1, min(1, dot)))
    base, face = n * a * hc, b * hc
    out.heading("Base")
    out.value("Diameter of surrounding circle", 2 * r)
    out.value("Radius of surrounding circle", r)
    out.value("Centre to middle of side", a)
    out.value("Area of base", base)
    out.heading("Triangular faces")
    out.main("Face height", b)
    out.main("Sloping edge length", e)
    out.value("Base angle", gam, "deg")
    out.main("Tip angle", 180 - 2 * gam, "deg")
    out.value("Slope of face from horizontal", tb, "deg")
    out.value("Slope of edge from horizontal", acsd(r / e), "deg")
    out.value("Exterior angle between faces", beta, "deg")
    out.main("Interior angle between faces", 180 - beta, "deg")
    out.value("Bevel on each joining edge", (180 - beta) / 2, "deg")
    out.value("Area of one face", face)
    out.heading("Complete polycone")
    out.value("Total area, with base", base + n * face)
    out.value("Volume", base * h / 3)
    out.r, out.e, out.tip, out.b = r, e, 180 - 2 * gam, b


def draw(v, out):
    n, r, h = v.n, out.r, v.h
    s = Drawing("The finished shape")
    tilt = .32
    P = [(r * cosd(360 / n * i + 20), tilt * r * sind(360 / n * i + 20)) for i in range(n)]
    tip = (0, h)
    order = sorted(range(n), key=lambda i: -(P[i][1] + P[(i + 1) % n][1]))
    for j, i in enumerate(order):
        p, q = P[i], P[(i + 1) % n]
        front = (q[0] - p[0]) * (tip[1] - p[1]) - (q[1] - p[1]) * (tip[0] - p[0]) > 0
        s.poly([p, q, tip], PART if i % 2 else PART2) if front else s.path([p, q], SOFT, 1, DASH)
    x = r * 1.25
    s.dim(x, 0, x, h, f"{fg(h)}", -8)
    s.line(0, h, x, h, DIM, .8)
    g = Drawing("Pattern for the faces, laid flat")
    if n * out.tip < 359:
        a0 = -90 - n * out.tip / 2
        for i in range(n):
            a = a0 + i * out.tip
            g.poly([(0, 0), (out.e * cosd(a), out.e * sind(a)), (out.e * cosd(a + out.tip), out.e * sind(a + out.tip))], PART if i % 2 else PART2)
    else:
        a0 = -90 - out.tip / 2
        g.poly([(0, 0), (out.e * cosd(a0), out.e * sind(a0)), (out.e * cosd(a0 + out.tip), out.e * sind(a0 + out.tip))])
        g.caption = f"One face - make {n}"
    g.dim(0, 0, out.e * cosd(a0), out.e * sind(a0), f"{fx(out.e)}", -16)
    k = 0 if n * out.tip >= 359 else n // 2
    p = [(out.e * cosd(a0 + (k + j) * out.tip), out.e * sind(a0 + (k + j) * out.tip)) for j in (0, 1)]
    g.dim(*p[0], *p[1], f"{fg(v.c)}", -16)
    return [s, g]


calc = Calculator(
    "Polycone (pyramid) layout",
    "All the lengths and angles of a pyramid on a regular polygon base.",
    [Int("n", "Number of polygon sides", 4), Num("c", "Length of polygon side", 6.0), Num("h", "Height", 10.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
