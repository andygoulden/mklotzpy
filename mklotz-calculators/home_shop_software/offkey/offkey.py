"""
Design an offset (stepped) key. If a cam or wheel needs to be moved round its shaft by a few degrees, an offset
key saves making a new one. Its lower half fits the shaft and its upper half, twisted round, fits the hub.

| Shaft diameter | Recommended key size |
|---|---|
| 0.3125 - 0.4375 | 0.0625 - 0.1250 |
| 0.4375 - 0.5000 | 0.0625 - 0.1562 |
| 0.5000 - 0.8750 | 0.0938 - 0.3125 |
| 0.8750 - 1.1250 | 0.1250 - 0.4375 |
| 1.1250 - 1.5000 | 0.1562 - 0.5000 |
| 1.5000 - 2.0000 | 0.1875 - 0.5000 |

### How it works

The corners of the upper half of the key are rotated about the shaft's centre by the wanted angle. The curved
steps that would result are awkward to machine, so they are replaced with flats, which meet the sides of
the upper half at points 8 and 9. Numbers followed by ' are after rotation. The rotation shown is
clockwise; for anticlockwise, turn the finished key end for end.

The key blank needs a height of *5' above 7* and a width of *3' beyond 7*. The steps are *6 to 8'* and
*2 to 9'* wide.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def meet(a, b, c, d):
    """Intersection of the lines a-b and c-d."""
    k = (b[1] - a[1]) * (d[0] - c[0]) - (d[1] - c[1]) * (b[0] - a[0])
    p, q = a[0] * b[1] - b[0] * a[1], c[0] * d[1] - d[0] * c[1]
    return ((p * (d[0] - c[0]) - q * (b[0] - a[0])) / k, (p * (d[1] - c[1]) - q * (b[1] - a[1])) / k)


def keyseat(d, k, h):
    return d - (d - ((d - math.sqrt(max(0, d * d - k * k))) / 2 + h / 2))


def compute(v, out):
    d, k, h = v.d, v.k, v.h
    need(0 < k < d and h > 0, "The key must be narrower than the shaft.")
    y = (d - math.sqrt(d * d - k * k)) / 2
    m = d - (y + h / 2)
    q0 = d - m
    q = v.q if v.q else q0
    r = h - q
    need(0 < q < h and r > y - 1e-12, "The depth of cut in the shaft must leave part of the key standing in the hub.")
    th, mx = abs(v.theta), 2 * asnd(k / d)
    need(th <= mx, f"That angle is too big. The most this key allows is {fx(mx, 3)} deg.")
    out.heading("Plain key")
    out.value("Keyseat depth (M)", m)
    out.value("Keyway depth (N)", m + h)
    out.value("Depth of cut in shaft (Q)", q)
    out.value("Depth of cut in hub (R)", r)
    out.value("Maximum possible rotation angle", mx, "deg")
    s = math.sqrt(d * d - k * k) / 2
    b = [(0, d / 2 - q), (k / 2, d / 2 - q), (k / 2, s), (k / 2, d / 2 + r), (0, d / 2 + r), (-k / 2, d / 2 + r), (-k / 2, s), (-k / 2, d / 2 - q)]
    c, sn = cosd(th), sind(th)
    a = [(c * x + sn * yy, -sn * x + c * yy) if 1 < i < 7 else (x, yy) for i, (x, yy) in enumerate(b)]
    a += [meet(b[6], b[2], a[6], a[5]), meet(b[6], b[2], a[2], a[3])]
    sep = lambda p, o: (p[0] - o[0], p[1] - o[1], math.hypot(p[0] - o[0], p[1] - o[1]))
    out.heading("Offset key")
    out.main("Height of stock needed", sep(a[5], b[7])[1])
    out.main("Width of stock needed", sep(a[3], b[7])[0])
    out.main("Width of step, 6 to 8'", abs(sep(a[8], b[6])[0]))
    out.main("Width of step, 2 to 9'", abs(sep(a[9], b[2])[0]))
    out.table(["Point", "x before", "y before", "x after", "y after"],
              [(i, *(b[i] if i < 8 else ("-", "-")), *a[i]) for i in range(10)], [0, 4, 4, 4, 4], "Corner positions from shaft centre")
    out.table(["Points", "x", "y", "Distance"], [(n, *sep(p, o)) for n, p, o in (
        ("6' from 6", a[6], b[6]), ("2' from 2", a[2], b[2]), ("3' from 7", a[3], b[7]), ("5' from 7", a[5], b[7]),
        ("8' from 6", a[8], b[6]), ("9' from 2", a[9], b[2]), ("5' from 8'", a[5], a[8]))], 4, "Separations")
    out.a, out.b, out.th = a, b, th


def draw(v, out):
    a, b, R = out.a, out.b, v.d / 2
    g = Drawing("Offset key in the shaft")
    lo = 180 - 2 * asnd(min(1, (v.k / 2 + .28 * v.d) / v.d)) - 20
    lo = 30
    g.poly([(0, 0)] + g.arc_pts(0, 0, R, lo, 180 - lo), PART2)
    key = [b[7], b[1], b[2], a[9], a[3], a[5], a[8], b[6]]
    g.poly(key, TOOL, TOOLINK)
    g.poly([b[i] for i in (7, 1, 3, 5)], "", SOFT, 1, DASH)
    g.arc(0, 0, R, lo, 180 - lo, INK, 1.2)
    for n, p, dx, dy in (("7", b[7], -10, 8), ("1", b[1], 10, 8), ("2", b[2], 9, 11), ("9'", a[9], 14, -6), ("3'", a[3], 14, -4), ("5'", a[5], -10, -8),
                         ("8'", a[8], -14, -8), ("6", b[6], -10, 8)):
        g.text(*p, n, dx=dx, dy=dy, size=11, color=DIM, bold=True)
    top = a[4][1] * 1.12
    g.axis(0, 0, 0, top)
    g.axis(0, 0, top * tand(out.th), top)
    g.text(top * tand(out.th), top, f"{fg(out.th)}°", dx=6, dy=-8, size=12)
    return g


calc = Calculator(
    "Offset keys",
    "Dimensions of a stepped key that shifts a wheel round its shaft.",
    [Num("d", "Shaft diameter", 1.0), Num("k", "Key width", 0.5), Num("h", "Key height", 0.5),
     Num("q", "Depth of cut in shaft (Q)", None, optional=True, help="Leave blank for the standard depth"),
     Num("theta", "Key rotation angle", 5.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
