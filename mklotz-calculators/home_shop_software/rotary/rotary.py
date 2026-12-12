"""
A table of rotary-table settings for any number of divisions, in decimal degrees and in degrees, minutes and seconds. Print it
and tick off each cut as you make it.

### How it works

Division `k` of `N` is at `360 k / N` degrees. Each figure is calculated afresh, so rounding errors do not build up.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(1 <= v.n <= 5000, "Use between 1 and 5000 divisions.")
    rows = []
    for k in range(v.n + 1):
        a = k * 360 / v.n
        s = math.floor(a * 3600 + .5)
        rows.append((k, a, s // 3600 % 360, s // 60 % 60, s % 60))
    out.main("Angle between divisions", 360 / v.n, "deg")
    out.value("", dms(360 / v.n))
    out.table(["Division", "Decimal deg", "Deg", "Min", "Sec"], rows, [0, 4, 0, 0, 0], "Rotary table settings")


def draw(v, out):
    g = Drawing(f"{v.n} divisions")
    g.circle(0, 0, 1)
    g.circle(0, 0, .15, HOLE)
    for i in range(min(v.n, 720)):
        a = 90 - 360 / v.n * i
        g.line(.82 * cosd(a), .82 * sind(a), cosd(a), sind(a), TOOLINK if i < 2 else INK, 2 if i < 2 else 1)
        if v.n <= 36:
            g.text(1.09 * cosd(a), 1.09 * sind(a), str(i), size=11)
    if v.n > 1:
        e = 90 - 360 / v.n
        g.line(0, .15, 0, .82, SOFT, 1, DASH)
        g.line(.15 * cosd(e), .15 * sind(e), .82 * cosd(e), .82 * sind(e), SOFT, 1, DASH)
        g.text(.5 * cosd(90 - 180 / v.n), .5 * sind(90 - 180 / v.n), f"{fx(360 / v.n, 3)}°", dx=8 if v.n > 12 else 0, size=12, bg="#ffffff")
    return g


calc = Calculator(
    "Rotary table divisions",
    "A table of rotary-table angles for any number of divisions.",
    [Int("n", "Number of divisions", 13)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
