"""
Mike Graham's answer to the same problem as CUTS: cut a list of parts from standard lengths with
little waste. It is often better than CUTS and is never slow.

The first line of the data is the standard length. Each following line is `quantity, length`.

### How it works

CUTS picks the best pieces for each bar. This method works the other way round: it takes the pieces
from longest to shortest and cuts each one from the shortest offcut it will fit, starting a new bar
only when it must. Computer scientists call this *best-fit decreasing*.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_pieces, draw_bars


def compute(v, out):
    rows = data_rows(v.data)
    need(rows, "The first line of the data must be the standard length.")
    bar, pieces = atof(rows[0][0]), read_pieces(rows[1:])
    need(bar >= pieces[0][1], f"The largest piece ({fg(pieces[0][1])}) is longer than the bar ({fg(bar)}).")
    total, stock = sum(n * s for n, s in pieces), []
    for n, s in pieces:
        for _ in range(n):
            fits = [b for b in stock if b[0] >= s - 1e-9]
            if fits:
                b = min(fits, key=lambda b: b[0])
            else:
                b = [bar, []]
                stock.append(b)
            b[0] -= s
            b[1].append(s)
    least = math.ceil(total / bar - 1e-9)
    out.main("Standard lengths needed", len(stock))
    out.main("Waste", sum(b[0] for b in stock), places=3)
    out.value("Number of pieces", sum(n for n, _ in pieces))
    out.value("Total length of pieces", total, places=3)
    out.value("Theoretical minimum standard lengths", least)
    out.value("Theoretical minimum waste", least * bar - total, places=3)
    out.table(["Bar", "Cut these pieces", "Left over"],
              [(i, ", ".join(fg(s) for s in c), w) for i, (w, c) in enumerate(stock, 1)], [0, 0, 3])
    out.bars = [(f"#{i}", bar, c) for i, (w, c) in enumerate(stock, 1)]
    out.sizes = [s for _, s in pieces]


def draw(v, out):
    return draw_bars(out.bars, out.sizes, "Cutting plan")


calc = Calculator(
    "Cutting list - longest piece first",
    "Cut parts from standard lengths with minimum waste (Mike Graham's method).",
    [Data("data", "Standard length, then quantity, length", "CUTS.DAT", height=12)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
