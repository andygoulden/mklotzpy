"""
The temperature, pressure and density of the air at any height up to 86 km (282,000 ft), according to the 1976 US Standard Atmosphere. The speed of sound is given too.

The standard atmosphere is an agreed average. The real air on any particular day will differ.

### How it works

The atmosphere is divided into seven layers. In each, the temperature changes steadily with height, and the pressure follows from the weight of the air above. Marv adapted it from a Fortran program by Ralph Carmichael of Public Domain Aeronautical Software.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


HT = [0.0, 11.0, 20.0, 32.0, 47.0, 51.0, 71.0, 84.852]
TT = [288.15, 216.65, 216.65, 228.65, 270.65, 270.65, 214.65, 186.946]
PT = [1.0, 2.233611e-1, 5.403295e-2, 8.5666784e-3, 1.0945601e-3, 6.6063531e-4, 3.9046834e-5, 3.68501e-6]
GT = [-6.5, 0.0, 1.0, 2.8, 0.0, -2.8, -2.0]
KM = {"ft": 1 / 3280.839895, "m": .001, "km": 1.0, "mi": 1.609344}


def atmos(alt):
    """Temperature, pressure and density ratios to sea level at alt km."""
    h = alt * 6369.0 / (alt + 6369.0)                        # geopotential height
    k = next((i for i in range(6) if h < HT[i + 1]), 6)
    d = h - HT[k]
    t = TT[k] + GT[k] * d
    p = PT[k] * (math.exp(-34.163195 * d / TT[k]) if GT[k] == 0 else (TT[k] / t) ** (34.163195 / GT[k]))
    return t / TT[0], p, p / (t / TT[0])


def compute(v, out):
    km = v.alt * KM[v.unit]
    need(0 <= km <= 86, "The standard atmosphere covers heights from sea level to 86 km (282,000 ft).")
    t, p, d = atmos(km)
    T, P, D = t * 288.15, p * 101325, d * 1.225
    C = T - 273.15
    out.main("Temperature", f"{fx(C, 2)} \u00b0C  =  {fx(1.8 * C + 32, 2)} \u00b0F  =  {fx(T, 2)} K")
    out.main("Pressure", f"{fg(P, 5)} Pa  =  {fg(P / 6894.76, 5)} psi  =  {fg(P / 3386.389, 5)} inHg")
    out.main("Density", f"{fg(D, 5)} kg/m\u00b3  =  {fg(D / 515.379, 5)} slug/ft\u00b3")
    s = 1116.45 * math.sqrt(t) * 3600 / 5280
    out.main("Speed of sound", f"{fx(s * 1.609344, 1)} km/h  =  {fx(s, 1)} mph")
    out.value("Altitude", f"{fg(km, 5)} km  =  {fg(km / 1.609344, 5)} miles  =  {fg(km * 3280.839895, 6)} ft")
    out.heading("Ratio to sea level")
    for n, x in (("Temperature", t), ("Pressure", p), ("Density", d)):
        out.value(n + " ratio", fg(x, 5))
    out.km, out.C = km, C


def draw(v, out):
    top = max(20.0, min(86.0, out.km * 1.4))
    hs = [top * i / 200 for i in range(201)]
    a = Chart("Temperature", "Height (km)", "Temperature (\u00b0C)")
    a.line(hs, [atmos(h)[0] * 288.15 - 273.15 for h in hs], "temperature")
    b = Chart("Pressure and density compared with sea level", "Height (km)", "% of sea-level value")
    b.line(hs, [atmos(h)[1] * 100 for h in hs], "pressure")
    b.line(hs, [atmos(h)[2] * 100 for h in hs], "density")
    for c in (a, b):
        c.vline(out.km, "your height")
    return [a, b]


calc = Calculator(
    "Standard atmosphere",
    "Temperature, pressure, density and speed of sound up to 86 km.",
    [Choice("unit", "Altitude in", [("ft", "feet"), ("m", "metres"), ("km", "kilometres"), ("mi", "miles")]), Num("alt", "Altitude", lambda v: 10.0 if v.unit in ("km", "mi") else 1000.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
