"""
Everything needed to cut a pair of spur gears: blank diameters, tooth depth, centre distance and so
on. The method follows John Cooper's article "Spur Gears and Pinions" in *Machinist's Workshop*,
April 1999, and the default values are the example from that article.

### How it works

With `N` teeth and diametral pitch `P` (teeth per inch of pitch diameter, or `25.4 / module`):

| Quantity | Formula |
|---|---|
| Outside diameter | (N + 2) / P |
| Pitch diameter | N / P |
| Addendum, dedendum | 1 / P, 1.2 / P |
| Circular pitch | π / P |
| Tooth thickness | 0.48 × circular pitch (allows some backlash) |
| Centre distance | half the sum of the pitch diameters |
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import involute


def compute(v, out):
    need(min(v.n1, v.n2) >= 4 and v.p > 0 and 0 < v.phi < 45, "Use at least 4 teeth, and a pitch and pressure angle greater than zero.")
    cd = (v.n1 + v.n2) / v.p / 2
    out.heading("Both gears")
    out.main("Centre distance", f"{fx(cd)} in = {fx(cd * MPI)} mm")
    out.value("Gear ratio", f"{fx(max(v.n1, v.n2) / min(v.n1, v.n2), 6)} : 1")
    out.value("Diametral pitch", v.p)
    out.value("Module", MPI / v.p, "mm")
    for lab, x in (("Addendum", 1 / v.p), ("Dedendum", 1.2 / v.p), ("Whole depth", 2.2 / v.p), ("Circular pitch", PI / v.p),
                   ("Tooth thickness", 0.48 * PI / v.p)):
        out.value(lab, f"{fx(x)} in = {fx(x * MPI)} mm")
    for i, n in enumerate((v.n1, v.n2), 1):
        out.heading(f"Gear {i}: {n} teeth")
        pd = n / v.p
        for lab, x in (("Outside diameter", (n + 2) / v.p), ("Pitch diameter", pd), ("Base circle radius", pd / 2 * cosd(v.phi)),
                       ("Tooth profile radius", pd / 2 * sind(v.phi))):
            (out.main if lab[0] == "O" else out.value)(lab, f"{fx(x)} in = {fx(x * MPI)} mm")
    out.cd = cd


def draw(v, out):
    g = Drawing("The pair in mesh", caption="Dashed lines are the pitch circles")
    r1, r2 = v.n1 / v.p / 2, v.n2 / v.p / 2
    g.poly(involute(v.n1, v.p, v.phi, 0, 0, 0, tooth=.48))
    g.poly(involute(v.n2, v.p, v.phi, out.cd, 0, 180 + 180 / v.n2, tooth=.48), PART2)
    for x, r, n in ((0, r1, v.n1), (out.cd, r2, v.n2)):
        g.circle(x, 0, r, "", TOOLINK, 1, DASH)
        g.circle(x, 0, r * .12, HOLE)
        g.text(x, 0, f"{n} teeth", dy=26, size=12)
    y = -(max(r1, r2) + 1.6 / v.p)
    for x in (0, out.cd):
        g.line(x, 0, x, y, DIM, .8)
    g.dim(0, y, out.cd, y, f"centres {fx(out.cd)} in", -8)
    return g


calc = Calculator(
    "Spur gear pair",
    "Blank sizes, tooth dimensions and centre distance for two meshing spur gears.",
    [Int("n1", "Number of teeth on gear 1", 45), Int("n2", "Number of teeth on gear 2", 20),
     Num("p", "Diametral pitch (25.4/module)", 20.0), Num("phi", "Pressure angle", 20.0, "deg")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
