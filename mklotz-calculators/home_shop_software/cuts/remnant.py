"""
Like CUTLIST, but for the rack of odd-length offcuts you already have rather than new standard
lengths. It also allows for the width of the saw cut.

The data holds the saw kerf, then the offcuts as `quantity, length`, then a line with `0,0`, then the
pieces you need as `quantity, length`.

### How it works

The pieces are taken from longest to shortest and each is cut from the shortest offcut that will take
it plus one saw cut.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_pieces, draw_bars


def compute(v, out):
    rows = data_rows(v.data)
    need(len(rows) > 3, "The data needs the kerf, the remnants, a 0,0 line, then the pieces.")
    kerf = atof(rows[0][0])
    cut = next((i for i, r in enumerate(rows[1:], 1) if atof(r[0]) == 0), None)
    need(cut, "Put a line with 0,0 between the remnants and the pieces.")
    rem, pieces = read_pieces(rows[1:cut]), read_pieces(rows[cut + 1:])
    stock = [[s, s, []] for n, s in rem for _ in range(n)]          # left, length, cuts
    missing = []
    for n, s in pieces:
        for _ in range(n):
            fits = [b for b in stock if b[0] >= s + kerf - 1e-3]
            if not fits:
                missing.append(s)
                continue
            b = min(fits, key=lambda b: b[0])
            b[0] -= s + kerf
            b[2].append(s)
    need_len = sum(n * s for n, s in pieces)
    tbars = sum(b[1] for b in stock)
    cuts = sum(len(b[2]) for b in stock)
    if missing:
        out.warn(f"{len(missing)} piece(s) could not be cut: " + ", ".join(fg(m) for m in missing))
    out.main("Pieces assigned", f"{cuts} of {sum(n for n, _ in pieces)}")
    out.value("Total length of remnants", tbars, places=3)
    out.value("Total length of pieces needed", need_len, places=3)
    out.value("Kerf waste", cuts * kerf, places=3)
    drop = sum(max(0.0, b[0]) for b in stock)
    out.value("Drop waste (offcuts remaining)", drop, places=3)
    out.value("Kerf + drop waste", cuts * kerf + drop, places=3)
    out.table(["Remnant", "Cut these pieces", "Kerf", "Drop"],
              [(b[1], ", ".join(fg(s) for s in b[2]) or "(unused)", len(b[2]) * kerf, max(0.0, b[0])) for b in stock], [3, 0, 3, 3])
    out.bars = [(fg(b[1]), b[1], b[2]) for b in stock]
    out.sizes, out.kerf = [s for _, s in pieces], kerf


def draw(v, out):
    return draw_bars(out.bars, out.sizes, "Cutting plan for remnants", out.kerf)


calc = Calculator(
    "Cutting list - from offcuts",
    "Plan how to cut parts from a collection of random-length remnants, allowing for saw kerf.",
    [Data("data", "Kerf; remnants; 0,0; pieces (quantity, length)", "REMNANT.DAT", height=14)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
