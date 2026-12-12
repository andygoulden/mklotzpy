"""
Turn a bucket into a measuring vessel: find how far up the sloping side to make marks that divide the
volume into equal parts.

### How it works

A bucket is a frustum of a cone with volume `π h (r² + r R + R²) / 3`. For each fraction of that
volume the height is found directly from `r(h) = r + k h`, then converted to a distance measured
along the slanting side, which is where the mark is made. (The original program hunted for the height
in small steps, so its last decimal place can differ slightly from this exact solution.)
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    rb, rs = v.db / 2, v.ds / 2
    need(rb > 0 and rs >= 0 and v.sh > 0 and v.n >= 1, "Dimensions must be greater than zero.")
    need(abs(rb - rs) < v.sh, "The slant height is too short for these diameters.")
    th = asnd((rb - rs) / v.sh)
    h = v.sh * cosd(th)
    vol = PI * h * (rs * rs + rs * rb + rb * rb) / 3
    out.main("Total volume of bucket", vol, "cubic units", 3)
    out.value("Vertical height", h, places=3)
    k = (rb - rs) / h
    out.marks = []
    for i in range(1, v.n + 1):
        vi = i * vol / v.n
        if abs(k) < 1e-9:
            hi = vi / (PI * rs * rs)
        else:
            c = rs ** 3 + 3 * k * vi / PI
            hi = (math.copysign(abs(c) ** (1 / 3), c) - rs) / k
        out.marks.append((f"{i}/{v.n}", vi, hi / cosd(th), hi))
    out.table(["Fraction", "Volume", "Slant height", "Vertical height"], out.marks, 3, "Marks, measured from the bottom")
    out.h = h


def draw(v, out):
    rb, rs, h = v.db / 2, v.ds / 2, out.h
    g = Drawing("Marks on the side of the bucket")
    g.poly([(-rs, 0), (rs, 0), (rb, h), (-rb, h)], WATER)
    for f, _, s, hi in out.marks:
        r = rs + (rb - rs) * hi / h
        g.line(-r, hi, r, hi, DIM, 1, DASH)
        if v.n <= 12:
            g.text(r, hi, f"{f}  →  {fx(s, 3)}", dx=8, anchor="w", color=DIM)
    g.dim(-rb, h, rb, h, f"ø {fg(v.db)}", 18)
    g.dim(-rs, 0, rs, 0, f"ø {fg(v.ds)}", -18)
    g.dim(-rs, 0, -rb, h, f"slant {fg(v.sh)}", 22)
    return g


calc = Calculator(
    "Bucket calibration",
    "Where to mark a tapered bucket so that it measures equal volumes.",
    [Num("db", "Diameter of bucket big end", 4.0), Num("ds", "Diameter of bucket small end", 3.0),
     Num("sh", "Slant height of bucket", 6.0), Int("n", "Divide volume into how many parts", 4)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
