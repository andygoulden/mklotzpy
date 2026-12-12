"""
Make a sine bar for one particular angle out of two cylinders of different diameters held a fixed distance apart by a
pair of links. A flat plate laid across the cylinders lies at exactly the wanted angle. Lathe-turned diameters are easy to make
accurately, so this can be quicker than setting up a sine bar with gauge blocks.

For two cylinders that touch, with no links, see SINENL.

### How it works

`d2 = 2 R sin(angle/2) + d1`, where `R` is the distance between centres. The cylinders must not touch, so
`d1 + d2` must be less than `2R`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.d1 > 0 and v.r > 0 and 0 < v.ang < 180, "Dimensions must be greater than zero and the angle between 0 and 180 degrees.")
    out.d2 = d2 = 2 * v.r * sind(v.ang / 2) + v.d1
    need((v.d1 + d2) / 2 <= v.r, "The second cylinder is too large to fit. Use a smaller first cylinder or put them further apart.")
    out.main("Diameter of second cylinder (d2)", d2, "in")
    s = (d2 - v.d1) / 2 / v.r
    q = 1 / math.sqrt(1 - s * s)
    out.value("Angle error for 0.001 in error in a diameter", .001 * DPR * .5 * q / v.r, "deg")
    out.value("Angle error for 0.001 in error in r", .001 * DPR * q * abs((d2 - v.d1) / 2 / v.r ** 2), "deg")


def draw(v, out):
    return picture(v.d1, out.d2, v.r, v.ang, True)


def picture(d1, d2, r, ang, link):
    g = Drawing("Cylinders standing on a flat surface")
    r1, r2 = d1 / 2, d2 / 2
    x2 = math.sqrt(max(0, r * r - (r2 - r1) ** 2))
    g.rect(-2.2 * r1 - .1 * r, -.08 * r, x2 + 1.5 * r2 + .1 * r, 0, PART2)
    g.circle(0, r1, r1)
    g.circle(x2, r2, r2)
    t = lambda x, o: (x * cosd(ang) - (r1 + o) * sind(ang), r1 + x * sind(ang) + (r1 + o) * cosd(ang))
    a, b = -1.4 * r1 - .05 * r, (r * 1.12 + r2 * .6)
    g.poly([t(a, 0), t(b, 0), t(b, .07 * r), t(a, .07 * r)], TOOL, TOOLINK)
    if link:
        g.line(0, r1, x2, r2, SOFT, 6)
        for x, y in ((0, r1), (x2, r2)):
            g.circle(x, y, .025 * r, "#ffffff")
        g.dim(0, r1, x2, r2, f"r {fg(r)}", -18)
    g.text(0, 0, f"ø {fx(d1)}", dy=24, size=12)
    g.text(x2, 0, f"ø {fx(d2)}", dy=24, size=12, bold=True)
    x0 = -r1 / tand(ang / 2)
    g.caption = f"The plate lies at {fg(ang)}°"
    return g


calc = Calculator(
    "Sine bar from two cylinders and links",
    "Diameter of the second cylinder for a fixed-angle sine bar.",
    [Num("d1", "Diameter of first cylinder (d1)", 0.375, "in"), Num("r", "Distance between cylinder centres (r)", 3.0, "in"),
     Num("ang", "Desired angle", 10.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
