"""
Some numbers of divisions, usually large primes, cannot be made with the plates that came with a
dividing head. A *differential* dividing head solves this by gearing the hole plate to the spindle so
that the plate itself creeps round as you index.

The data block lists the worm ratio, the holes in the rapid-index plate (`-1` if none), the available
hole circles, a line with `-1`, and then the gears supplied with the head.

### How it works

If an ordinary solution exists it is given first. Otherwise a nearby number of divisions `N'` is
chosen that the plate can do, and the plate is geared to the spindle to correct the difference. The
gear ratio needed is `|N' - N| × worm ratio / N'`. When `N'` is larger than `N` the plate must turn
the same way as the crank; when it is smaller it must turn the opposite way. Add idler gears to get
the right direction.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import trains, pair_text, draw_train
from mklotz.shop import read_head, crank, draw_plate


def compute(v, out):
    ratio, rapid, holes, gears = read_head(v.data)
    full, ln, ld = crank(ratio, v.n)
    out.value("Worm gear ratio", f"{ratio}:1")
    out.value("Crank turns per division", f"{full * ld + ln}/{ld} = {fg(ratio / v.n, 8)}")
    out.plate = out.best = None
    if rapid > 0 and rapid % v.n == 0:
        out.main("Rapid indexing plate", f"step {rapid // v.n} holes")
        out.plate = (rapid, rapid // v.n, 0)
    simple = [(h, h * ln // ld) for h in holes if h % ld == 0]
    if ln == 0:
        out.main("Simple indexing", f"{full} full turns of the crank")
        return
    if simple:
        out.heading("Simple indexing - no gears needed")
        for h, s in simple:
            out.main(f"{h}-hole plate", f"{full} full turns and {s} holes")
        out.plate = (simple[0][0], simple[0][1], full)
        return
    if out.plate:
        return
    out.text(f"No simple solution: it would need a plate with a multiple of {ld} holes.")
    need(gears, "No gears are listed in the data, so a differential solution cannot be found.")
    rows, train_rows = [], []
    for p in holes:
        mid = math.floor(ratio * p / v.n)
        for j in range(max(1, mid - 2), mid + 3):
            approx = ratio * p / j
            g = abs(approx - v.n) * ratio / approx
            if g < 1e-12:
                continue
            for k in range(1, v.pairs + 1):
                for err, a, b, r in trains(gears, g, v.acc / 100, k, v.tick, 50):
                    way = "same as crank" if approx > v.n else "opposite to crank"
                    rows.append((err, p, j, g, way, a, b, r))
    if not rows:
        out.warn("No differential solution was found. Allow more gear pairs or a larger error.")
        return
    rows.sort(key=lambda r: (round(r[0], 12), len(r[5]), r[1]))
    e, p, j, g, way, a, b, r = out.best = rows[0]
    out.heading("Best differential solution")
    out.main("Hole plate", p)
    out.main("Indexing increment", j, "holes")
    out.main("Gears (spindle to plate)", pair_text(a, b))
    out.main("Plate turns", way)
    out.table(["Plate", "Increment", "Gear ratio", "Plate turns", "Driver:driven", "Actual ratio", "Error %"],
              [(p, j, g, way, pair_text(a, b), r, f"{100 * e:.2E}") for e, p, j, g, way, a, b, r in rows[:300]],
              [0, 0, 6, 0, 0, 6, 0], f"{len(rows)} differential solution(s), best first")


def draw(v, out):
    if out.plate:
        h, s, f = out.plate
        return draw_plate(h, s, f)
    if out.best:
        _, p, j, g, way, a, b, r = out.best
        return [draw_train(a, b, "Gears between spindle and hole plate", "spindle", "hole plate"),
                draw_plate(p, j % p, j // p)]


calc = Calculator(
    "Differential dividing head",
    "Plate, increment and gears for awkward numbers of divisions.",
    [Int("n", "Number of workpiece divisions", 67), Int("pairs", "Maximum gear pairs to examine", 1),
     Num("acc", "Allowable gear ratio error", 0.01, "%"),
     Data("data", "Worm ratio, rapid index, plates, -1, gears", "DDH.DAT")],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
