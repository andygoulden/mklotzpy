"""
Find two pairs of gears for an awkward ratio, when you are free to make or buy gears of any size
between two limits. The default values come from a builder who needed a ratio of 1.9945 for an orrery.

### How it works

The original chose the first pair and used continued fractions to find the second, which could miss
some trains. This version finds them all, each listed once whatever order its gears are in.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import search, draw_train


def compute(v, out):
    need(3 <= v.gmin < v.gmax <= 400, "The minimum number of teeth must be at least 3 and less than the maximum.")
    out.value("Desired ratio", v.ratio, places=6)
    from mklotz.gears import trains, pair_text
    found = trains(range(v.gmin, v.gmax + 1), v.ratio, v.err / 100, 2, v.tick, repeat=True)
    out.best = found[0] if found else None
    out.value("Solutions found", len(found))
    if not found:
        out.warn("Nothing is close enough. Allow a larger error or a wider range of teeth.")
        return
    _, a, b, r = found[0]
    out.main("Best gears (driver : driven)", pair_text(a, b))
    out.value("Ratio they give", r, places=6)
    out.value("Error", 100 * (r / v.ratio - 1), "%", 6)
    out.table(["Gears", "Ratio", "Error %"], [(pair_text(a, b), r, f"{100 * (r / v.ratio - 1):+.6f}") for _, a, b, r in found[:300]],
              [0, 6, 0], "Two pairs of gears" + (f", best 300 of {len(found)}" if len(found) > 300 else ""))


def draw(v, out):
    return draw_train(out.best[1], out.best[2], "Best train", "input", "output") if out.best else None


calc = Calculator(
    "Gears for a ratio - two pairs",
    "Find two pairs of gears, of any size within limits, that give a ratio.",
    [Num("ratio", "Desired ratio", 1.9945), Num("err", "Allowable ratio error", 0.01, "%"),
     Int("gmin", "Minimum number of gear teeth", 16), Int("gmax", "Maximum number of gear teeth", 40)],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
