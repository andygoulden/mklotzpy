"""
Will the connecting rod hit the bottom edge of the cylinder (or the crosshead guide)? This finds the
clearance between the rod's centre line and the cylinder edge at the worst point, when crank and rod
are at right angles. Half the width of the rod must be less than this clearance.

### How it works

With the rod at right angles to the crank, the distance from gudgeon pin to crank centre is
`sqrt(R² + L²)` and the rod leans at `phi = atan(R / L)`. The rest is the geometry of similar triangles
between the rod's centre line, the cylinder axis and the bottom edge of the wall. The numbered points
match the sketch that came with the original program.

### Correction to the original

In the sketch, triangle 2-3-5 has its right angle at point 2, so the clearance 2-3 is `d35 × cos phi`.
The DOS program divided by `cos phi` instead, which made the clearance look larger than it is (by about
6% with the default dimensions). This version uses the corrected formula and also shows the original
program's figure for comparison.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(min(v.conl, v.r, v.d) > 0, "Dimensions must be greater than zero.")
    need(v.r < v.conl, "The crank radius must be smaller than the connecting rod length.")
    xa = math.hypot(v.r, v.conl)
    cp, sp = v.conl / xa, v.r / xa
    d34 = v.d / 2
    d45 = (xa - v.w) * sp / cp
    d35 = d34 - d45
    d23, d13 = d35 * cp, d34 / cp
    out.main("Clearance, con rod centreline to cylinder bottom", d23)
    if d23 <= 0:
        out.warn("The rod's centre line passes through the cylinder wall - this layout will foul.")
    if v.w > xa:
        out.warn("At this point the gudgeon pin would be below the bottom of the cylinder.")
    out.value("Rod lean angle phi", acsd(cp), "deg")
    out.value("Distance, gudgeon pin to crank centre", xa)
    for n, x in (("3-4 (half the bore)", d34), ("4-5", d45), ("3-5", d35), ("2-3", d23), ("1-3", d13),
                 ("1-2", d13 - d23), ("1-4", d34 * sp / cp), ("2-5", d35 * sp)):
        out.value("Distance " + n, x)
    out.value("Clearance as printed by the original DOS program", d35 / cp)
    out.xa, out.phi, out.d45 = xa, acsd(cp), d45


def draw(v, out):
    g = Drawing("Worst case: rod at right angles to crank")
    xa, h, w = out.xa, v.d / 2, v.w
    t = 0.12 * v.d
    top = max(xa + 0.5 * v.d, w + 0.5 * v.d)
    for s in (1, -1):
        g.rect(s * h, w, s * (h + t), top, PART)
    g.rect(-h, xa - 0.25 * v.d, h, xa + 0.35 * v.d, PART2)
    g.axis(0, -v.r * 1.15, 0, top * 1.03)
    px, py = v.conl * sind(out.phi), xa - v.conl * cosd(out.phi)
    g.circle(0, 0, v.r, "", SOFT, 1, DASH)
    g.line(0, 0, px, py, INK, 4)
    g.line(px, py, 0, xa, TOOLINK, 3)
    for p in ((0, 0), (px, py), (0, xa)):
        g.dot(*p, 5)
    g.line(0, w, h, w, DIM, 1, DASH)
    u = (xa - w) * tand(out.phi)
    # foot of the perpendicular from the wall's bottom edge to the rod
    c, s = cosd(out.phi), sind(out.phi)
    k = (h - u) * c
    g.line(h, w, h - k * c, w - k * s, GOOD, 2.4)
    g.leader(h - k * c / 2, w - k * s / 2, f"clearance {fx(k)}", 110, 40, GOOD)
    g.angle(0, xa, -90, -90 + out.phi, f"phi {fx(out.phi, 2)}°", 60)
    g.dim(-h - t, 0, -h - t, w, f"{fg(w)}", 22)
    g.text(px, py, "crank pin", dx=10, anchor="w", size=11, color=SOFT)
    g.text(0, 0, "crank centre", dx=-8, dy=12, anchor="e", size=11, color=SOFT)
    return g


calc = Calculator(
    "Connecting rod clearance",
    "Clearance between the connecting rod and the bottom of the cylinder at the worst crank angle.",
    [Num("conl", "Connecting rod length (centre-to-centre)", 2.4), Num("r", "Crank radius", 0.6),
     Num("w", "Height of cylinder bottom above crank centre", 1.5), Num("d", "Cylinder diameter", 1.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
