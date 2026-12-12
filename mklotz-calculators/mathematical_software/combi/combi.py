"""
List every way of choosing `M` things from `N`. Use it to try each combination of slightly different parts to find the best fit, or to test every combination of options.

The things are lettered A-Z and then a-z. *One change at a time* order swaps just one item from each line to the next, as the DOS program did, which saves time if you
are physically swapping parts.

### How it works

The number of combinations is `N! / (M! (N - M)!)`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import itertools

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
MOST = 20000


def revolve(n, m, forward=True):
    """Combinations of range(n), each differing from the last by one swap (revolving-door order)."""
    if m == 0:
        yield ()
    elif m == n:
        yield tuple(range(n))
    elif forward:
        yield from revolve(n - 1, m, True)
        for c in revolve(n - 1, m - 1, False):
            yield c + (n - 1,)
    else:
        for c in revolve(n - 1, m - 1, True):
            yield c + (n - 1,)
        yield from revolve(n - 1, m, False)


def compute(v, out):
    need(1 <= v.n <= 52, "The number of things must be from 1 to 52.")
    need(1 <= v.m <= v.n, "You cannot take more things than there are.")
    total = math.comb(v.n, v.m)
    out.main("Number of combinations", f"{total:,}")
    it = revolve(v.n, v.m) if v.order == "swap" else itertools.combinations(range(v.n), v.m)
    rows = [(i + 1, "".join(ALPHA[k] for k in c)) for i, c in enumerate(itertools.islice(it, MOST))]
    if total > MOST:
        out.warn(f"Only the first {MOST:,} are listed.")
    out.table(["No", "Combination"], rows, 0, f"{v.n} things taken {v.m} at a time")


def draw(v, out):
    g = Chart(f"Combinations of {v.n} things", "How many are taken (M)", "Number of combinations")
    g.points(list(range(1, v.n + 1)), [math.comb(v.n, m) for m in range(1, v.n + 1)], "combinations")
    g.vline(v.m, f"M = {v.m}")
    return g


calc = Calculator(
    "List of combinations",
    "Count and list the combinations of N things taken M at a time.",
    [Int("n", "Number of things (N)", 6), Int("m", "Taken at a time (M)", 4), Choice("order", "Order", [("swap", "One change at a time"), ("abc", "Alphabetical")])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
