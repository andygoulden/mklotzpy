"""
Centre round stock on the milling machine with only an edge finder. Find the edge near 3 o'clock and move in by
half the diameter, then do the same from 12 o'clock. Repeat. The error shrinks astonishingly quickly, as this
shows. Guy Lautard describes the "Osborne Maneuver" in *The Machinist's Bedside Reader 2*, page 159.

### How it works

If you start `d1` away from the true centre line, you touch the stock slightly round from its widest point. Moving
in by the radius `R` leaves an error of `d2 = R (1 - cos(asin(d1/R)))`. That becomes the starting error for the
next axis. Two rounds are normally plenty.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    r = v.d / 2
    need(r > 0 and 0 <= v.off < r, "The initial offset must be less than the radius.")
    rows, d1 = [], v.off
    for i in range(6):
        d2 = r * (1 - math.sqrt(1 - (d1 / r) ** 2))
        rows.append((i + 1, d1, d2, math.hypot(d1, d2)))
        d1 = d2
    out.main("Error after two rounds", rows[1][3], places=8)
    out.table(["Round", "Error on first axis", "Error on second axis", "Distance from centre"], rows, [0, 8, 8, 8], "How the error shrinks")


def draw(v, out):
    r, e = v.d / 2, v.off
    g = Drawing("First touch on the stock")
    f = .12 * r
    x = math.sqrt(r * r - e * e)
    g.circle(0, 0, r)
    g.axis(-1.15 * r, 0, 1.45 * r, 0)
    g.axis(0, -1.15 * r, 0, 1.3 * r)
    g.circle(math.sqrt((r + f) ** 2 - e * e), e, f, TOOL, TOOLINK)
    g.line(0, e, x, e, TOOLINK, 1.2, DASH)
    g.cross(0, 0)
    g.dim(-.3 * r, 0, -.3 * r, e, f"offset {fg(e)}", 14)
    g.leader(math.sqrt((r + f) ** 2 - e * e) + f, e, "edge finder", 20, -40, TOOLINK)
    return g


calc = Calculator(
    "Osborne manoeuvre",
    "How quickly repeated edge-finding homes in on the centre of round stock.",
    [Num("d", "Workpiece diameter", 2.0), Num("off", "Initial offset", 0.1)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
