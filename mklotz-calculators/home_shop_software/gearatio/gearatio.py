"""
Which of the gears *you already have* will give a wanted ratio? List your gears in the data block,
then set the ratio, how close it must be and how many pairs you are prepared to use.

Start with one pair. If nothing suits, try two, then three; the time taken goes up steeply.

### How it works

Every combination of the gears in the list is tried, using each gear only once. A train is written
`driver:driven - driver:driven`, and its ratio is the product of the drivers divided by the product of the
driven gears.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import search, draw_train


def compute(v, out):
    gears = sorted(int(atof(r[0])) for r in data_rows(v.data))
    need(len(gears) >= 2, "List at least two gears in the data.")
    need(min(gears) > 0, "Every gear needs at least one tooth.")
    out.value("Gears available", len(gears))
    out.value("Required ratio", v.ratio, places=6)
    search(v, out, v.ratio, v.err, gears, v.pairs, False)


def draw(v, out):
    return draw_train(out.best[1], out.best[2], "Best train", "input", "output") if out.best else None


calc = Calculator(
    "Gear ratio from available gears",
    "Find which of the gears you own give a required ratio.",
    [Num("ratio", "Required ratio", 0.5), Num("err", "Allowable ratio error", 0.01, "%"),
     Int("pairs", "Maximum gear pairs to examine", 1), Data("data", "Gears available (teeth)", "GEARATIO.DAT", height=10)],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
