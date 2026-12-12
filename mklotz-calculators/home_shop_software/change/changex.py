"""
The simpler, earlier version of CHANGE. It tries one pair of gears, then two pairs, then three, and
stops as soon as it finds any train that is accurate enough - handy when you only want the shortest
train that will do.

The data block lists the leadscrew pitch (or pitches) in threads per inch, a line with `-1`, and then
the tooth counts of the gears you own. In a pair such as `20:50` the first gear is the driver.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import trains, pair_text, draw_train


def compute(v, out):
    vals = [atof(r[0]) for r in data_rows(v.data)]
    need(any(x < 0 for x in vals), "The data needs leadscrew pitch(es), then -1, then the gears.")
    cut = next(i for i, x in enumerate(vals) if x < 0)
    screws, gears = sorted(vals[:cut]), sorted(int(x) for x in vals[cut + 1:])
    need(screws and len(gears) > 1, "Enter at least one leadscrew pitch and two gears.")
    need(v.tpi > 0, "The thread pitch must be greater than zero.")
    for s in screws:
        out.value(f"Required ratio for {fg(s)} tpi leadscrew", s / v.tpi, places=6)
    out.best = None
    for n in (1, 2, 3):
        rows = []
        for s in screws:
            for f in trains(gears, s / v.tpi, v.acc / 100, n, v.tick):
                rows.append((f[0], s, f))
        if rows:
            rows.sort(key=lambda r: (r[0], r[1]))
            out.best = rows[0][2]
            out.table(["Leadscrew tpi", "Driver:driven", "Ratio", "Error %"],
                      [(fg(s), pair_text(a, b), r, f"{100 * (r / (s / v.tpi) - 1):+.2E}") for _, s, (_, a, b, r) in rows[:300]],
                      [0, 0, 6, 0], f"{len(rows)} solution(s) with {n} gear pair{'s' * (n > 1)}")
            return
    out.warn("No solution found with up to three gear pairs. Allow a larger error.")


def draw(v, out):
    return draw_train(out.best[1], out.best[2], "Best gear train found") if out.best else None


calc = Calculator(
    "Change gears - shortest train",
    "Find the shortest change-gear train that cuts a thread within a given error.",
    [Num("tpi", "Thread pitch to cut", 21.0, "tpi"), Num("acc", "Allowable thread pitch error", 0.01, "%"),
     Data("data", "Lathe data: leadscrew tpi, -1, gears", "CHANGEX.DAT")],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
