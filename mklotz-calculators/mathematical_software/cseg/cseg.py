"""
Work out everything about a segment of a circle (the piece cut off by a straight line) from any two of its measurements. It covers arches, curved windows, flats milled on round bar and
finding a large radius from its chord and height.

Fill in exactly two of the boxes and leave the others blank.

### How it works

With radius `r` and angle `A`: chord = `2 r sin(A/2)`, height = `r (1 - cos(A/2))`, arc = `r A` and area = `r² (A - sin A) / 2`, with `A` in radians. When the arc and either the chord
or height are known there is no formula, so the angle is found by trial.

If the radius and chord are given, the segment smaller than a semicircle is assumed. Where an arc and a height fit two different segments, the flatter one is given.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


NAMES = {"r": "Radius", "a": "Included angle", "c": "Chord", "h": "Height (sagitta)", "s": "Arc length"}


def find(f, target, lo, hi):
    """Solve f(t) = target for f rising or falling steadily between lo and hi."""
    up = f(hi) > f(lo)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) < target) == up else (lo, m)
    return (lo + hi) / 2


def compute(v, out):
    k = {n: v[n] for n in NAMES if v[n] is not None}
    need(len(k) == 2, f"Fill in exactly two boxes and leave the rest blank ({len(k)} filled in now).")
    need(min(k.values()) > 0, "The values must be greater than zero.")
    r, a, c, h, s = (k.get(n) for n in NAMES)
    if a is not None:
        need(a < 360, "The angle must be less than 360 degrees.")
        t = a * RPD / 2                                     # t is half the included angle
        r = r or (c / 2 / math.sin(t) if c else h / (1 - math.cos(t)) if h else s / 2 / t)
    elif r and c:
        need(c <= 2 * r, "The chord cannot be longer than the diameter.")
        t = math.asin(min(1, c / 2 / r))
    elif r and h:
        need(h < 2 * r, "The height must be less than the diameter.")
        t = math.acos(1 - h / r)
    elif r and s:
        need(s < TWOPI * r, "The arc is longer than the whole circle.")
        t = s / 2 / r
    elif c and h:
        r = (4 * h * h + c * c) / 8 / h
        t = 2 * math.atan2(2 * h, c)
    elif c and s:
        need(c < s, "The arc must be longer than the chord.")
        t = find(lambda t: math.sin(t) / t, c / s, 1e-9, PI)
        r = s / 2 / t
    else:
        peak = 2.331122370414423                            # (1 - cos t) / t is greatest here
        f = lambda t: math.sin(t / 2) ** 2 / t              # = (1 - cos t) / 2t = height / arc
        need(h / s <= f(peak), "The height is too great for that length of arc.")
        t = find(f, h / s, 1e-9, peak)
        r = s / 2 / t
    out.r, out.t = r, t
    vals = {"r": r, "a": 2 * t * DPR, "c": 2 * r * math.sin(t), "h": 2 * r * math.sin(t / 2) ** 2, "s": 2 * r * t}
    for n, name in NAMES.items():
        out.value(name, vals[n], "deg" if n == "a" else "", main=n not in k)
    out.main("Area of segment", r * r * (t - math.sin(t) * math.cos(t)))
    out.value("Area of sector (pie slice)", r * r * t)


def draw(v, out):
    g = Drawing("Segment of a circle")
    r, t = out.r, out.t * DPR
    h = r * (1 - cosd(t))
    x, y = r * sind(t), r * cosd(t)
    g.poly(g.arc_pts(0, 0, r, 90 - t, 90 + t, 90))
    if t > 12:
        g.circle(0, 0, r, "", SOFT, 1, DASH)
        g.line(0, 0, x, y, SOFT, 1, DASH)
        g.line(0, 0, -x, y, SOFT, 1, DASH)
        g.cross(0, 0)
        g.angle(0, 0, 90 - t, 90 + t, f"{fx(2 * t, 2)}°", 34)
        g.text(x / 2, y / 2, f"r {fx(r)}", dx=10, anchor="w")
    g.dim(-x, y, x, y, f"chord {fx(2 * x)}", -16 if t < 90 else 16)
    g.dim(0, y, 0, r, f"height {fx(h)}", 0)
    g.text(r * sind(-t * .6), r * cosd(t * .6), f"arc {fx(2 * r * out.t)}", dx=-12, dy=-12, anchor="e", color=TOOLINK)
    return g


calc = Calculator(
    "Segment of a circle",
    "Radius, angle, chord, height, arc and area from any two of them.",
    [Num("r", "Radius of segment", 2.0, optional=True), Num("a", "Included angle", 90.0, "deg", optional=True), Num("c", "Chord", None, optional=True),
     Num("h", "Height (sagitta)", None, optional=True), Num("s", "Arc length", None, optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
