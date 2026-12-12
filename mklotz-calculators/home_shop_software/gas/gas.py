"""
The perfect gas law `PV = nRT` with the units taken care of. Enter any three of pressure, volume,
amount and temperature, and leave the fourth blank.

### How it works

A *mole* is the amount of gas that weighs its molecular weight in grams: 32 g for oxygen (O₂), 28 g for
nitrogen (N₂) and about 29 g for air. `R = 0.0820545 litre·atm/(K·mol)`. One mole of any gas fills 22.414
litres at 0 °C and one atmosphere.

At a constant temperature the law reduces to Boyle's law, `P1 V1 = P2 V2`.

### Correction to the original

The DOS program divided the kilopascal figure by 1000, so what it labelled "kpas" was really
megapascals. It is shown correctly here.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


R = 8.20545e-2
P = {"atm": 1.0, "psi": 14.6963, "kPa": 101.327, "bar": 1.01327}          # per atmosphere
V = {"l": 1.0, "ft3": 0.0353147, "m3": 0.001}                             # per litre


def compute(v, out):
    known = sum(x is not None for x in (v.p, v.vol, v.n, v.t))
    need(known == 3, "Enter exactly three items and leave the unknown one blank.")
    p = v.p / P[v.pu] if v.p is not None else None
    vol = v.vol / V[v.vu] if v.vol is not None else None
    t = None if v.t is None else {"C": v.t + 273.16, "F": (v.t - 32) * 5 / 9 + 273.16, "K": v.t}[v.tu]
    need(all(x is None or x > 0 for x in (p, vol, v.n, t)), "Pressure, volume, amount and absolute temperature must be greater than zero.")
    n = v.n
    if p is None: p = n * R * t / vol
    elif vol is None: vol = n * R * t / p
    elif n is None: n = p * vol / (R * t)
    else: t = p * vol / (n * R)
    c = t - 273.16
    out.value("Pressure", p, "atm", main=v.p is None)
    out.value("", f"{fx(p * P['psi'])} psi  =  {fx(p * P['kPa'])} kPa")
    out.value("Volume", vol, "litres", main=v.vol is None)
    out.value("", f"{fx(vol * V['ft3'])} cu ft  =  {fx(vol * V['m3'], 6)} m³")
    out.value("Temperature", t, "K", main=v.t is None)
    out.value("", f"{fx(c)} °C  =  {fx(9 * c / 5 + 32)} °F")
    out.value("Amount of gas", n, "moles", main=v.n is None)
    out.value("Weight, if it is air", n * 28.8, "grams", 3)
    out.p, out.vol, out.t, out.n = p, vol, t, n


def draw(v, out):
    g = Drawing("Gas in a cylinder")
    lvl = 2.2
    g.rect(-1.2, -.15, 1.2, 4.0, HOLE, "", 0)
    g.path([(-1.2, 4), (-1.2, -.15), (1.2, -.15), (1.2, 4)], INK, 3)
    g.rect(-1.17, -.12, 1.17, lvl, WATER, "", 0)
    g.rect(-1.17, lvl, 1.17, lvl + .35, PART)
    g.rect(-.12, lvl + .35, .12, lvl + 1.6, PART)
    x, y = .37, .61
    for _ in range(26):                              # quasi-random dots: the same picture every time
        x, y = (x + .618034) % 1, (y + .754878) % 1
        g.circle(-1.05 + 2.1 * x, .05 + (lvl - .2) * y, .045, DIM, "")
    g.text(1.2, lvl * .8, f"P = {fg(out.p, 5)} atm", dx=16, anchor="w")
    g.text(1.2, lvl * .55, f"V = {fg(out.vol, 5)} litres", dx=16, anchor="w")
    g.text(1.2, lvl * .30, f"T = {fg(out.t, 5)} K", dx=16, anchor="w")
    g.text(1.2, lvl * .05, f"n = {fg(out.n, 5)} moles", dx=16, anchor="w")
    g.line(3.6, 0, 3.6, .01, "#ffffff", .1)
    return g


calc = Calculator(
    "Perfect gas law",
    "PV = nRT: enter any three of pressure, volume, temperature and moles.",
    [Num("p", "Pressure", 1.0, optional=True), Choice("pu", "Pressure unit", [("atm", "atmospheres"), ("psi", "psi"), ("kPa", "kPa"), ("bar", "bar")]),
     Num("vol", "Volume", None, optional=True), Choice("vu", "Volume unit", [("l", "litres"), ("ft3", "cubic feet"), ("m3", "cubic metres")]),
     Num("n", "Amount of gas", 1.0, "moles", optional=True),
     Num("t", "Temperature", 20.0, optional=True), Choice("tu", "Temperature unit", [("C", "°C"), ("F", "°F"), ("K", "K")])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
