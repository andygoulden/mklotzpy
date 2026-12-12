"""
Lay out holes of *different* sizes round a circle with the same gap between each, as for a punch holder or a tap guide. List the hole diameters in the order you want them.

Leave the bolt-circle diameter blank to get the smallest possible. If you enter a rounder, larger figure, the gap grows to suit.

### How it works

On a bolt circle of radius `R`, a hole of diameter `d` takes up an angle of `2 asin(d / 2R)` and each gap `s` takes `s / R` radians. `R` is adjusted until the total is
360°. The gaps are measured round the arc.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    d = [atof(r[0]) for r in data_rows(v.data)]
    need(len(d) >= 2 and min(d) > 0, "List at least two hole diameters, all greater than zero.")
    need(v.space >= 0, "The gap between holes cannot be negative.")
    n = len(d)
    def total(R):
        return sum(2 * math.asin(min(1, x / 2 / R)) for x in d) + n * v.space / R
    lo = max(d) / 2
    hi = (sum(d) + n * v.space) * 2 + lo
    if total(lo) <= TWOPI:
        hi = lo
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if total(mid) > TWOPI else (lo, mid)
    least = 2 * hi
    out.value("Number of holes", n)
    out.value("Smallest and largest hole", f"{fx(min(d))} and {fx(max(d))}")
    out.main("Minimum bolt circle diameter", least)
    bcd = v.bcd or least
    need(bcd >= least - 5e-5, f"The bolt circle must be at least {fx(least)} in diameter.")
    R = bcd / 2
    half = [asnd(min(1, x / 2 / R)) for x in d]
    gap = (360 - 2 * sum(half)) / n
    out.value("Bolt circle diameter used", bcd)
    out.value("Gap between holes", gap * RPD * R)
    rows, t = [], 0.0
    for i, x in enumerate(d):
        rows.append((i + 1, x, R * cosd(t) + 0.0, R * sind(t) + 0.0, t))
        t += half[i] + half[(i + 1) % n] + gap
    out.table(["N", "Hole dia", "x", "y", "Angle (deg)"], rows, 4, "Hole positions")
    out.value("Theoretical minimum stock diameter", bcd + max(d))
    out.main("Recommended stock diameter", bcd + max(d) + 2 * gap * RPD * R)
    out.rows, out.R, out.stock = rows, R, bcd + max(d) + 2 * gap * RPD * R


def draw(v, out):
    g = Drawing("Hole layout")
    g.circle(0, 0, out.stock / 2)
    g.circle(0, 0, out.R, "", SOFT, 1, CENTRE)
    for n, d, x, y, _ in out.rows:
        g.circle(x, y, d / 2, HOLE)
        g.text(x, y, str(n), size=11)
    g.axis(-out.stock * .55, 0, out.stock * .55, 0)
    g.axis(0, -out.stock * .55, 0, out.stock * .55)
    g.caption = f"Stock ø {fx(out.stock)}, bolt circle ø {fx(2 * out.R)}"
    return g


calc = Calculator(
    "Ring of holes of different sizes",
    "Evenly gapped layout for holes of mixed diameters on one circle.",
    [Num("space", "Desired gap between holes", 0.1), Num("bcd", "Bolt circle diameter", None, optional=True, help="Leave blank for the minimum"),
     Data("data", "Hole diameters, in order", "VREV.DAT", height=12)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
