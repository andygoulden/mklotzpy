"""
Swing the lathe's compound slide to a shallow angle and its dial becomes a fine feed: with a 10:1
reduction, one thousandth on the dial moves the tool one ten-thousandth towards the work.

### How it works

If the slide is set at angle `A` to the lathe axis, moving it a distance `s` advances the tool
`s × sin A` towards the work, so `A = asin(ratio)`. Check how your own compound is marked: many are
graduated from the cross-slide instead, in which case set the complement.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(0 < v.ratio <= 1, "The ratio must be greater than 0 and no more than 1.")
    a = asnd(v.ratio)
    out.main("Compound angle from lathe axis", a, "deg")
    out.value("", dms(a))
    out.value("Complement of this angle", 90 - a, "deg")
    out.value("", dms(90 - a))
    out.value("Diameter change per unit of slide travel", 2 * v.ratio)
    out.a = a


def draw(v, out):
    a = out.a
    g = Drawing("Compound slide angle, seen from above")
    L = 10
    ex, ey = L * cosd(a), L * sind(a)
    g.rect(-3, ey + 0.4, L + 3, ey + 2.8)
    g.axis(-3.5, ey + 1.6, L + 3.5, ey + 1.6)
    g.text(L / 2, ey + 1.6, "work", size=12, bg=PART)
    g.line(0, 0, ex, 0, SOFT, 1, DASH)
    g.line(ex, 0, ex, ey, SOFT, 1, DASH)
    g.line(0, 0, ex, ey, TOOLINK, 3, arrow="last")
    g.angle(0, 0, 0, a, f"{fx(a, 3)}°", 70 if a > 20 else 130)
    g.dim(0, 0, ex, ey, "slide movement 1", 14)
    g.dim(ex, 0, ex, ey, f"infeed {fg(v.ratio)}", -16)
    return g


calc = Calculator(
    "Compound slide angle for fine feeds",
    "Angle that makes the compound slide advance the tool by a fraction of its travel.",
    [Num("ratio", "Required movement ratio", 0.1, help="Tool infeed divided by slide travel, e.g. 0.1")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
