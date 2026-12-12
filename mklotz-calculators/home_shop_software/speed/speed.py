"""
Recommended spindle speeds for turning, milling or drilling various materials. The diameter is that of the *work* in a lathe, or of the
*cutter or drill* in a mill or drill press.

Each line of the data gives a material and its low and high cutting speeds in surface feet per minute, separated by tabs. The figures are
conservative and suit high-speed steel tools.

### How it works

`rpm = 12 × cutting speed / (π × diameter)`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_named, names


def compute(v, out):
    n, lo, hi = read_named(v.data, 2)[int(v.mat)]
    need(v.d > 0, "The diameter must be greater than zero.")
    out.lo, out.hi = 12 / PI * lo, 12 / PI * hi
    out.main("Recommended speed", f"{out.lo / v.d:.0f} to {out.hi / v.d:.0f}", "rpm")
    out.value("Cutting speed", f"{lo:g} to {hi:g}", "ft/min")
    out.value("", f"{lo * .3048:.0f} to {hi * .3048:.0f}", "m/min")
    out.name = n


def draw(v, out):
    a, b = v.d / 4, v.d * 2.5
    xs = [a + (b - a) * i / 120 for i in range(121)]
    c = Chart(f"Speed for {out.name.lower()}", "Diameter (in)", "Spindle speed (rpm)")
    c.line(xs, [out.hi / x for x in xs], "highest")
    c.line(xs, [out.lo / x for x in xs], "lowest")
    c.vline(v.d, f"{fg(v.d)} in")
    return c


calc = Calculator(
    "Machining speeds",
    "Recommended rpm for a material and a work or cutter diameter.",
    [Choice("mat", "Material", lambda v: names(read_named(v.data, 2))), Num("d", "Diameter of work (lathe) or cutter (mill, drill)", 1.0, "in"),
     Data("data", "Material <tab> low <tab> high ft/min", "SPEED.DAT", height=10)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
