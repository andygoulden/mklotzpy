"""
Choose gauge blocks from the standard 81-piece inch set to make a given height.

The set contains 0.1001 - 0.1009 by 0.0001, 0.101 - 0.149 by 0.001, 0.050 - 0.950 by 0.050, and 1, 2, 3 and 4 inches.

### How it works

Marv's program took away the ten-thousandths, then the thousandths, and so on. This version finds the combination that uses the *fewest*
blocks, which also finds some small heights the original could not. For your own set of blocks, use SPACEBLK.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gageblocks import report, draw_stack


def compute(v, out):
    need(v.x >= .05, "The smallest block in the set is 0.05 in.")
    out.b = report(out, round(v.x, 4))
    if out.b:
        out.table(["Block", "Remaining"], [(b, round(v.x, 4) - sum(out.b[:i + 1]) + 0.0) for i, b in enumerate(out.b)], 4, "Blocks, largest first")


def draw(v, out):
    if not out.b:
        return None
    g = Drawing("The stack")
    top = draw_stack(g, out.b, 0, 0, max(.35, sum(out.b) * .3))
    g.dim(0, 0, 0, top, fx(top), 16)
    return g


calc = Calculator(
    "Gauge blocks from an 81-piece set",
    "Fewest standard gauge blocks that make a given height.",
    [Num("x", "Required spacer size", 3.6742, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
