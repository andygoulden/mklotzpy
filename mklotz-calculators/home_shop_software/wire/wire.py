"""
Choose an American Wire Gauge size for a current, with its diameter, area, resistance and weight for copper. A density of 0.0025 amps per circular mil (400 circular mils per amp) is a
good conservative figure for coils and transformers.

This is *not* a guide to house wiring, where codes and regulations set the size.

### How it works

Each gauge is 1.1229 times smaller in diameter than the last: `diameter = 324.87 / 1.12294^gauge` mils. A circular mil is the area of a circle one thousandth of
an inch across, so the area is simply the diameter squared. The nearest gauge is chosen, which can be very slightly smaller than the exact size.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


R = 1.12294049


def wire(g):
    d = 324.87 / R ** g
    return g, d, d * d, 10370 / (d * d), 3.02675e-3 * d * d


def name(g):
    return str(g) if g >= 0 else "0" * (1 - g)


def compute(v, out):
    need(v.amps > 0 and v.dens > 0, "The current and the current density must be greater than zero.")
    g = math.log10(.32487 / (1e-3 * math.sqrt(v.amps / v.dens))) / math.log10(R)
    g = math.floor(g + .5)
    need(-3 <= g <= 60, "That current needs a size outside the gauge range (0000 to 60).")
    _, d, a, ohm, lb = wire(g)
    out.main("Recommended gauge", f"AWG {name(g)}")
    out.value("Diameter", f"{fx(d, 1)} mils  =  {fx(d * .0254, 3)} mm")
    out.value("Area", f"{fx(a, 1)} circular mils  =  {fx(a * 5.067075e-4, 3)} mm²")
    out.value("Resistance", ohm, "ohms/1000 ft", 3)
    out.value("Weight", lb, "lb/1000 ft", 1)
    out.value("Actual current density", v.amps / a, "amps/cmil", 5)
    out.value("Voltage drop at this current", v.amps * ohm / 1000, "volts/ft")
    rows = [(("► " if k == g else "") + name(k), *wire(k)[1:]) for k in range(max(-3, g - 4), g + 5)]
    out.table(["AWG", "Diam (mils)", "Area (cmil)", "Ohms/1000 ft", "lb/1000 ft"], rows, [0, 1, 1, 3, 1], "Neighbouring sizes")
    out.g = g


def draw(v, out):
    g = Drawing("Copper wire sizes, to scale")
    x, top = 0.0, wire(max(-3, out.g - 4))[1]
    for k in range(max(-3, out.g - 4), out.g + 5):
        d = wire(k)[1]
        on = k == out.g
        x += d / 2
        g.circle(x, 0, d / 2, TOOL if on else PART, TOOLINK if on else INK)
        g.text(x, -top / 2, name(k), dy=14, bold=on, color=TOOLINK if on else INK)
        x += d / 2 + top * .2
    return g


calc = Calculator(
    "Electrical wire size",
    "AWG copper wire size for a current, with resistance and weight.",
    [Num("amps", "Current wire must carry", 12.0, "amps"), Num("dens", "Desired current density", 0.0025, "amps/cmil")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
