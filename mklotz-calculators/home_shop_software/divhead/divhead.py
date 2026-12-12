"""
Crank turns and hole count for indexing work on a dividing head with any worm ratio and any set of
hole plates.

The data block lists the worm ratio, the holes in the rapid-index plate on the spindle (`-1` if there
is none), and then the number of holes in each circle of your plates.

### How it works

One division needs `worm ratio / divisions` turns of the crank. The whole number is full turns. The
remaining fraction, in its lowest terms, can be made on any hole circle that is a multiple of its
denominator. Count *spaces*, not holes, when setting the sector arms.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_head, crank, draw_plate


def compute(v, out):
    ratio, rapid, holes, _ = read_head(v.data)
    full, ln, ld = crank(ratio, v.n)
    out.value("Worm gear ratio", f"{ratio}:1")
    out.value("Crank turns per division", f"{ratio}/{v.n} = {fg(ratio / v.n, 10)}")
    out.plate = None
    if rapid > 0 and rapid % v.n == 0:
        out.main("Rapid indexing plate", f"step {rapid // v.n} of {rapid} holes")
        out.plate = (rapid, rapid // v.n, 0)
    if ln == 0:
        out.main("Full turns of crank", full)
        return
    sol = [(h, h * ln // ld) for h in holes if h % ld == 0]
    if sol:
        out.value("Turns required", f"{full} & {ln}/{ld}")
        for h, s in sol:
            out.main(f"On the {h}-hole circle", f"{full} full turns and {s} holes")
        out.plate = (sol[0][0], sol[0][1], full)
    elif not out.plate:
        out.warn(f"No solution using the available plates. A plate with a multiple of {ld} holes is needed "
                 "(or see the differential dividing head calculator).")


def draw(v, out):
    if out.plate:
        h, s, f = out.plate
        return draw_plate(h, s, f, "Rapid index plate" if f == 0 and h == read_head(v.data)[1] else "Hole plate")


calc = Calculator(
    "Dividing head - turns and holes",
    "Crank turns and hole-plate settings for a number of divisions.",
    [Int("n", "Number of workpiece divisions", 14),
     Data("data", "Worm ratio, rapid index holes, hole circles", "DIVHEAD.DAT")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
