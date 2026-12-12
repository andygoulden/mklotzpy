"""
Co-ordinates for drilling a ring of equally spaced holes using the mill's two slides or a
co-ordinate table, instead of stepping the holes off with dividers.

Angles are measured counter-clockwise from the X axis. Give the position of the bolt-circle centre to
have the co-ordinates relative to some other datum, such as the corner of the plate.

### How it works

Hole *i* is at `x = X0 + R cos(A0 + 360 i / N)`, `y = Y0 + R sin(A0 + 360 i / N)`. The metal left
between neighbouring holes is `2 R sin(180/N)` less the hole diameter.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.n >= 1 and v.r > 0, "Enter at least one hole and a radius greater than zero.")
    need(v.n <= 2000, "That is too many holes.")
    sp = 360 / v.n
    space = 2 * v.r * sind(sp / 2) - v.dh
    if v.n > 1:
        out.value("Spacing between hole edges", space)
        out.value("Centre-to-centre chord", space + v.dh)
        if space < 0:
            out.warn("Holes will overlap!")
    out.pts = [(i + 1, v.a0 + i * sp, v.r * cosd(v.a0 + i * sp) + v.x0, v.r * sind(v.a0 + i * sp) + v.y0)
               for i in range(v.n)]
    out.table(["Hole", "Angle", "X-coord", "Y-coord"], out.pts, 4)


def draw(v, out):
    g = Drawing("Bolt circle")
    edge = v.r + v.dh * 1.1
    g.circle(v.x0, v.y0, edge, PART)
    g.circle(v.x0, v.y0, v.r, "", SOFT, 1, CENTRE)
    g.axis(v.x0 - edge * 1.08, v.y0, v.x0 + edge * 1.08, v.y0)
    g.axis(v.x0, v.y0 - edge * 1.08, v.x0, v.y0 + edge * 1.08)
    for n, a, x, y in out.pts:
        g.circle(x, y, v.dh / 2, HOLE)
        if v.n <= 40:
            g.text(x, y, n, size=11, bold=True)
    if v.x0 or v.y0:
        g.cross(0, 0, 8, TOOLINK)
        g.text(0, 0, "datum", dx=6, dy=10, anchor="w", color=TOOLINK, size=11)
    n, a, x, y = out.pts[0]
    g.dim(v.x0, v.y0, v.x0 + v.r * cosd(v.a0 + 180 / v.n), v.y0 + v.r * sind(v.a0 + 180 / v.n), f"R {fg(v.r)}")
    return g


calc = Calculator(
    "Bolt circle co-ordinates",
    "X-Y positions for any number of equally spaced holes on a circle.",
    [Int("n", "Number of holes", 5), Num("r", "Radius of bolt circle", 1.0),
     Num("dh", "Diameter of bolt holes", 0.5), Num("a0", "Angular offset of first hole", 0.0, "deg"),
     Num("x0", "X offset of bolt circle centre", 0.0), Num("y0", "Y offset of bolt circle centre", 0.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
