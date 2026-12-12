"""
A chain or cable hung between two points at the same level takes up a curve called a catenary. Find how far it droops and how long it is from its tension, its weight and the distance
between the supports. It is handy for judging the sag in a tape measure, a stretched wire or a power line.

### How it works

With tension `T` at the lowest point and weight `w` per foot, the curve's parameter is `a = T / w`. For a span `L`:

* droop = `a (cosh(L / 2a) - 1)`
* length = `2 a sinh(L / 2a)`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.t > 0 and v.w > 0 and v.d > 0, "Enter values greater than zero.")
    a = v.t / v.w
    x = v.d / 2 / a
    need(x < 300, "The cable is far too heavy for that tension and span.")
    out.a = a
    out.droop = 2 * a * math.sinh(x / 2) ** 2
    out.main("Droop at centre of span", f"{fg(out.droop)} ft  =  {fg(out.droop * 12)} in")
    n = 2 * a * math.sinh(x)
    out.main("Cable length", f"{fg(n, 10)} ft")
    ex = 2 * a * (x ** 3 / 6 + x ** 5 / 120 + x ** 7 / 5040) if x < .1 else n - v.d
    out.value("Extra length over a straight line", f"{fg(ex)} ft  =  {fg(ex * 12)} in")
    out.value("Tension at the supports", f"{fg(v.t * math.cosh(x))} lbf")
    out.value("Slope at the supports", atand(math.sinh(x)), "deg")


def draw(v, out):
    g = Chart("Shape of the cable", "Distance from centre (ft)", "Height above lowest point (ft)")
    xs = [v.d * (i / 100 - .5) for i in range(101)]
    g.line(xs, [2 * out.a * math.sinh(x / 2 / out.a) ** 2 for x in xs], "cable")
    return g


calc = Calculator(
    "Sag of a hanging cable",
    "Droop and length of a chain or cable hung between two supports.",
    [Num("t", "Tension in cable", 0.674427074, "lbf"), Num("w", "Cable weight per unit length", 0.00044091, "lb/ft"),
     Num("d", "Straight-line distance between supports", 1.640419948, "ft")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
