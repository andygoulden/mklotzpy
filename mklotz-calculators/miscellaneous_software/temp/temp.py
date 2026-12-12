"""
Convert a temperature between Celsius (centigrade), Fahrenheit, Kelvin, Rankine and Réaumur.

### How it works

* Fahrenheit = `1.8 C + 32`
* Kelvin = `C + 273.15`, so absolute zero is 0 K
* Rankine = `F + 459.67`, the Fahrenheit equivalent of Kelvin
* Réaumur = `0.8 C`: water freezes at 0° and boils at 80°

The DOS version used 273.18 for absolute zero. This one uses the correct figure.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


SCALES = [("f", "Fahrenheit"), ("c", "Celsius (centigrade)"), ("k", "Kelvin"), ("r", "Rankine"), ("e", "R\u00e9aumur")]


def compute(v, out):
    t = v.t
    c = {"f": (t - 32) / 1.8, "c": t, "k": t - 273.15, "r": t / 1.8 - 273.15, "e": t / .8}[v.scale]
    need(c >= -273.15 - 1e-9, "Nothing can be colder than absolute zero (-273.15 \u00b0C).")
    out.c = c
    for n, x, u in (("Celsius", c, "\u00b0C"), ("Fahrenheit", 1.8 * c + 32, "\u00b0F"), ("Kelvin", c + 273.15, "K"), ("Rankine", 1.8 * (c + 273.15), "\u00b0R"), ("R\u00e9aumur", .8 * c, "\u00b0R\u00e9")):
        out.main(n, x, u, 3)


def draw(v, out):
    c = out.c
    span = next((s for s in ((-40, 120), (-100, 400), (-273.15, 1000), (-273.15, 4000)) if s[0] <= c <= s[1]), None)
    if not span:
        return None
    lo, hi = span
    g = Drawing("On the thermometer", equal=False)
    pos = lambda x: (x - lo) / (hi - lo)
    g.rect(.44, -.04, .56, 1.04, "#ffffff", INK, 1.6)
    g.rect(.465, -.04, .535, pos(c), "#e2574c", "#b23a31", 1)
    step = next(s for s in (10, 20, 50, 100, 200, 500, 1000) if (hi - lo) / s <= 17)
    for i in range(math.ceil(lo / step), int(hi / step) + 1):
        y = pos(i * step)
        g.line(.40, y, .44, y, INK, 1)
        g.text(.40, y, f"{i * step}", dx=-6, anchor="e", size=11)
    flo, fhi = 1.8 * lo + 32, 1.8 * hi + 32
    step = next(s for s in (10, 20, 50, 100, 200, 500, 1000) if (fhi - flo) / s <= 17)
    for i in range(math.ceil(flo / step), int(fhi / step) + 1):
        y = pos((i * step - 32) / 1.8)
        g.line(.56, y, .60, y, INK, 1)
        g.text(.60, y, f"{i * step}", dx=6, anchor="w", size=11)
    g.text(.40, 1.08, "\u00b0C", dx=-6, anchor="e", bold=True)
    g.text(.60, 1.08, "\u00b0F", dx=6, anchor="w", bold=True)
    g.line(.2, 0, .2, 0, "#ffffff", .1)
    g.line(.9, 0, .9, 0, "#ffffff", .1)
    for x, n in ((0, "water freezes"), (37, "body heat"), (100, "water boils"), (327.5, "lead melts"), (660.3, "aluminium melts"), (1085, "copper melts"), (1538, "iron melts"), (-273.15, "absolute zero")):
        if lo <= x <= hi and (x != 37 or hi < 200) and (x or hi < 2000) and (x != 100 or hi < 2000):
            g.text(.70, pos(x), n, anchor="w", size=11, color=DIM)
    return g


calc = Calculator(
    "Temperature conversion",
    "Celsius, Fahrenheit, Kelvin, Rankine and R\u00e9aumur.",
    [Num("t", "Temperature", 70.0, "\u00b0"), Choice("scale", "Scale", SCALES)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
