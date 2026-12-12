"""
Find the centre distance between two pulleys when the belt and both pulleys already exist.

The original program searched for the answer to an accuracy you typed in; this version solves for it
directly to full precision. The flat open belt length used is
`2 × span + R1 (π - 2φ) + R2 (π + 2φ)` with `sin φ = (R2 - R1) / C` and `span = sqrt(C² - (R2 - R1)²)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.belts import open_belt, draw_belt, report


def compute(v, out):
    need(v.d1 > 0 and v.d2 > 0 and v.length > 0, "All dimensions must be greater than zero.")
    lo, hi = abs(v.d2 - v.d1) / 2, v.length
    need(open_belt(v.d1, v.d2, max(lo, 1e-12))["length"] < v.length, "That belt is too short to go round these pulleys.")
    for _ in range(200):
        c = (lo + hi) / 2
        if open_belt(v.d1, v.d2, c)["length"] < v.length:
            lo = c
        else:
            hi = c
    out.sep = (lo + hi) / 2
    out.main("Pulley centre distance", out.sep, places=3)
    if out.sep < (v.d1 + v.d2) / 2:
        out.warn("At this distance the two pulleys would overlap - the belt is too short.")
    report(out, v.d1, v.d2, out.sep, "Driver pulley", "Driven pulley")


def draw(v, out):
    return draw_belt(v.d1, v.d2, out.sep)


calc = Calculator(
    "Pulley centre distance",
    "Centre distance for two pulleys and a belt of known length.",
    [Num("d1", "Diameter of driver pulley", 1.4), Num("d2", "Diameter of driven pulley", 0.603),
     Num("length", "Belt length", 8.21)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
