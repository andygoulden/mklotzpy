"""
The height of stack needed to set a sine bar to an angle, with the gauge blocks to build it. It also shows how
sensitive the angle is to small errors. Inch blocks are assumed for the block list; the stack height itself is in whatever units you use for
the sine bar's length.

### How it works

`stack = roll distance × sin(angle)`. As the angle nears 90° the setting becomes very sensitive, so for steep angles set
the complement instead. The fewest possible blocks from a standard 81-piece inch set are chosen.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gageblocks import report, draw_stack


def compute(v, out):
    t = v.deg if v.mode == "d" else abs(v.dd) + v.mm / 60 + v.ss / 3600
    need(v.roll > 0 and 0 < t <= 90, "The angle must be between 0 and 90 degrees.")
    s = v.roll * sind(t)
    out.main("Stack height", s, places=6)
    out.value("Angle", t, "deg", 6)
    out.value("", dms(t))
    if t < 90:
        out.value("Angle error for .001 error in stack height", .001 * DPR / (v.roll * cosd(t)), "deg", 6)
        out.value("Angle error for .001 error in roll distance", .001 * DPR * s / (v.roll ** 2 * cosd(t)), "deg", 6)
    out.s, out.t = s, t
    out.b = report(out, s)


def draw(v, out):
    g = Drawing("Sine bar setting")
    L, t, s = v.roll, out.t, out.s
    rr = .045 * L
    c1, c2 = (0, rr), (L * cosd(t), rr + s)
    q = lambda x, o: (c1[0] + x * cosd(t) - o * sind(t), c1[1] + x * sind(t) + o * cosd(t))
    g.poly([q(-.06 * L, 0), q(1.06 * L, 0), q(1.06 * L, .12 * L), q(-.06 * L, .12 * L)], PART2)
    g.circle(*c1, rr)
    g.circle(*c2, rr)
    g.line(-.15 * L, 0, 1.35 * L, 0, INK, 2)
    if out.b:
        draw_stack(g, out.b, c2[0] - .07 * L, 0, .14 * L)
    else:
        g.rect(c2[0] - .07 * L, 0, c2[0] + .07 * L, s, TOOL, TOOLINK)
    g.dim(*q(0, .12 * L), *q(L, .12 * L), fg(L), 18)
    g.dim(c2[0] - .07 * L, 0, c2[0] - .07 * L, s, fx(s), 14)
    g.angle(0, 0, 0, t, f"{fx(t)}°", 70)
    return g


calc = Calculator(
    "Sine bar stack",
    "Stack height and gauge blocks for setting a sine bar.",
    [Num("roll", "Distance between sine bar rolls", 5.0), Choice("mode", "Enter angle as", [("d", "Decimal degrees"), ("x", "Degrees, minutes, seconds")]),
     Num("deg", "Angle", 4.93468141, "deg", show=lambda v: v.mode == "d"), Num("dd", "Degrees", 30.0, "deg", show=lambda v: v.mode == "x"),
     Num("mm", "Minutes", 7.0, "min", show=lambda v: v.mode == "x"), Num("ss", "Seconds", 30.0, "sec", show=lambda v: v.mode == "x")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
