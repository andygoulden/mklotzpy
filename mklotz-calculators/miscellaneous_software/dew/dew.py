"""
Rust is the bane of the home shop. Water condenses on tools that are colder than the *dew point*, so keep them slightly warmer than the temperature given here and they will stay dry.

It is valid for air between 0 and 60 °C (32 to 140 °F) and any relative humidity above 1%.

### How it works

The Magnus formula, with `T` in °C and `RH` as a fraction: `g = 17.27 T / (237.7 + T) + ln(RH)` and dew point = `237.7 g / (17.27 - g)`. It is accurate to about 0.4 °C.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def dew(t, rh):
    g = 17.27 * t / (237.7 + t) + math.log(rh / 100)
    return 237.7 * g / (17.27 - g)


def compute(v, out):
    t = v.t if v.unit == "c" else (v.t - 32) / 1.8
    need(0 < v.rh <= 100, "The relative humidity must be between 1 and 100 %.")
    need(-50 < t < 150, "That temperature is far outside the range this formula covers.")
    d = dew(t, v.rh)
    out.t, out.d = t, d
    a, b = (f"{fx(d, 1)} \u00b0C", f"{fx(1.8 * d + 32, 1)} \u00b0F")
    out.main("Dew point", f"{a}  =  {b}" if v.unit == "c" else f"{b}  =  {a}")
    out.value("Tools may be colder than the air by", f"{fx(t - d, 1)} \u00b0C  =  {fx(1.8 * (t - d), 1)} \u00b0F")
    if not 0 <= t <= 60 or v.rh < 1:
        out.warn("This is outside the range the formula was made for (0 to 60 \u00b0C, 1 to 100 %).")


def draw(v, out):
    f = v.unit == "f"
    u = (lambda x: 1.8 * x + 32) if f else (lambda x: x)
    c = Chart("Dew point at this air temperature", "Relative humidity (%)", f"Dew point (\u00b0{'F' if f else 'C'})")
    xs = list(range(10, 101, 2))
    c.line(xs, [u(dew(out.t, x)) for x in xs], "dew point")
    c.points([v.rh], [u(out.d)], "your conditions")
    c.hline(u(out.t), "air temperature")
    return c


calc = Calculator(
    "Dew point",
    "Temperature below which moisture condenses on your tools.",
    [Choice("unit", "Temperature in", [("f", "\u00b0F"), ("c", "\u00b0C")]), Num("t", "Air temperature", lambda v: 70.0 if v.unit == "f" else 20.0, "\u00b0"),
     Num("rh", "Relative humidity", 60.0, "%")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
