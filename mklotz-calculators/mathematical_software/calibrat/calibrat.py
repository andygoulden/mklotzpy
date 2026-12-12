"""
Calibrate anything with a linear scale, such as a thermometer, dial or home-made gauge, from a few known points. List pairs of *true value, measured value*
and the best straight line through them is found. A table then converts readings to true values and the other way round.

Two points are enough to fix a line, but use more: they average out reading errors and show whether the scale really is linear.

### How it works

An ordinary least-squares fit to `measured = A × true + B`, so `true = (measured - B) / A`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def points(v):
    p = sorted((atof(r[0]), atof(r[1])) for r in data_rows(v.data) if len(r) > 1)
    need(len(p) >= 2, "List at least two pairs of true value, measured value.")
    return p


def compute(v, out):
    p = points(v)
    n = len(p)
    mx, my = sum(x for x, _ in p) / n, sum(y for _, y in p) / n
    sxx = sum((x - mx) ** 2 for x, _ in p)
    need(sxx > 0, "The true values are all the same, so no line can be fitted.")
    a = sum((x - mx) * (y - my) for x, y in p) / sxx
    b = my - a * mx
    out.a, out.b, out.p = a, b, p
    out.value("Data pairs", n)
    out.main("Slope A", a, places=6)
    out.main("Offset B", b, places=6)
    out.text(f"measured = {fg(a)} × true {'+' if b >= 0 else '-'} {fg(abs(b))}")
    need(a != 0, "The readings do not change with the true value, so the scale cannot be calibrated.")
    out.table(["True", "Measured", "Line", "Error"], [(x, y, a * x + b, y - a * x - b) for x, y in p], 4, "How well the line fits")
    need(v.step > 0 and v.stop >= v.start, "The table must run from a lower to a higher value in steps greater than zero.")
    need((v.stop - v.start) / v.step <= 5000, "That increment gives too many rows.")
    rows = [(t, (t - b) / a, a * t + b) for t in frange(v.start, v.stop, v.step)]
    out.table(["Value", "If measured, true is", "If true, measured is"], rows, 4, "Calibration table")


def draw(v, out):
    g = Chart("Calibration", "True value", "Measured value")
    x1, x2 = min(v.start, out.p[0][0]), max(v.stop, out.p[-1][0])
    g.line([x1, x2], [out.a * x1 + out.b, out.a * x2 + out.b], "best line")
    g.points([p[0] for p in out.p], [p[1] for p in out.p], "your data")
    return g


calc = Calculator(
    "Calibrate a linear scale",
    "Best straight line through calibration points, with conversion table.",
    [Num("start", "Table starts at", lambda v: points(v)[0][0]), Num("stop", "Table ends at", lambda v: points(v)[-1][0]),
     Num("step", "Table increment", lambda v: (v.stop - v.start) / 10 or 1.0), Data("data", "True value, measured value", "CALIBRAT.DAT", height=10)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
