"""
Make a collet for square or hexagonal stock without a broach. Bore a round hole, then saw one slot
per corner of the stock: the corners drop into the slots and the curved lands between them grip the
flats.

### How it works

For stock with `N` sides, `F` across the flats and a slot of width `W`, the lands just touch the
flats beside each slot when the bore is

`D = 2 sqrt( (W/2)² + (F / (2 cos θ) - (W/2) tan θ)² )`, with `θ = 180 / N`.

The formula only suits an even number of sides: use 4, 6 or perhaps 8.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.n >= 3 and v.af > 0 and v.sw >= 0, "Use three or more sides and positive dimensions.")
    t = 180 / v.n
    out.d = 2 * math.sqrt(0.25 * v.sw ** 2 + (0.5 * v.af / cosd(t) - 0.5 * v.sw * tand(t)) ** 2)
    out.main("Required collet bore diameter", out.d, "in")
    out.value("Across corners of stock", v.af / cosd(t), "in")
    if v.n % 2:
        out.warn("The equation is only valid for stock with an even number of sides.")


def draw(v, out):
    g = Drawing("Collet bore and slots")
    n, R = v.n, out.d / 2
    body = R * 1.9
    g.circle(0, 0, body, PART)
    g.circle(0, 0, R, HOLE)
    for i in range(n):
        a = 360 / n * i + 180 / n
        c, s, h = cosd(a), sind(a), v.sw / 2
        g.poly([(0.8 * R * c - h * s, 0.8 * R * s + h * c), (body * c - h * s, body * s + h * c),
                (body * c + h * s, body * s - h * c), (0.8 * R * c + h * s, 0.8 * R * s - h * c)], HOLE, INK, 1)
    rc = v.af / 2 / cosd(180 / n)
    g.circle(0, 0, R, "", TOOLINK, 1.6)
    g.poly([(rc * cosd(360 / n * i + 180 / n), rc * sind(360 / n * i + 180 / n)) for i in range(n)], TOOL, TOOLINK)
    g.dim(0, -v.af / 2, 0, v.af / 2, f"A/F {fg(v.af)}") if n % 4 == 0 else g.text(0, 0, f"A/F {fg(v.af)}", color=DIM)
    g.leader(R * cosd(0), R * sind(0), f"bore ø {fx(out.d)}", 120, -60)
    return g


calc = Calculator(
    "Collet bore for square or hex stock",
    "Round bore size for a slotted collet that grips polygonal bar.",
    [Int("n", "Number of stock polygon sides", 6), Num("af", "Stock across flats dimension", 3 / 16, "in"),
     Num("sw", "Collet slot width", 0.045, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
