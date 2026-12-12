"""
Search for trains of one, two, three or four pairs of gears giving a ratio, when you are free to make
or buy gears of any size between two limits.

Begin with a generous error and a narrow range of teeth, then tighten up. The search time grows
quickly with the number of pairs.

### How it works

The original was a brute-force search of every arrangement. This one sorts the products of the gears
and looks up matches, so it is far faster, and it lists each set of gears once rather than in every order.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import search, draw_train


def compute(v, out):
    need(3 <= v.gmin < v.gmax <= 400, "The minimum number of teeth must be at least 3 and less than the maximum.")
    need(math.comb(v.gmax - v.gmin + v.pairs, v.pairs) < 3e6, "That search is too big. Use fewer pairs or a narrower range of teeth.")
    out.value("Desired ratio", v.ratio, places=6)
    search(v, out, v.ratio, v.err, range(v.gmin, v.gmax + 1), v.pairs, True)


def draw(v, out):
    return draw_train(out.best[1], out.best[2], "Best train", "input", "output") if out.best else None


calc = Calculator(
    "Gears for a ratio - up to four pairs",
    "Search for gear trains of one to four pairs that give a ratio.",
    [Num("ratio", "Desired ratio", 1.9945), Num("err", "Allowable ratio error", 0.01, "%"),
     Int("pairs", "Maximum number of gear pairs", 2), Int("gmin", "Minimum number of gear teeth", 16),
     Int("gmax", "Maximum number of gear teeth", 40)],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
