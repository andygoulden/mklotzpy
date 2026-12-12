"""
Work out all the main dimensions of a spur gear from any two that you know. It is useful for
identifying an unknown gear (count the teeth and measure the outside diameter) as well as for making
a new one. Leave the items you don't know blank.

### How it works

`pitch diameter = N / P` and `outside diameter = (N + 2) / P`, where `P` is the diametral pitch and
`module = 25.4 / P`. The whole depth is `2.2/P + 0.002` in for pitches up to 20, or `2.157/P` for finer ones.
The Brown & Sharpe cutter number depends only on the number of teeth.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import involute


def cutter(n):
    for lim, k in ((135, 1), (55, 2), (35, 3), (26, 4), (21, 5), (17, 6), (14, 7), (12, 8)):
        if n >= lim:
            return k
    return None


def compute(v, out):
    u = 1.0 if v.units == "i" else MPI
    need(v.p is None or v.mod is None, "Enter the diametral pitch or the module, not both.")
    od, n, pd = (v.od / u if v.od else None), v.n or None, (v.pd / u if v.pd else None)
    p = v.p or (MPI / v.mod if v.mod else None)
    need(sum(x is not None for x in (od, n, pd, p)) == 2, "Enter exactly two items and leave the rest blank.")
    if n and od: p = (n + 2) / od
    elif p and od: n = p * od - 2
    elif pd and od:
        need(od > pd, "The outside diameter must be larger than the pitch diameter.")
        n = 2 * pd / (od - pd)
        p = n / pd
    elif pd and n: p = n / pd
    elif pd and p: n = p * pd
    need(p > 0 and n > 0, "Those figures do not describe a gear.")
    od, pd = (n + 2) / p, n / p
    w = 2.2 / p + 0.002 if p <= 20 else 2.157 / p
    out.main("Number of teeth", n, places=0 if abs(n - round(n)) < .005 else 2)
    out.main("Diametral pitch", p)
    out.main("Module", MPI / p)
    if abs(n - round(n)) > .05:
        out.warn("The number of teeth is not close to a whole number - check the measurements.")
    for lab, x in (("Outside diameter", od), ("Pitch diameter", pd), ("Addendum", 1 / p), ("Dedendum", w - 1 / p), ("Whole depth", w),
                   ("Circular pitch", PI / p), ("Tooth thickness", 0.48 * PI / p)):
        out.value(lab, f"{fx(x)} in = {fx(x * MPI)} mm")
    c = cutter(round(n, 6))
    out.value("Brown & Sharpe cutter number", c or "none - fewer than 12 teeth")
    out.n, out.pp, out.w = n, p, w


def draw(v, out):
    n, p = max(4, round(out.n)), out.pp
    g = Drawing("Gear dimensions")
    r = n / p / 2
    g.poly(involute(n, p, 20, ded=out.w * p - 1, tooth=.48))
    g.circle(0, 0, r, "", TOOLINK, 1, DASH)
    g.circle(0, 0, .12 * r, HOLE)
    g.dim(-r - 1 / p, 0, r + 1 / p, 0, f"OD {fx((n + 2) / p)} in", -(r + 1.6 / p) / (r + 1 / p) * 150)
    g.dim(-r * cosd(25), r * sind(25), r * cosd(25), -r * sind(25), f"pitch ø {fx(n / p)} in")
    return g


calc = Calculator(
    "Spur gear from two dimensions",
    "Give any two of OD, teeth, pitch, module or pitch diameter to get the rest.",
    [Choice("units", "Units for diameters", [("i", "Inches"), ("m", "Millimetres")]),
     Num("od", "Outside diameter of gear", 2.35, optional=True), Num("n", "Number of teeth", 45.0, optional=True),
     Num("p", "Diametral pitch", None, optional=True), Num("mod", "Module", None, optional=True),
     Num("pd", "Pitch diameter", None, optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
