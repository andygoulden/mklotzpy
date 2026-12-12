"""
How deep will a buoy or float sit in the water? Enter the density of the liquid, the weight of the buoy with whatever it carries, and its shape. The same sums work for a carburettor float or a steel ball in mercury.

Densities in pounds per cubic inch: fresh water 0.0361, sea water 0.037, mercury 0.4894.

### How it works

The float sinks until the weight of the liquid it pushes aside equals its own. For a sphere or a cylinder on its side the depth is found by trial. This does not check whether the float will stay upright.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


SHAPES = [("s", "Sphere"), ("h", "Cylinder on its side"), ("v", "Upright cylinder"), ("b", "Rectangular box")]


def under(v, x):
    """Volume below the surface at depth x."""
    d = v.d
    if v.shape == "s":
        return PI * x * x * (1.5 * d - x) / 3
    if v.shape == "h":
        a = 2 * acs(1 - 2 * x / d)
        return d * d / 8 * (a - math.sin(a)) * v.L
    return (PI * d * d / 4 if v.shape == "v" else v.L * v.w) * x


def compute(v, out):
    need(v.rho > 0 and v.wt > 0 and min(v.d, v.L, v.w, v.h) > 0, "Enter values greater than zero.")
    H = {"s": v.d, "h": v.d, "v": v.L, "b": v.h}[v.shape]
    most = under(v, H) * v.rho
    out.value("Most that a float this size can support", most, "lb")
    out.H = H
    if most < v.wt:
        out.warn("It will sink!")
        out.x = None
        return
    lo, hi = 0.0, H
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if under(v, m) * v.rho < v.wt else (lo, m)
    out.x = hi
    out.main("Depth below the surface", hi, "in", 3)
    out.main("Height above the surface", H - hi, "in", 3)
    out.value("Share of volume under water", 100 * v.wt / most, "%", 1)
    out.value("Extra load before it goes under", most - v.wt, "lb")


def draw(v, out):
    H = out.H
    W = {"s": v.d, "h": v.L, "v": v.d, "b": v.L}[v.shape]
    x = H if out.x is None else out.x
    g = Drawing("It sinks!" if out.x is None else "How it floats")
    lo, side = -x - (.75 * H if out.x is None else .25 * H), max(W, H) * .95
    off = -.35 * H if out.x is None else 0
    g.rect(-side, lo, side, 0, WATER)
    y0, y1 = -x + off, H - x + off
    if v.shape == "s":
        g.circle(0, (y0 + y1) / 2, H / 2)
    else:
        g.rect(-W / 2, y0, W / 2, y1)
        if v.shape in "hv":
            g.axis(*((-W * .55, (y0 + y1) / 2, W * .55, (y0 + y1) / 2) if v.shape == "h" else (0, y0 - .05 * H, 0, y1 + .05 * H)))
    g.line(-side, 0, side, 0, DIM, 1.6)
    if out.x is not None:
        g.line(0, -x, side * .86, -x, DIM, .8)
        g.dim(side * .8, -x, side * .8, 0, f"{fx(x, 3)}", -4)
    return g


calc = Calculator(
    "Floating depth of a buoy",
    "How far a sphere, cylinder or box sinks into a liquid.",
    [Num("rho", "Density of liquid", 0.0361, "lb/in\u00b3"), Num("wt", "Weight of buoy and load", 3.5, "lb"), Choice("shape", "Shape of buoy", SHAPES),
     Num("d", "Diameter", lambda v: 10.0 if v.shape == "s" else 5.0, "in", show=lambda v: v.shape != "b"),
     Num("L", "Length", lambda v: 5.0 if v.shape == "b" else 10.0, "in", show=lambda v: v.shape != "s"),
     Num("w", "Width", 8.0, "in", show=lambda v: v.shape == "b"), Num("h", "Height", 6.0, "in", show=lambda v: v.shape == "b")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
