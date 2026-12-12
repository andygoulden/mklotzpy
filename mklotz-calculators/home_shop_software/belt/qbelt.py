"""
Quick belt-length calculation for the everyday case of two pulleys and an open flat belt.

The belt consists of two straight spans and an arc on each pulley. The larger pulley is wrapped by
more than half a turn and the smaller one by less. No allowance is made for belt thickness or for the
pitch line of a V-belt.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.belts import draw_belt, report


def compute(v, out):
    d1, d2 = sorted((v.d1, v.d2))
    need(d1 > 0 and v.sep > 0, "All dimensions must be greater than zero.")
    need(v.sep > (d2 - d1) / 2, "One pulley would be inside the other.")
    if (d1 + d2) / 2 > v.sep:
        out.warn("The two pulleys overlap at this centre distance.")
    report(out, d1, d2, v.sep, "Smaller pulley", "Larger pulley", True)


def draw(v, out):
    return draw_belt(min(v.d1, v.d2), max(v.d1, v.d2), v.sep)


calc = Calculator(
    "Belt length - two pulleys",
    "Belt length, wrap angles and span for two pulleys and a flat belt.",
    [Num("d1", "Diameter of smaller pulley", 2.0), Num("d2", "Diameter of larger pulley", 6.0),
     Num("sep", "Separation between pulley centres", 6.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
