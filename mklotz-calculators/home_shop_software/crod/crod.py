"""
Where is the piston at each crank angle? Use it for valve and port timing, for setting an engine up
with a degree wheel, or to see how the connecting rod makes the piston's motion uneven.

### How it works

At crank angle `A` from top dead centre, the gudgeon pin is at
`X = R cos A + sqrt(L² - R² sin² A)` from the crank centre, and `Z = R + L - X` below its top
position. With a short rod the piston is already past mid-stroke when the crank has turned 90°.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def pos(v, a):
    s = v.r * sind(a)
    return v.r * cosd(a) + math.sqrt(v.conl ** 2 - s * s)


def compute(v, out):
    need(0 < v.r < v.conl, "The crank radius must be greater than zero and less than the rod length.")
    out.rows = [(a, pos(v, a), v.r + v.conl - pos(v, a)) for a in frange(0, 180, v.da)]
    out.value("Stroke", 2 * v.r, places=3)
    out.value("Piston travel from TDC at 90 deg", v.r + v.conl - pos(v, 90), places=3)
    out.value("Crank angle at mid-stroke", acsd(v.r / (2 * v.conl)), "deg", 2)
    out.table(["A (deg)", "X from crank centre", "Z from TDC"], out.rows, 3, "Gudgeon pin position (0 = TDC, 180 = BDC)")


def draw(v, out):
    g = Drawing(f"Crank at {fg(v.show)}° from top dead centre")
    a = v.show
    px, py, y = v.r * sind(a), v.r * cosd(a), pos(v, a)
    b = 0.8 * v.r
    g.circle(0, 0, v.r, "", SOFT, 1, DASH)
    g.axis(0, -1.15 * v.r, 0, v.r + v.conl + b)
    for s in (1, -1):
        g.rect(s * b, v.conl - 1.2 * v.r, s * b * 1.18, v.conl + v.r + b, PART)
    g.rect(-b, y - 0.35 * v.r, b, y + 0.5 * v.r, PART2)
    g.line(0, 0, px, py, INK, 4)
    g.line(px, py, 0, y, TOOLINK, 3)
    for p in ((0, 0), (px, py), (0, y)):
        g.dot(*p, 5)
    g.angle(0, 0, 90, 90 - a, f"{fg(a)}°", 26)
    g.dim(-b * 1.18, 0, -b * 1.18, y, f"X {fx(y, 3)}", 18)
    g.dim(b * 1.18, y, b * 1.18, v.r + v.conl, f"Z {fx(v.r + v.conl - y, 3)}", -18)
    c = Chart("Gudgeon pin position", "Crank angle from TDC (deg)", "Distance", xticks=[0, 30, 60, 90, 120, 150, 180])
    c.line([r[0] for r in out.rows], [r[1] for r in out.rows], "X from crank centre")
    c.line([r[0] for r in out.rows], [r[2] for r in out.rows], "Z from top dead centre")
    return [g, c]


calc = Calculator(
    "Piston position vs crank angle",
    "Gudgeon pin position for every crank angle, from rod length and crank radius.",
    [Num("conl", "Connecting rod length", 2.4), Num("r", "Crank radius", 0.6),
     Num("da", "Angular increment for the table", 5.0, "deg"), Num("show", "Crank angle to draw", 60.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
