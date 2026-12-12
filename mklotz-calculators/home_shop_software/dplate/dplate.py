"""
Make an accurate dividing plate without owning a dividing head. Turn a set of identical discs so that
they fit exactly round a central disc, each touching its neighbours. The gaps between the discs then
divide the circle very precisely, and any small errors are shared between all of them.

### How it works

For `N` discs round a central disc of radius `Rc`, neighbouring discs touch when
`Rd = Rc s / (1 - s)`, with `s = sin(180/N)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.n >= 3 and v.dc > 0, "Use three or more divisions and a diameter greater than zero.")
    s = sind(180 / v.n)
    out.rd = v.dc / 2 * s / (1 - s)
    out.main("Disc diameter", 2 * out.rd, places=6)
    out.value("Circle through disc centres (diameter)", v.dc + 2 * out.rd)
    out.value("Diameter over the discs", v.dc + 4 * out.rd)


def draw(v, out):
    g = Drawing("Discs round a central disc")
    rc, rd = v.dc / 2, out.rd
    for i in range(min(v.n, 200)):
        a = 90 + 360 / v.n * i
        g.circle((rc + rd) * cosd(a), (rc + rd) * sind(a), rd, PART if i else TOOL, INK if i else TOOLINK)
    g.circle(0, 0, rc, PART2)
    g.dim(-rc, 0, rc, 0, f"ø {fg(v.dc)}")
    g.leader(0, rc + rd, f"ø {fx(2 * rd)}", 60, -10)
    return g


calc = Calculator(
    "Dividing plate from discs",
    "Size of touching discs that divide a circle without a dividing head.",
    [Int("n", "Number of divisions", 14), Num("dc", "Diameter of central mounting disc", 112.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
