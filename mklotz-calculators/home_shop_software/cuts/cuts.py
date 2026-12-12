"""
Plan how to cut a list of parts from standard lengths of bar, pipe or timber with as little scrap as
possible.

The first line of the data is the standard length. Each following line is `quantity, length`. Any
units will do as long as they are all the same. Saw kerf is not included, so add it to each length.

### How it works

Marv's method fills one bar at a time. It looks at every combination of the pieces still needed that
fits in a bar and chooses the one with the least waste, preferring big pieces whenever the waste is
too short to be useful. The pieces are ticked off and the next bar is planned. Looking for
combinations with *no* waste first sometimes gives a better plan and sometimes a worse one, so try
both. CUTLIST solves the same problem in a different way; compare the two answers.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_pieces, draw_bars


def best_bar(bar, sizes, left, zero, tick):
    """The best set of counts for one bar, or None when zero-waste was asked for and none exists."""
    n, small, best = len(sizes), sizes[-1], [None, None, None]
    counter = [0]

    def walk(i, room, score, x):
        counter[0] += 1
        if counter[0] % 5000 == 0:
            tick()
        if i == n:
            w = 0.0 if abs(room) <= 1e-3 else room
            if not any(x) or (zero and w):
                return
            key = (0, -score) if w < small else (1, w, -score)
            if best[0] is None or key < best[0]:
                best[:] = [key, list(x), w]
            return
        for c in range(min(left[i], int((room + 1e-3) / sizes[i])), -1, -1):
            walk(i + 1, room - c * sizes[i], score + c * 2.0 ** (n - i), x + [c])

    walk(0, bar, 0.0, [])
    return best[1:] if best[1] else None


def compute(v, out):
    rows = data_rows(v.data)
    need(rows, "The first line of the data must be the standard length.")
    bar, pieces = atof(rows[0][0]), read_pieces(rows[1:])
    left, sizes = [p[0] for p in pieces], [p[1] for p in pieces]
    need(bar >= sizes[0], f"The largest piece ({fg(sizes[0])}) is longer than the bar ({fg(bar)}).")
    total = sum(n * s for n, s in pieces)
    least = math.ceil(total / bar - 1e-9)
    plan, waste = [], 0.0
    while any(left):
        got = best_bar(bar, sizes, left, v.zero == "y", v.tick) or best_bar(bar, sizes, left, False, v.tick)
        x, w = got
        waste += w
        left = [a - b for a, b in zip(left, x)]
        if plan and plan[-1][1] == x:
            plan[-1][0] += 1
        else:
            plan.append([1, x, w])
    bars = sum(p[0] for p in plan)
    out.main("Standard lengths needed", bars)
    out.main("Waste", waste, places=3)
    out.value("Theoretical minimum standard lengths", least)
    out.value("Theoretical minimum waste", least * bar - total, places=3)
    out.table(["Bars"] + [fg(s) for s in sizes] + ["Waste each"], [[p[0]] + p[1] + [p[2]] for p in plan],
              [0] * (len(sizes) + 1) + [3], "Pieces of each length to cut from each bar")
    out.sizes = sizes
    out.bars = [(f"{n} ×", bar, [s for c, s in zip(x, sizes) for _ in range(c)]) for n, x, _ in plan]


def draw(v, out):
    return draw_bars(out.bars, out.sizes, "Cutting plan")


calc = Calculator(
    "Cutting list - best use of bars",
    "Cut parts from standard lengths with minimum waste (Marv Klotz's bar-filling method).",
    [Choice("zero", "Search for zero-waste bars first", [("n", "No"), ("y", "Yes")]),
     Data("data", "Standard length, then quantity, length", "CUTS.DAT", height=12)],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
