"""
Which hole circles must you own, or make, to be able to index every number of divisions up to some
limit? Useful when making a dividing head or shopping for plates.

### How it works

For each number of divisions the leftover fraction of a crank turn is reduced to its lowest terms, and
its denominator is the smallest circle that will do. A circle can be left out when another one on the
list is a multiple of it.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import crank


def compute(v, out):
    need(v.ratio > 0 and 2 <= v.n <= 2000, "Use a worm ratio above zero and between 2 and 2000 divisions.")
    need_ = sorted({crank(v.ratio, n)[2] for n in range(2, v.n + 1) if v.ratio % n})
    out.plates = [p for i, p in enumerate(need_) if not any(q % p == 0 for q in need_[i + 1:])]
    out.main("Number of hole circles needed", len(out.plates))
    out.table(["Hole circles required for all divisions up to " + str(v.n)],
              [[", ".join(map(str, out.plates[i:i + 12]))] for i in range(0, len(out.plates), 12)], 0)


def draw(v, out):
    g = Drawing("Circles needed, shown as rings of holes")
    big = out.plates[-9:]
    g.circle(0, 0, len(big) + 2.8, PART)
    for i, n in enumerate(big):
        r = i + 2.5
        for j in range(n):
            g.circle(r * cosd(90 - 360 * j / n), r * sind(90 - 360 * j / n), min(.22, 2.2 * r / n), HOLE, INK, .8)
    g.circle(0, 0, 0.8, HOLE)
    g.caption = "Holes: " + ", ".join(map(str, big)) + (" (largest circles only)" if len(out.plates) > 9 else "")
    return g


calc = Calculator(
    "Dividing head - plates required",
    "Hole circles needed to index every number of divisions up to a limit.",
    [Int("ratio", "Dividing head worm gear ratio", 40), Int("n", "Maximum number of divisions needed", 50)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
