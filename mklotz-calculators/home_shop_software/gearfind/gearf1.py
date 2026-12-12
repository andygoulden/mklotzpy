"""
Find a single pair of gears for a given ratio, when you are free to make or buy gears of any size
between two limits. For two pairs use GEARF2, and for more use GEARFIND.

### How it works

Every pair of tooth counts in the range is tried. The ratio is first gear : second gear.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import search, draw_train


def compute(v, out):
    need(3 <= v.gmin < v.gmax <= 2000, "The minimum number of teeth must be at least 3 and less than the maximum.")
    out.value("Desired ratio", v.ratio, places=6)
    search(v, out, v.ratio, v.err, range(v.gmin, v.gmax + 1), 1, True)


def draw(v, out):
    return draw_train(out.best[1], out.best[2], "Best pair", "input", "output") if out.best else None


calc = Calculator(
    "Gears for a ratio - one pair",
    "Find one pair of gears, of any size within limits, that gives a ratio.",
    [Num("ratio", "Desired ratio", 2.54), Num("err", "Allowable ratio error", 0.5, "%"),
     Int("gmin", "Minimum number of gear teeth", 15), Int("gmax", "Maximum number of gear teeth", 100)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
