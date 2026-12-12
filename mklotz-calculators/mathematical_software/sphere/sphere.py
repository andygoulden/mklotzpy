"""
Solve a triangle drawn on the surface of a sphere, as in navigation, astronomy and compound angles. All six parts are angles: the *sides* are measured by the angle they span at the centre
of the sphere. Enter any three of the six and leave the others blank.

Some sets of three describe two different triangles, in which case both are given.

### How it works

The spherical law of cosines solves triangles where three sides, or two sides and the angle between them, are known. Every spherical triangle has a "polar" twin, whose sides are 180° minus its
angles, and that turns the other cases into these ones.

To turn a side into a distance, multiply it by `PI/180` and by the radius of the sphere.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def sss(a, b, c):
    f = lambda a, b, c: acsd((cosd(a) - cosd(b) * cosd(c)) / (sind(b) * sind(c)))
    need(a + b + c < 360 - 1e-9 and 2 * max(a, b, c) < a + b + c - 1e-9, "No spherical triangle has those sides.")
    return f(a, b, c), f(b, a, c), f(c, a, b)


def given_sides(s, a):
    """Solutions as (sides, angles) when at least two sides are known."""
    if None not in s:
        return [(tuple(s), sss(*s))]
    i = s.index(None)
    j, k = (i + 1) % 3, (i + 2) % 3
    if a[i] is not None:                                             # two sides and the angle between them
        s = s[:]
        s[i] = acsd(cosd(s[j]) * cosd(s[k]) + sind(s[j]) * sind(s[k]) * cosd(a[i]))
        need(1e-9 < s[i] < 180, "That does not make a triangle.")
        return [(tuple(s), sss(*s))]
    if a[j] is None:
        j, k = k, j
    z = sind(s[k]) * sind(a[j]) / sind(s[j])                          # angle j is opposite known side j
    out = []
    if z <= 1 + 1e-12:
        b = asnd(z)
        for A2 in ({b, 180 - b} if abs(b - 90) > 1e-6 else {90.0}):
            p, q = (a[j] + A2) / 2, (a[j] - A2) / 2                   # Napier's analogies give the third side
            if abs(sind(q)) > abs(cosd(p)):
                t = sind(p) * tand((s[j] - s[k]) / 2) / sind(q)
            elif abs(cosd(p)) > 1e-12:
                t = cosd(p) * tand((s[j] + s[k]) / 2) / cosd(q)
            else:
                continue
            c = 2 * atand(t)
            if not 1e-7 < c < 180:
                continue
            S = s[:]
            S[i] = c
            try:
                ang = sss(*S)
            except CalcError:
                continue
            if abs(ang[j] - a[j]) < 1e-4:
                out.append((tuple(S), ang))
    return sorted(out, reverse=True)


def solve(s, a):
    if sum(x is not None for x in s) >= 2:
        return given_sides(s, a)
    flip = lambda t: [None if x is None else 180 - x for x in t]
    return [(tuple(flip(q)), tuple(flip(p))) for p, q in given_sides(flip(a), flip(s))]


def compute(v, out):
    s, a = [v.s1, v.s2, v.s3], [v.a1, v.a2, v.a3]
    n = sum(x is not None for x in s + a)
    need(n == 3, f"Fill in exactly three boxes and leave the rest blank ({n} filled in now).")
    need(all(0 < x < 180 for x in s + a if x is not None), "Sides and angles must be between 0 and 180 degrees.")
    sols = solve(s, a)
    need(sols, "No spherical triangle fits those measurements.")
    for i, (p, q) in enumerate(sols):
        if len(sols) > 1:
            out.heading(f"Solution {i + 1}")
        for j in range(3):
            out.value(f"Side {j + 1}", p[j], "deg", main=s[j] is None)
        for j in range(3):
            out.value(f"Angle opposite side {j + 1}", q[j], "deg", main=a[j] is None)
        out.value("Area of triangle", RPD * (sum(q) - 180), "× (radius of sphere)²", 6)
    out.sols = sols


def globe(s, a, title):
    """Vertices on a unit sphere, turned so that the triangle faces the viewer."""
    P3 = (0.0, 0.0, 1.0)                                             # vertex 3 lies between sides 1 and 2
    P1 = (sind(s[1]), 0.0, cosd(s[1]))
    P2 = (sind(s[0]) * cosd(a[2]), sind(s[0]) * sind(a[2]), cosd(s[0]))
    P = [P1, P2, P3]
    dot = lambda p, q: sum(x * y for x, y in zip(p, q))
    unit = lambda p: tuple(x / math.sqrt(dot(p, p)) for x in p)
    crs = lambda p, q: (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
    w = unit(tuple(sum(p[i] for p in P) for i in range(3)))
    w = unit(tuple(w[i] + .25 * P2[i] for i in range(3)))
    u = unit(crs(P3 if abs(dot(P3, w)) < .99 else P1, w))
    t = crs(w, u)
    view = lambda p: (dot(p, u), dot(p, t))
    def arc(p, q, n=40):
        d = math.acos(max(-1, min(1, dot(p, q))))
        return [tuple((math.sin(d * (1 - i / n)) * p[k] + math.sin(d * i / n) * q[k]) / math.sin(d) for k in range(3)) for i in range(n + 1)]
    g = Drawing(title)
    g.circle(0, 0, 1, "#eef2f6", SOFT, 1.2)
    for lat in (-60, -30, 0, 30, 60):
        for lon in range(0, 360, 6):
            q = [(cosd(lat) * cosd(b), cosd(lat) * sind(b), sind(lat)) for b in (lon, lon + 6)]
            if min(dot(x, w) for x in q) > 0:
                g.line(*view(q[0]), *view(q[1]), "#cdd6df", .8)
    for lon in range(0, 360, 30):
        for lat in range(-90, 90, 6):
            q = [(cosd(b) * cosd(lon), cosd(b) * sind(lon), sind(b)) for b in (lat, lat + 6)]
            if min(dot(x, w) for x in q) > 0:
                g.line(*view(q[0]), *view(q[1]), "#cdd6df", .8)
    edges = [arc(P2, P3), arc(P3, P1), arc(P1, P2)]
    g.poly([view(p) for e in edges for p in e[:-1]], TOOL, TOOLINK, 2)
    c = view(w)
    for i, e in enumerate(edges):
        x, y = view(e[20])
        L = math.hypot(x - c[0], y - c[1]) or 1
        g.text(x, y, f"side {i + 1}", dx=(x - c[0]) / L * 26, dy=-(y - c[1]) / L * 16, size=12)
    for i, p in enumerate(P):
        x, y = view(p)
        g.dot(x, y, 4, TOOLINK)
        g.text(x + (c[0] - x) * .2, y + (c[1] - y) * .2, f"{fx(a[i], 1)}°", size=11)
    return g


def draw(v, out):
    return [globe(s, a, f"Solution {i + 1}" if len(out.sols) > 1 else "The triangle on its sphere") for i, (s, a) in enumerate(out.sols)]


calc = Calculator(
    "Spherical triangle",
    "Solve a triangle on a sphere from any three of its sides and angles.",
    [Num("s1", "Side 1", 60.0, "deg", optional=True), Num("s2", "Side 2", 70.0, "deg", optional=True), Num("s3", "Side 3", 80.0, "deg", optional=True),
     Num("a1", "Angle opposite side 1", None, "deg", optional=True), Num("a2", "Angle opposite side 2", None, "deg", optional=True), Num("a3", "Angle opposite side 3", None, "deg", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
