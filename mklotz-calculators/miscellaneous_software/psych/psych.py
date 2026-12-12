"""
Find the relative humidity and dew point with two thermometers. One has its bulb kept wet by a wick soaked in water (an old tubular shoelace works well) in a gentle flow of air. Evaporation cools it, and the drier the air, the greater the difference between the two readings.

### How it works

The formulas published by the US Water Conservation Laboratory, with temperatures in °C and pressures in kPa:

* air pressure falls with height: `P = 101.325 exp(-0.0001184 × metres)`
* saturated vapour pressure: `es(T) = exp((16.78 T - 116.9) / (T + 237.3))`
* actual vapour pressure: `e = es(wet) - 0.00066 (1 + 0.00115 wet) P (dry - wet)`
* relative humidity: `100 e / es(dry)`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def es(t):
    return math.exp((16.78 * t - 116.9) / (t + 237.3))


def humidity(dry, wet, p):
    return es(wet) - .00066 * (1 + .00115 * wet) * p * (dry - wet)


def compute(v, out):
    c = (lambda t: t) if v.unit == "c" else (lambda t: (t - 32) / 1.8)
    dry, wet = c(v.dry), c(v.wet)
    need(wet <= dry, "The wet bulb cannot be warmer than the dry bulb.")
    need(-60 < wet and dry < 150, "Those temperatures are outside the range of the formulas.")
    p = 101.325 * math.exp(-.0001184 * (v.alt * .3048 if v.au == "ft" else v.alt))
    e = humidity(dry, wet, p)
    need(e > 0, "The difference between the two readings is greater than is possible. Check that the wick is wet and the readings are right.")
    rh = 100 * e / es(dry)
    d = (116.9 + 237.3 * math.log(e)) / (16.78 - math.log(e))
    a, b = f"{fx(d, 1)} \u00b0C", f"{fx(1.8 * d + 32, 1)} \u00b0F"
    out.main("Relative humidity", rh, "%", 1)
    out.main("Dew point", f"{a}  =  {b}" if v.unit == "c" else f"{b}  =  {a}")
    out.value("Air pressure at this height (average)", p, "kPa", 2)
    out.dry, out.wet, out.p, out.rh = dry, wet, p, rh


def draw(v, out):
    k = 1.8 if v.unit == "f" else 1
    c = Chart("Humidity at this dry-bulb temperature", f"Dry bulb minus wet bulb (\u00b0{v.unit.upper()})", "Relative humidity (%)")
    xs, ys = [], []
    for i in range(400):
        d = i * .1
        y = 100 * humidity(out.dry, out.dry - d, out.p) / es(out.dry)
        if y < 0:
            break
        xs.append(d * k)
        ys.append(y)
    c.line(xs, ys, "relative humidity")
    c.points([(out.dry - out.wet) * k], [out.rh], "your reading")
    return c


calc = Calculator(
    "Humidity from wet and dry bulbs",
    "Relative humidity and dew point from a psychrometer.",
    [Num("alt", "Height above sea level", lambda v: 970.0), Choice("au", "Height in", [("ft", "feet"), ("m", "metres")]), Choice("unit", "Temperatures in", [("f", "\u00b0F"), ("c", "\u00b0C")]),
     Num("dry", "Dry bulb temperature", lambda v: 70.0 if v.unit == "f" else 20.0, "\u00b0"), Num("wet", "Wet bulb temperature", lambda v: 60.0 if v.unit == "f" else 14.0, "\u00b0")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
