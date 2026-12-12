"""
A knurl tracks cleanly only if a whole number of its teeth fits round the work. Otherwise the second
turn falls between the marks of the first and the pattern is spoiled. This gives the nearest diameter at or
below your nominal size that will knurl properly.

### How it works

The tooth spacing of the wheel is `π × wheel diameter / teeth`. The work's circumference must be a whole
multiple of that spacing.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import tooth_outline


def compute(v, out):
    need(v.dk > 0 and v.nk > 0 and v.d0 > 0, "All values must be greater than zero.")
    p = PI * v.dk / v.nk
    m = math.floor(PI * v.d0 / p + 1e-9)
    need(m >= 1, "The workpiece is smaller than one tooth of the knurl.")
    out.d = m * p / PI
    out.main("Workpiece diameter for perfect knurling", out.d, "in", 3)
    out.value("Next size up", (m + 1) * p / PI, "in", 3)
    out.value("Spacing between knurl teeth", p, "in", 3)
    out.value("Crests formed round the workpiece", m)
    out.value("Required workpiece circumference", m * p, "in", 3)
    out.m = m


def draw(v, out):
    g = Drawing("Knurling wheel and work")
    r, k = out.d / 2, v.dk / 2
    d = min(r, k) * .07
    if out.m <= 400:
        g.poly(tooth_outline(out.m, r - d / 2, r, r - d))
    else:
        g.circle(0, 0, r)
    g.poly(tooth_outline(v.nk, k, k + d / 2, k - d / 2, r + k - d / 2, 0, 180 + 180 / v.nk), TOOL, TOOLINK)
    g.circle(r + k - d / 2, 0, k * .2, HOLE)
    g.dim(-r * cosd(35), r * sind(35), r * cosd(35), -r * sind(35), f"ø {fx(out.d, 3)}")
    g.text(0, -r, f"{out.m} crests", dy=16, size=12)
    g.text(r + k - d / 2, -k, f"{v.nk} teeth", dy=16, size=12, color=TOOLINK)
    return g


calc = Calculator(
    "Knurling diameter",
    "Adjust the workpiece diameter so a knurl tracks perfectly.",
    [Num("dk", "Diameter of knurl wheel", 0.625, "in"), Int("nk", "Number of teeth on knurl wheel", 40),
     Num("d0", "Nominal diameter of workpiece", 0.87, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
