"""
Find the size of the second pulley when the belt length, the centre distance and the first pulley are
already fixed - the situation when making stepped (cone) pulleys that must all suit one belt.

The original program searched between one tenth and ten times the known pulley, to an accuracy you
typed in. This version solves the same belt-length equation to full precision.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.belts import open_belt, draw_belt, report


def compute(v, out):
    need(v.d1 > 0 and v.sep > 0 and v.length > 0, "All dimensions must be greater than zero.")
    lo, hi = max(0.0, v.d1 - 2 * v.sep), v.d1 + 2 * v.sep
    need(open_belt(v.d1, lo, v.sep)["length"] < v.length < open_belt(v.d1, hi, v.sep)["length"],
         "No second pulley makes a belt of this length fit at this centre distance.")
    for _ in range(200):
        d = (lo + hi) / 2
        if open_belt(v.d1, d, v.sep)["length"] < v.length:
            lo = d
        else:
            hi = d
    out.d2 = (lo + hi) / 2
    out.main("Diameter of second pulley", out.d2, places=3)
    if out.d2 + v.d1 > 2 * v.sep:
        out.warn("The two pulleys would overlap at this centre distance.")
    report(out, v.d1, out.d2, v.sep, "Known pulley", "Calculated pulley")


def draw(v, out):
    return draw_belt(v.d1, out.d2, v.sep, "known", "calculated")


calc = Calculator(
    "Pulley size for a given belt",
    "Diameter of the second pulley when belt length and centre distance are fixed.",
    [Num("d1", "Diameter of known pulley", 1.4), Num("sep", "Separation between pulley centres", 2.5),
     Num("length", "Belt length", 8.21)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
