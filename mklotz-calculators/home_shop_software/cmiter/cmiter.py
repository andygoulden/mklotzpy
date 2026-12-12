"""
Table-saw settings for flat pieces that are glued edge to edge into a tapered, many-sided shape such
as a planter, hopper, lamp shade or segmented column.

**Slope** is the angle of each side from the horizontal: 90° gives a straight-sided box and 0° gives a
flat picture frame.

### How it works

For `N` sides at slope `S`:

* mitre gauge `M = atan(1 / (cos S × tan(180/N)))`
* blade tilt for a mitred corner `= atan(cos M × tan S)`
* blade tilt for a butted edge `= atan(cos M / tan S)` - the cut that lets the pieces sit flat on a
  surface.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    n, s = v.n, v.s
    need(n >= 3 and 0 <= s <= 90, "Use three or more sides and a slope from 0 to 90 degrees.")
    if s == 90:
        mg, btm, btb = 90.0, 180 / n, 0.0
    else:
        mg = atand(1 / (cosd(s) * tand(180 / n)))
        btm = atand(cosd(mg) * tand(s))
        btb = atand(cosd(mg) / tand(s)) if s else 90.0
    out.main("Miter gauge angle", mg, "deg")
    out.main("Blade tilt (mitered)", btm, "deg")
    out.value("Blade tilt (butted)", btb, "deg")
    out.mg, out.btm = mg, btm


def draw(v, out):
    n, s = v.n, v.s
    g = Drawing("Assembled shape")
    R, run, rise = 1.0, 0.55 * cosd(s), 0.55 * sind(s)
    a0 = -90 + 180 / n
    R2 = R - run / cosd(180 / n)
    ring = lambda q: [(q * cosd(a0 + 360 / n * i), q * sind(a0 + 360 / n * i)) for i in range(n)]
    g.poly(ring(R))
    g.poly(ring(R2), HOLE)
    for p, q in zip(ring(R), ring(R2)):
        g.line(*p, *q)
    g.text(0, 0, "plan view", color=SOFT, size=11)
    ap = R * cosd(180 / n)
    x = 2.6
    g.poly([(x - ap, 0), (x + ap, 0), (x + ap - run, rise + 1e-3), (x - ap + run, rise + 1e-3)], PART2)
    g.angle(x - ap, 0, 0, max(s, 1), f"slope {fg(s)}°", 34)
    g.text(x, 0, "side view", dy=16, color=SOFT, size=11)
    t = Drawing("Saw settings")
    t.rect(0, -0.8, 2.4, 0)
    m = out.mg
    cx = 1.2
    t.line(cx, 0, cx + 0.8 / tand(m) if m < 90 else cx, -0.8, TOOLINK, 2)
    t.angle(cx, 0, -m, 0, f"mitre gauge {fx(m, 2)}°", 30)
    b = out.btm
    t.rect(3.4, -0.5, 5.0, -0.3)
    t.line(3.2, -0.5, 5.2, -0.5, SOFT, 3)
    t.line(4.2, -0.5, 4.2 + 0.7 * sind(b), -0.5 + 0.7 * cosd(b), TOOLINK, 4)
    t.line(4.2, -0.5, 4.2, 0.25, SOFT, 1, DASH)
    if b > 0.5:
        t.angle(4.2, -0.5, 90 - b, 90, "", 60)
    t.text(4.2, 0.25, f"blade tilt {fx(b, 2)}°", dy=-12, color=DIM)
    t.text(1.2, -0.8, "piece on the table, from above", dy=14, color=SOFT, size=11)
    t.text(4.2, -0.8, "blade, from the front", dy=14, color=SOFT, size=11)
    return [g, t]


calc = Calculator(
    "Compound mitre angles",
    "Mitre-gauge and blade-tilt angles for tapered many-sided assemblies.",
    [Int("n", "Number of sides", 4), Num("s", "Slope of sides from horizontal", 30.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
