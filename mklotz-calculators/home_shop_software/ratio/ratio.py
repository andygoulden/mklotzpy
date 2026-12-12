"""
When you need a range of sizes, such as drawers, jars or resistors, *preferred numbers* spread them sensibly: each is the
same percentage bigger than the last. The American National Standard series have 5, 10, 20, 40 or 80 numbers
in each factor of ten. You can also design a series of your own.

### How it works

Number `i` of a series of `m` is `10^(i/m)`. The series starts at 1; the scale factor multiplies every number. Multiply or divide by
ten to carry on the series in either direction.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


SERIES_M = [("5", "5 numbers about 58% apart"), ("10", "10 numbers about 26% apart"), ("20", "20 numbers about 12% apart"),
            ("40", "40 numbers about 6% apart"), ("80", "80 numbers about 3% apart"), ("own", "Choose how many numbers")]


def compute(v, out):
    m = v.m if v.kind == "own" else int(v.kind)
    need(1 <= m <= 1000 and v.scale > 0, "Use between 1 and 1000 numbers and a scale greater than zero.")
    out.main("Ratio of consecutive numbers", 100 * (10 ** (1 / m) - 1), "% larger", 2)
    rows = []
    for i in range(m):
        r = 10 ** (i / m)
        rows.append((i, r, v.scale * r, math.floor(v.scale * r + .5)))
    out.table(["N", "Number", "Scaled", "Nearest integer"], rows, [0, 4, 4, 0], "Preferred numbers")
    out.rows = rows


def draw(v, out):
    c = Chart("The series", "Position in series", "Scaled number")
    c.points([r[0] for r in out.rows], [r[2] for r in out.rows], "preferred numbers")
    return c


calc = Calculator(
    "Preferred numbers",
    "Evenly proportioned series of sizes (ANSI preferred numbers).",
    [Choice("kind", "Series", SERIES_M, "10"), Int("m", "How many numbers in the series", 15, show=lambda v: v.kind == "own"),
     Num("scale", "Scale factor", 10.0, help="Typically a power of ten")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
