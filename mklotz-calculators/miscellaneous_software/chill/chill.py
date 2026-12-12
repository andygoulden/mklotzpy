"""
How cold the wind makes it feel. The wind-chill temperature is the still-air temperature that would cool bare skin at the same rate.

It is defined for temperatures of 50 °F (10 °C) or below and winds above 3 mph (5 km/h).

### How it works

The formula adopted by the US National Weather Service in 2001, with `T` in °F and wind speed `V` in mph:
`35.74 + 0.6215 T - 35.75 V^0.16 + 0.4275 T V^0.16`. It gives less extreme figures than the older tables.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def chill(t, s):
    x = s ** .16
    return 35.74 + .6215 * t - x * (35.75 - .4275 * t)


def compute(v, out):
    f = v.unit == "f"
    t, s = (v.t, v.s) if f else (1.8 * v.t + 32, v.s / 1.609344)
    need(s >= 0, "The wind speed cannot be negative.")
    out.t, out.s = t, s
    if s < 3:
        out.main("It feels like", f"{fx(t, 1)} \u00b0F  =  {fx((t - 32) / 1.8, 1)} \u00b0C")
        out.text("There is too little wind to make a difference.")
        return
    c = chill(t, s)
    out.main("It feels like", f"{fx(c, 1)} \u00b0F  =  {fx((c - 32) / 1.8, 1)} \u00b0C")
    if t > 50:
        out.warn("Wind chill is only defined for temperatures of 50 \u00b0F (10 \u00b0C) or below.")
    u = (lambda x: x) if f else (lambda x: (x - 32) / 1.8)
    k = 1 if f else 1.609344
    sp = (5, 10, 15, 20, 25, 30, 35, 40) if f else (5, 10, 20, 30, 40, 50, 60)
    ts = (50, 40, 30, 20, 10, 0, -10, -20, -30, -40) if f else (10, 5, 0, -5, -10, -15, -20, -25, -30, -35, -40)
    out.table([("\u00b0F / mph" if f else "\u00b0C / km/h")] + [str(x) for x in sp], [[a] + [u(chill(a if f else 1.8 * a + 32, x / k)) for x in sp] for a in ts], 0, "Wind-chill table")


def draw(v, out):
    f = v.unit == "f"
    k = 1 if f else 1.609344
    c = Chart("Effect of the wind", f"Wind speed ({'mph' if f else 'km/h'})", f"Feels like (\u00b0{'F' if f else 'C'})")
    top = max(40, out.s * 1.3)
    xs = [3 + (top - 3) * i / 100 for i in range(101)]
    u = (lambda x: x) if f else (lambda x: (x - 32) / 1.8)
    c.line([x * k for x in xs], [u(chill(out.t, x)) for x in xs], "wind chill")
    if out.s >= 3:
        c.points([out.s * k], [u(chill(out.t, out.s))], "your conditions")
    return c


calc = Calculator(
    "Wind chill",
    "How cold it feels at a given temperature and wind speed.",
    [Choice("unit", "Units", [("f", "\u00b0F and mph"), ("c", "\u00b0C and km/h")]), Num("t", "Temperature", lambda v: 30.0 if v.unit == "f" else 0.0, "\u00b0"),
     Num("s", "Wind speed", lambda v: 25.0 if v.unit == "f" else 40.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
