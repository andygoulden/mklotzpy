"""
Solve any flat triangle. Number the sides 1 to 3 and enter any three of the sides and angles, including at least one side. Leave the other boxes blank. Each angle is the one *opposite* the side of the same number.

Two sides and an angle that is not between them can describe two different triangles. If so, both are given.

### How it works

The law of cosines and the law of sines. The circle through the corners has a radius of `side / (2 sin(opposite angle))`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def third(s):
    f = lambda a, b, c: acsd((b * b + c * c - a * a) / (2 * b * c))
    need(2 * max(s) < sum(s) * (1 - 1e-12), "Those sides do not make a triangle: the two shorter ones must add up to more than the longest.")
    a, b = f(s[0], s[1], s[2]), f(s[1], s[0], s[2])
    return tuple(s), (a, b, 180 - a - b)


def solve(s, a):
    known = sum(x is not None for x in s)
    if known == 3:
        return [third(s)]
    if known == 1:
        need(sum(x for x in a if x is not None) < 180, "The two angles must add up to less than 180 degrees.")
        a = [180 - sum(x for x in a if x is not None) if x is None else x for x in a]
        i = next(i for i in range(3) if s[i] is not None)
        k = s[i] / sind(a[i])
        return [(tuple(k * sind(x) for x in a), tuple(a))]
    i = s.index(None)
    j, k = (i + 1) % 3, (i + 2) % 3
    if a[i] is not None:
        s = s[:]
        s[i] = math.sqrt(s[j] ** 2 + s[k] ** 2 - 2 * s[j] * s[k] * cosd(a[i]))
        return [third(s)]
    if a[j] is None:
        j, k = k, j
    z = s[k] * sind(a[j]) / s[j]
    out = []
    if z <= 1 + 1e-12:
        b = asnd(z)
        for x in ((b, 180 - b) if b < 90 - 1e-6 else (90.0,)):
            c = 180 - a[j] - x
            if c > 1e-9:
                S, A = s[:], a[:]
                S[i], A[k], A[i] = s[j] * sind(c) / sind(a[j]), x, c
                out.append((tuple(S), tuple(A)))
    return out


def compute(v, out):
    s, a = [v.s1, v.s2, v.s3], [v.a1, v.a2, v.a3]
    n = sum(x is not None for x in s + a)
    need(n == 3, f"Fill in exactly three boxes and leave the rest blank ({n} filled in now).")
    need(any(x is not None for x in s), "At least one side must be known.")
    need(all(x > 0 for x in s + a if x is not None) and all(x < 180 for x in a if x is not None), "Sides must be greater than zero, and angles between 0 and 180 degrees.")
    sols = solve(s, a)
    need(sols, "No triangle fits those measurements.")
    for i, (p, q) in enumerate(sols):
        if len(sols) > 1:
            out.heading(f"Solution {i + 1}")
        for j in range(3):
            out.value(f"Side {j + 1}", p[j], main=s[j] is None)
        for j in range(3):
            out.value(f"Angle opposite side {j + 1}", q[j], "deg", main=a[j] is None)
        area = p[0] * p[1] * sind(q[2]) / 2
        out.value("Area", area)
        out.value("Radius of circle through corners", p[0] / 2 / sind(q[0]))
        out.value("Radius of circle inside", 2 * area / sum(p))
    out.sols = sols


def draw(v, out):
    ds = []
    for i, (s, a) in enumerate(out.sols):
        g = Drawing(f"Solution {i + 1}" if len(out.sols) > 1 else "The triangle")
        b = max(range(3), key=lambda j: s[j])                        # longest side along the bottom
        j, k = (b + 1) % 3, (b + 2) % 3
        B, C = (0.0, 0.0), (s[b], 0.0)                               # corner with angle j, corner with angle k
        A = (s[k] * cosd(a[j]), s[k] * sind(a[j]))
        g.poly([B, C, A])
        g.dim(*B, *C, f"{b + 1}:  {fx(s[b])}", -16)
        g.dim(*C, *A, f"{j + 1}:  {fx(s[j])}", -16)
        g.dim(*A, *B, f"{k + 1}:  {fx(s[k])}", -16)
        c = [(B[m] + C[m] + A[m]) / 3 for m in (0, 1)]
        for p, t in ((B, a[j]), (C, a[k]), (A, a[b])):
            g.text(p[0] + (c[0] - p[0]) * .36, p[1] + (c[1] - p[1]) * .36, f"{fx(t, 2)}°", size=12, color=TOOLINK)
        ds.append(g)
    return ds


calc = Calculator(
    "Plane triangle",
    "Solve a triangle from any three of its sides and angles.",
    [Num("s1", "Side 1", 3.0, optional=True), Num("s2", "Side 2", 4.0, optional=True), Num("s3", "Side 3", 5.0, optional=True),
     Num("a1", "Angle opposite side 1", None, "deg", optional=True), Num("a2", "Angle opposite side 2", None, "deg", optional=True), Num("a3", "Angle opposite side 3", None, "deg", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
