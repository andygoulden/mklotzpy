"""
Measure the taper of a socket, such as a Morse taper hole, with two balls of different size and a depth
gauge. Drop in the small ball and measure the depth to its top, then do the same with the large ball.

### How it works

The centres of the balls are `X = (Hs + Rs) - (Hl + Rl)` apart along the axis, and each ball touches the
wall at right angles. So the half angle is `φ = asin((Rl - Rs) / X)`.

### Correction to the original

The DOS program printed `sin φ` as the taper "in/in". The taper per inch of length is really
`tan φ` (on the radius) or `2 tan φ` (on the diameter), and those are the figures given here. For slow tapers
the difference is tiny.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    rs, rl = v.ds / 2, v.dl / 2
    need(rl > rs > 0, "The large ball must be bigger than the small one.")
    x = v.hs + rs - (v.hl + rl)
    need(x > rl - rs, "The balls cannot both fit like this - check the depths.")
    phi = asnd((rl - rs) / x)
    out.main("Taper included angle", 2 * phi, "deg")
    out.value("Taper half angle", phi, "deg")
    out.value("Taper on diameter", 2 * tand(phi), "per unit length", 5)
    out.value("", 24 * tand(phi), "in/ft", 4)
    out.value("Distance between ball centres", x)
    if x < rs + rl:
        out.text("The balls would overlap if both were in the hole together, so measure them one at a time.")
    out.x, out.phi = x, phi


def draw(v, out):
    g = Drawing("Two balls in a tapered hole")
    rs, rl, t = v.ds / 2, v.dl / 2, out.phi
    ys, yl = -v.hs - rs, -v.hl - rl
    R = lambda y: (rl + (y - yl) * sind(t)) / cosd(t)         # wall radius at height y
    bot = ys - 1.6 * rs
    W = R(0) * 1.7
    for s in (1, -1):
        g.poly([(s * R(0), 0), (s * W, 0), (s * W, bot), (s * max(R(bot), 0), bot)])
    g.axis(0, .12 * v.hs, 0, bot)
    g.circle(0, yl, rl, TOOL, TOOLINK)
    g.circle(0, ys, rs, TOOL, TOOLINK)
    g.dim(-W, yl + rl, -W, 0, f"{fg(v.hl)}", 14)
    g.dim(W, ys + rs, W, 0, f"{fg(v.hs)}", -14)
    g.line(0, yl + rl, -W, yl + rl, DIM, .8)
    g.line(0, ys + rs, W, ys + rs, DIM, .8)
    g.text(0, yl, f"ø {fg(v.dl)}", size=12)
    g.text(0, ys, f"ø {fg(v.ds)}", size=12)
    g.caption = f"Included angle {fx(2 * t, 3)}°"
    return g


calc = Calculator(
    "Internal taper from two balls",
    "Angle of a tapered hole measured with two balls and a depth gauge.",
    [Num("ds", "Diameter of small ball", 0.5), Num("hs", "Depth to top of small ball", 2.0),
     Num("dl", "Diameter of large ball", 0.75), Num("hl", "Depth to top of large ball", 1.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
