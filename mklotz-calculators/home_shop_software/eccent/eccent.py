"""
Turn an eccentric in an ordinary three-jaw chuck by putting a packing piece between the work and one
jaw. This gives the thickness of packing needed for a wanted offset, allowing for the width of the
jaws' gripping faces.

### How it works

With packing under one jaw, the work moves away from that jaw and settles between the other two. For
work of radius `r`, offset `e` and jaw width `w`, the packing is
`1.5 e - r + sqrt(4 r² - 3 e² + 2 sqrt(3) e w - w²) / 2`, as long as the work bears on the corners of the two
unpacked jaws. When the jaws are wide compared with the offset it bears on their flat faces, and the
packing is simply `1.5 e`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    w, e, r, q = v.w, v.e, v.d / 2, math.sqrt(3)
    need(w >= 0 and e > 0 and r > 0, "Dimensions must be greater than zero.")
    need(e <= (r + w) / q, "The work will fall through the unpacked jaws: the offset is too large for this diameter.")
    flat = w > q * e
    p = 1.5 * e if flat else 1.5 * e - r + 0.5 * math.sqrt(4 * r * r - 3 * e * e + 2 * e * w * q - w * w)
    out.main("Required packing size", p, "in")
    out.value("Total throw of the eccentric", 2 * e, "in")
    out.value("Work bears on", "flat faces of the jaws" if flat else "corners of the unpacked jaws")
    out.p = p


def draw(v, out):
    w, e, r, p = v.w, v.e, v.d / 2, out.p
    g = Drawing("Packed work in a three-jaw chuck")
    R = r + p - e                      # jaw faces: distance from the chuck centre
    for a in (90, 210, 330):
        c, s = cosd(a), sind(a)
        box = [(R, -w / 2), (R + .8 * r, -w / 2), (R + .8 * r, w / 2), (R, w / 2)]
        g.poly([(x * c - y * s, x * s + y * c) for x, y in box], PART2)
    g.circle(0, -e, r, PART)
    g.rect(-w * .8, R - p, w * .8, R, TOOL, TOOLINK)
    g.cross(0, 0, 8, TOOLINK)
    g.cross(0, -e, 8)
    g.leader(w * .8, R - p / 2, f"packing {fx(p)}", 60, -16, TOOLINK)
    g.dim(-.35 * r, 0, -.35 * r, -e, f"offset {fg(e)}", -12)
    g.line(-.35 * r, 0, 0, 0, DIM, .8)
    g.line(-.35 * r, -e, 0, -e, DIM, .8)
    g.dim(0, -e, r * cosd(-20), -e + r * sind(-20), f"R {fg(r)}")
    g.text(0, 0, "chuck centre", dx=12, dy=-2, anchor="w", size=11, color=TOOLINK)
    return g


calc = Calculator(
    "Eccentric turning - packing size",
    "Packing under one jaw of a three-jaw chuck to turn an eccentric.",
    [Num("w", "Width of chuck jaws", 0.125, "in"), Num("d", "Diameter of workpiece", 1.5625, "in"),
     Num("e", "Required eccentric offset", 0.28125, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
