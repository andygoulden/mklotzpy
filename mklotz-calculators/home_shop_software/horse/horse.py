"""
Torque, speed and horsepower: enter any two and leave the third blank.

### How it works

`horsepower = torque (ft-lb) × rpm / 5252`. For a torque in inch-pounds, divide by 12 first.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    t, s, h = v.torque or None, v.rpm or None, v.hp or None
    need(sum(x is not None for x in (t, s, h)) == 2, "Enter exactly two items and leave the unknown one blank.")
    if t is None: t = h * 5252 / s
    elif s is None: s = h * 5252 / t
    else: h = t * s / 5252
    out.value("Torque", t, "ft-lb", main=v.torque is None)
    out.value("", f"{fx(t * 12)} in-lb  =  {fx(t * 1.355818)} N·m")
    out.value("Speed", s, "rpm", main=v.rpm is None)
    out.value("Horsepower", h, "hp", main=v.hp is None)
    out.value("", h * 745.6999, "watts", 2)
    out.t, out.s, out.h = t, s, h


def draw(v, out):
    lo, hi = out.s * .25, out.s * 2
    xs = [lo + (hi - lo) * i / 100 for i in range(101)]
    c = Chart(f"Torque available from {fg(out.h, 4)} hp", "Speed (rpm)", "Torque (ft-lb)")
    c.line(xs, [out.h * 5252 / x for x in xs], f"{fg(out.h, 4)} hp")
    c.points([out.s], [out.t], "your figures")
    return c


calc = Calculator(
    "Torque, speed and horsepower",
    "Find torque, rpm or horsepower from the other two.",
    [Num("torque", "Torque", 10.0, "ft-lb", optional=True), Num("rpm", "Rotational speed", 1000.0, "rpm", optional=True),
     Num("hp", "Horsepower", None, "hp", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
