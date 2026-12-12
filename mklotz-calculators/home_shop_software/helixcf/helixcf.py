"""
Dimensions for making helical gears by a method devised by Chuck Fellows, in which a template fixed
round the hub of the mandrel guides the blank along a helix as it passes the cutter. His full
description, with pictures, was posted on the Home Model Engine Machinist forum.

### How it works

With `N` teeth, normal diametral pitch `P` and helix angle `H`:

* pitch diameter `PD = N / (P cos H)`
* blank diameter `PD + 2 / P`
* lead of the helix `π PD / tan H`
* template angle `atan( lead / (π × hub diameter + template thickness) )`

The template is a right-angled triangle. Wrapped round the hub, its sloping edge forms the same helix
as the teeth.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.n > 0 and v.p > 0 and 0 < v.ha < 90 and v.md > 0, "Check the number of teeth, pitch, helix angle and hub diameter.")
    pd = v.n / (v.p * cosd(v.ha))
    hl = PI * pd / tand(v.ha)
    base = PI * v.md + v.tt
    out.main("Gear blank diameter", pd + 2 / v.p, "in")
    out.value("Whole depth of teeth", 2.2 / v.p + .002 if v.p <= 20 else 2.157 / v.p, "in")
    out.value("Pitch diameter", pd, "in")
    out.main("Helix lead", hl, "in")
    out.main("Template angle", atand(hl / base), "deg")
    out.value("Template length round hub", base, "in")
    out.pd, out.hl, out.base = pd, hl, base


def draw(v, out):
    t = Drawing("Template, laid out flat")
    t.poly([(0, 0), (out.base, 0), (out.base, out.hl)], TOOL, TOOLINK)
    t.dim(0, 0, out.base, 0, f"{fx(out.base)} in", -16)
    t.dim(out.base, 0, out.base, out.hl, f"lead {fx(out.hl)} in", -16)
    t.angle(0, 0, 0, atand(out.hl / out.base), f"{fx(atand(out.hl / out.base), 2)}°", 60)
    g = Drawing("Gear seen from the side")
    r, w = out.pd / 2, out.pd * .9
    g.rect(-w / 2, -r, w / 2, r)
    tw = TWOPI * r / out.hl                       # rotation per unit length
    for i in range(max(1, round(v.n))):
        seg = []
        for j in range(121):
            x = -w / 2 + w * j / 120
            a = tw * x + TWOPI * i / v.n
            if math.cos(a) >= 0:
                seg.append((x, r * math.sin(a)))
            else:
                if len(seg) > 1: g.path(seg, INK, 1.5)
                seg = []
        if len(seg) > 1: g.path(seg, INK, 1.5)
    g.axis(-w * .62, 0, w * .62, 0)
    g.dim(-w / 2, -r, -w / 2, r, f"{fx(out.pd)}", 14)
    g.caption = "Lines follow the teeth on the pitch cylinder"
    return [t, g]


calc = Calculator(
    "Helical gears (Chuck Fellows)",
    "Blank size, lead and guide-template angle for shop-made helical gears.",
    [Int("n", "Number of teeth", 6), Num("p", "Diametral pitch", 40.0), Num("ha", "Helix angle", 80.0, "deg"),
     Num("md", "Mandrel hub diameter", 1.0, "in"), Num("tt", "Template thickness", 0.125, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
