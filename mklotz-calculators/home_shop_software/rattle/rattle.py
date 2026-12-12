"""
Measure a large bore with a stick. Cut a rod slightly shorter than the bore and round or point its ends. Hold one end still
against the bore and see how far the other end can swing from side to side, then this turns the length and the swing into the
diameter. Guy Lautard describes it in *The Machinist's Bedside Reader 1*, page 11.

It also works for inside calipers, which are less likely to be sprung out of true if you set them to rattle slightly.

### How it works

At each end of its swing the stick is a chord of the bore, leaning at `t` to the diameter through the fixed end, where
`sin t = swing / (2 × stick)`. So `diameter = stick / cos t`.

The DOS version used a slightly different approximation, which agrees to about a millionth of the diameter.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.stick > 0 and 0 <= v.rattle < 1.4 * v.stick, "The rattle must be small compared with the stick.")
    t = asnd(v.rattle / 2 / v.stick)
    out.d = v.stick / cosd(t)
    out.main("Diameter", out.d, places=6)
    out.value("Diameter - stick", out.d - v.stick, places=6)
    out.value("Change in diameter for 1% error in rattle", v.stick * .01 * tand(t) ** 2 / cosd(t), places=6)
    out.t = t


def draw(v, out):
    g = Drawing("Stick rattling in the bore", caption=None or "Drawn to scale")
    R, t = out.d / 2, out.t
    g.circle(0, 0, R, HOLE, INK, 2.2)
    p = (0, -R)
    for s in (1, -1):
        q = (p[0] + s * v.stick * sind(t), p[1] + v.stick * cosd(t))
        g.line(*p, *q, TOOLINK, 2.4 if s > 0 else 1.4, None if s > 0 else DASH)
        g.dot(*q, 3, TOOLINK)
    g.axis(0, -1.05 * R, 0, 1.12 * R)
    y = p[1] + v.stick * cosd(t)
    g.dim(-v.stick * sind(t), y, v.stick * sind(t), y, f"rattle {fg(v.rattle)}", -26 if v.rattle < .3 * R else -12)
    g.text(v.stick * sind(t) / 2, -.2 * R, f"stick {fg(v.stick)}", dx=12, anchor="w", color=TOOLINK)
    g.dot(*p, 4)
    g.text(0, 0, f"ø {fx(out.d, 5)}", dx=-12, anchor="e")
    return g


calc = Calculator(
    "Bore diameter by rattling a stick",
    "Measure a large bore from a stick's length and its side-to-side swing.",
    [Num("stick", "Length of stick or caliper setting", 4.0), Num("rattle", "Rattle distance (peak to peak)", 0.2)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
