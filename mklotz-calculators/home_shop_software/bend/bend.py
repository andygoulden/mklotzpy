"""
How much flat metal is used up in a bend. When sheet or bar of real thickness is bent, the outside
stretches and the inside compresses; only a line somewhere inside the thickness (the neutral axis)
keeps its length. Cut the blank to the sum of the straight parts plus the allowance given here.

### How it works

Allowance = bend angle (radians) × (inside radius + distance to the neutral axis). The distance is
taken as a fraction of the thickness `T` that depends on how sharp the bend is:

| Inside radius | Neutral axis at |
|---|---|
| less than 2 T | 0.333 T |
| 2 T to 4 T | 0.4 T |
| more than 4 T | 0.5 T |
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.t > 0 and v.r >= 0, "Thickness must be greater than zero and the radius not negative.")
    a = v.ang * RPD
    x = 0.33333 if v.r < 2 * v.t else 0.5 if v.r > 4 * v.t else 0.4
    out.main("Length of material needed for the bend", a * (v.r + x * v.t), "in")
    out.value("Length of bend exterior", a * (v.r + v.t), "in")
    out.value("Length of bend interior", a * v.r, "in")
    out.value("Neutral axis position (fraction of thickness)", x, places=3)
    out.x = x


def draw(v, out):
    g = Drawing("Bend allowance")
    r, t, a = v.r, v.t, min(max(v.ang, 1), 300)
    leg = 0.6 * (r + t)
    a0, a1 = -90, -90 + a
    def leg_pts(ang, s):
        c, n = (cosd(ang), sind(ang)), (-sind(ang) * s, cosd(ang) * s)
        return [(r * c[0], r * c[1]), ((r + t) * c[0], (r + t) * c[1]),
                ((r + t) * c[0] + leg * n[0], (r + t) * c[1] + leg * n[1]), (r * c[0] + leg * n[0], r * c[1] + leg * n[1])]
    g.poly(leg_pts(a0, -1), PART2)
    g.poly(leg_pts(a1, 1), PART2)
    g.sector(0, 0, r + t, a0, a1, PART, inner=r)
    rn = r + out.x * t
    g.arc(0, 0, rn, a0, a1, TOOLINK, 2, DASH)
    g.cross(0, 0)
    g.angle(0, 0, a0, a1, f"{fg(v.ang)}°", 26)
    am = a0 + a * 0.3
    g.dim(0, 0, r * cosd(am), r * sind(am), f"R {fg(r)}")
    g.leader(rn * cosd(a0 + a * .7), rn * sind(a0 + a * .7), "neutral axis", 46, -6 if a > 120 else 24, TOOLINK)
    g.dim(-leg, -r - t, -leg, -r, f"T {fg(t)}", 14)
    return g


calc = Calculator(
    "Bend allowance",
    "Extra length of metal to allow for a bend in thick material.",
    [Num("t", "Thickness of material", 0.125, "in"), Num("r", "Inside radius of bend", 3.0, "in"),
     Num("ang", "Angle of bend", 180.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
