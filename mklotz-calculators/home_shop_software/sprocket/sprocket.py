"""
Dimensions for making a roller-chain sprocket to the ANSI standard. The sizes of common chains are in *Machinery's Handbook* or a chain maker's
catalogue.

### How it works

With `N` teeth and pitch `P`:

* pitch diameter `P / sin(180/N)`, measured through the centres of the rollers
* outside diameter `P (0.6 + 1/tan(180/N))`
* caliper diameter, measured between the bottoms of opposite tooth gaps: `pitch diameter - roller diameter` for an even
  number of teeth. With an odd number there is no directly opposite gap, so the pitch diameter is first multiplied by
  `cos(90/N)`
* maximum hub diameter `P (1/tan(180/N) - 1) - 0.030` in, which keeps the hub clear of the chain
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    n, p, rd = v.n, v.p, v.rd
    need(n >= 5 and p > 0 and 0 < rd < p, "Use at least 5 teeth, and a roller smaller than the pitch.")
    pd = p / sind(180 / n)
    od = p * (.6 + 1 / tand(180 / n))
    out.main("Pitch diameter", pd, "in")
    out.main("Outside diameter", od, "in")
    if n % 2:
        cf = pd * cosd(90 / n)
        out.value("Caliper factor", cf, "in")
        out.main("Caliper diameter", cf - rd, "in")
    else:
        out.main("Caliper diameter", pd - rd, "in")
    out.value("Bottom diameter", pd - rd, "in")
    out.value("Maximum hub diameter", p * (1 / tand(180 / n) - 1) - .03, "in")
    out.pd, out.od = pd, od


def draw(v, out):
    g = Drawing("Sprocket and chain")
    n, r, ro, rr = v.n, out.pd / 2, out.od / 2, v.rd / 2
    pts = []
    s = 180 / n
    for i in range(n):
        a = 90 + 360 / n * i                              # a roller sits in the gap at angle a
        cx, cy = r * cosd(a), r * sind(a)
        pts += g.arc_pts(cx, cy, rr, a - 75, a - 285, 12)
        pts += [(ro * cosd(a + s * .80), ro * sind(a + s * .80)), (ro * cosd(a + s * 1.2), ro * sind(a + s * 1.2))]
    g.poly(pts)
    hub = max(.1 * r, v.p * (1 / tand(180 / n) - 1) / 2 - .015)
    g.circle(0, 0, hub, PART2)
    for i in range(n):
        a = 90 + 360 / n * i
        g.circle(r * cosd(a), r * sind(a), rr, TOOL, TOOLINK, 1)
    g.circle(0, 0, r, "", TOOLINK, 1, CENTRE)
    b = 90 + 360 / n * (n // 2)
    g.dim(0, r - rr, (r - rr) * cosd(b), (r - rr) * sind(b), "caliper")
    g.leader(r * cosd(40), r * sind(40), f"pitch ø {fx(out.pd)}", 70, -30, TOOLINK)
    return g


calc = Calculator(
    "Roller-chain sprocket",
    "Pitch, outside and caliper diameters for ANSI chain sprockets.",
    [Int("n", "Number of teeth in sprocket", 9), Num("p", "Chain pitch", 1.0, "in"), Num("rd", "Roller diameter", 0.25, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
