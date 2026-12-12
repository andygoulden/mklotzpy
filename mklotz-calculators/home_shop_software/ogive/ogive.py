"""
Turn an ogive, the pointed shape of a Gothic arch or a rocket's nose cone, by a series of small plunge cuts
with a square or round-nosed tool. File and polish the steps away afterwards.

### How it works

The side of the ogive is an arc that meets the cylinder smoothly. With diameter `D`, length `L` and
`c = L/D`, the arc's radius is `D (c² + ¼)`, and the part's radius at a distance `x` from the tip is

`sqrt( (D(c² + ¼))² - (L - x)² ) - D(c² - ¼)`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.turning import schedule, report, draw_profile


def radius(v):
    c, d = v.length / v.d, v.d
    def f(x):
        if x > v.length:
            return v.ds / 2
        return math.sqrt(max(0.0, (d * (c * c + .25)) ** 2 - (v.length - x) ** 2)) - d * (c * c - .25)
    return f


def compute(v, out):
    need(v.d > 0 and v.length > 0, "The ogive's diameter and length must be greater than zero.")
    need(v.d <= v.ds + 1e-9, "The ogive cannot be larger than the stock.")
    need(v.length >= v.d / 2, "An ogive must be at least half as long as its diameter (a hemisphere).")
    rnd = v.shape == "r"
    out.rows = schedule(radius(v), v.length, v.ds / 2, v.tool, v.step, rnd)
    out.value("Ogive calibre (length / diameter)", v.length / v.d, places=3)
    out.value("Radius of the arc", v.d * ((v.length / v.d) ** 2 + .25), places=3)
    report(out, out.rows, v.ds, v.tool, v.step, rnd)


def draw(v, out):
    return draw_profile("Ogive", out.rows, radius(v), v.length, v.ds / 2, v.tool, v.shape == "r")


calc = Calculator(
    "Turning an ogive",
    "Incremental cutting schedule for a pointed nose-cone shape.",
    [Num("d", "Ogive diameter", 0.5), Num("length", "Ogive length", 1.5), Num("ds", "Stock diameter", 0.5),
     Choice("shape", "Tool tip", [("s", "Square"), ("r", "Round")]), Num("tool", "Tool tip width or diameter", 0.125),
     Num("step", "Axial cutting step", 0.05)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
