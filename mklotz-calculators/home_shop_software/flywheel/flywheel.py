"""
Lay out and mill a flywheel with elegant tapered spokes on a rotary table. Each opening between the
spokes is bounded by one inner hole and two outer holes; the metal between them is milled away along
the edges of the spokes.

Use the same size of hole all round and a small outer offset for strongly tapered spokes. Give either the
distance from the spoke's centre line to the outer holes, or the angle.

### How it works

With `N` spokes the inner hole lies at `θ1 = 180/N` from a spoke's centre line and the outer holes at `θ2`.
To mill the edge of a spoke, the rotary table must be turned by the angle `φ` that brings the edge parallel
to the table's travel:

`R1 sin(θ1 + φ) - r1 = R2 sin(θ2 + φ) - r2`

Both sides are then the distance `X` from the wheel's centre to the edge. The second solution rounds `θ2` and
`φ` to whole degrees, for easier settings, and adjusts `R1` to suit.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def solve(n, r1, r2, s1, s2, t1, t2):
    A = r1 * cosd(t1) - r2 * cosd(t2)
    B = r1 * sind(t1) - r2 * sind(t2)
    h = math.hypot(A, B)
    need(h > 0 and abs(s1 - s2) <= h, "No spoke edge touches both of these holes.")
    base, off = asnd((s1 - s2) / h), atan2d(B, A)
    cand = [(x + 180) % 360 - 180 for x in (base - off, 180 - base - off)]
    return min(cand, key=abs)


def show(out, v, title, r1, t2, phi):
    s1, s2, t1 = v.d1 / 2, v.d2 / 2, 180 / v.n
    x = r1 * sind(t1 + phi) - s1
    out.heading(title)
    out.value("Radius of inner holes (R1)", r1, "in", 3)
    out.value("Radius of outer holes (R2)", v.r2, "in", 3)
    out.value("Spoke centre line to outer hole centre", v.r2 * sind(t2), "in", 3)
    out.value("Angle to inner hole (theta 1)", t1, "deg", 3)
    out.value("Angle to outer hole (theta 2)", t2, "deg", 3)
    out.value("Angle between outer holes in one space", 2 * (t1 - t2), "deg", 3)
    out.value("Spoke width at hub", 2 * (r1 * sind(t1) - s1), "in", 3)
    out.value("Spoke width at rim", 2 * (v.r2 * sind(t2) - s2), "in", 3)
    out.value("Minimum radial web length", v.r2 - r1 + s1 + s2, "in", 3)
    out.main("Rotate table to mill a spoke edge (phi)", phi, "deg", 3)
    out.main("Offset table by X plus half the cutter", x, "in", 3)
    out.table(["Spoke", "Inner hole", "Outer hole A", "Outer hole B"],
              [(i + 1, 2 * t1 * i + t1, 2 * t1 * i + t2, 2 * t1 * (i + 1) - t2) for i in range(v.n)], [0, 3, 3, 3],
              "Rotary table settings (deg)")
    if v.r2 * sind(t2) <= s2 or r1 * sind(t1) <= s1:
        out.warn("The holes overlap the spoke's centre line - there is no spoke left.")


def compute(v, out):
    need(v.n >= 2 and min(v.r1, v.r2, v.d1, v.d2) > 0 and v.r2 > v.r1, "The outer radius must be larger than the inner one.")
    s1, s2, t1 = v.d1 / 2, v.d2 / 2, 180 / v.n
    t2 = asnd(v.offset / v.r2) if v.by == "d" else v.theta2
    need(0 < t2 < t1, "The outer hole must lie between the spoke's centre line and the middle of the opening.")
    phi = solve(v.n, v.r1, v.r2, s1, s2, t1, t2)
    show(out, v, "As specified", v.r1, t2, phi)
    q2, qp = math.floor(t2 + .5), math.floor(phi + .5)
    if q2 > 0:
        show(out, v, "Nearest whole-degree solution", v.r2 * (sind(q2 + qp) + (s1 - s2) / v.r2) / sind(t1 + qp), q2, qp)
    out.t2 = t2


def draw(v, out):
    g = Drawing("Flywheel")
    r1, r2, s1, s2, t1, t2 = v.r1, v.r2, v.d1 / 2, v.d2 / 2, 180 / v.n, out.t2
    rim = r2 + s2 + .14 * r2
    g.circle(0, 0, rim, PART)
    P = lambda r, a: (r * sind(a), r * cosd(a))
    for i in range(v.n):
        c = 2 * t1 * i + t1                         # middle of the opening, clockwise from the top
        ci, ca, cb = P(r1, c), P(r2, c - t1 + t2), P(r2, c + t1 - t2)
        def edge(p, rp, q, rq, side):
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            b = atan2d(q[1] - p[1], q[0] - p[0]) + side * acsd((rp - rq) / d)
            return (p[0] + rp * cosd(b), p[1] + rp * sind(b)), (q[0] + rq * cosd(b), q[1] + rq * sind(b)), b
        a1, a2, ang1 = edge(ci, s1, ca, s2, 1)
        b1, b2, ang2 = edge(ci, s1, cb, s2, -1)
        sweep = lambda p, r, x, y: g.arc_pts(p[0], p[1], r, x, x + ((y - x + 180) % 360 - 180), 14)
        pts = [a1, a2] + sweep(ca, s2, ang1, 90 - (c - t1 + t2))
        pts += [P(r2 + s2, c - t1 + t2 + 2 * (t1 - t2) * j / 20) for j in range(21)]
        pts += sweep(cb, s2, 90 - (c + t1 - t2), ang2) + [b1] + sweep(ci, s1, ang2, 270 - c) + sweep(ci, s1, 270 - c, ang1)
        g.poly(pts, HOLE)
        for p, r in ((ci, s1), (ca, s2), (cb, s2)):
            g.circle(p[0], p[1], r, "", TOOLINK, 1)
    g.circle(0, 0, .35 * (r1 - s1), HOLE)
    g.circle(0, 0, r1, "", SOFT, .9, CENTRE)
    g.circle(0, 0, r2, "", SOFT, .9, CENTRE)
    g.dim(0, 0, *P(r1, 180), f"R1 {fg(r1)}", 0)
    g.leader(*P(r2, 100), f"R2 {fg(r2)}", 70, 20)
    return g


calc = Calculator(
    "Tapered-spoke flywheel",
    "Hole positions and rotary-table settings for a flywheel with tapered spokes.",
    [Int("n", "Number of spokes", 6), Num("r1", "Radius on which inner holes lie", 0.440, "in"),
     Num("r2", "Radius on which outer holes lie", 1.367, "in"), Num("d1", "Diameter of inner holes", 0.1875, "in"),
     Num("d2", "Diameter of outer holes", 0.1875, "in"),
     Choice("by", "Place outer holes by", [("a", "Angle from spoke centre line"), ("d", "Distance from spoke centre line")]),
     Num("theta2", "Angle to outer hole centre", 7.0, "deg", show=lambda v: v.by == "a"),
     Num("offset", "Distance to outer hole centre", 0.1666, "in", show=lambda v: v.by == "d")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
