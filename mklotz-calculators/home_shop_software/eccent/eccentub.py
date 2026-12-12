"""
A neater way to turn eccentrics in a three-jaw chuck: slip the bar into a short piece of thick tube
with a slot cut in its wall, so that one chuck jaw passes through the slot and bears directly on the
work while the other two grip the tube.

### How it works

With bar radius `R`, offset `e` and `r = R - e`, the tube's outside diameter must be
`2 sqrt(7 R² - 9 R r + 3 r²)`. The bore of the tube is the diameter of the bar. One jaw touches the bar and
the other two touch the tube, so all three are at the same distance from the offset centre.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    R = v.D / 2
    need(R > 0 and 0 < v.e < R, "The offset must be greater than zero and less than the stock radius.")
    r = R - v.e
    out.t = 2 * math.sqrt(7 * R * R - 9 * R * r + 3 * r * r)
    out.main("Outside diameter of tube", out.t, "in")
    out.value("Bore of tube", v.D, "in")
    out.value("Wall thickness", (out.t - v.D) / 2, "in")


def draw(v, out):
    R, e, T = v.D / 2, v.e, out.t / 2
    g = Drawing("Slotted tube in a three-jaw chuck")
    j = R - e                         # jaw distance from the chuck centre
    w = .3 * R
    g.circle(0, -e, T, PART2)
    g.rect(-w * .7, j - .02 * R, w * .7, T - e + .02 * R, HOLE, INK, 1)
    g.circle(0, -e, R, PART)
    for a in (90, 210, 330):
        c, s = cosd(a), sind(a)
        box = [(j, -w / 2), (j + .9 * R, -w / 2), (j + .9 * R, w / 2), (j, w / 2)]
        g.poly([(x * c - y * s, x * s + y * c) for x, y in box], TOOL, TOOLINK)
    g.cross(0, 0, 8, TOOLINK)
    g.cross(0, -e, 8)
    g.text(0, 0, "chuck centre", dx=12, dy=-6, anchor="w", size=11, color=TOOLINK)
    g.dim(-R, -e, R, -e, f"stock ø {fg(v.D)}", -24)
    g.leader(T * cosd(-70), -e + T * sind(-70), f"tube ø {fx(out.t)}", 70, 14)
    return g


calc = Calculator(
    "Eccentric turning - slotted tube",
    "Outside diameter of a slotted tube that offsets work in a three-jaw chuck.",
    [Num("D", "Diameter of parent stock", 1.0, "in"), Num("e", "Required eccentric offset", 0.1, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
