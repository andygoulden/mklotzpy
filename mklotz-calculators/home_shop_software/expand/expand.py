"""
How much does a part grow when it warms up, or how hot must it be to grow by a given amount? Useful
for shrink fits and for judging the effect of temperature on measurements.

The data block lists materials as `name, coefficient` in parts per million per °F. Choose *Other* to
type in a coefficient.

### How it works

`change in length = coefficient × length × change in temperature`
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def materials(v):
    rows = [(r[0], atof(r[1])) for r in data_rows(v.data) if len(r) > 1]
    return sorted(rows, key=lambda r: r[0].lower())


def compute(v, out):
    cte = v.cte if v.mat == "other" else materials(v)[int(v.mat)][1]
    need(cte and v.length > 0, "The coefficient and the length must not be zero.")
    if v.find == "l":
        dt, dl = v.dt, cte * 1e-6 * v.length * v.dt
    else:
        dl, dt = v.dl, v.dl / (cte * 1e-6 * v.length)
    out.value("Coefficient of expansion", cte, "ppm/degF", 2)
    out.value("", cte * 1.8, "ppm/degC", 2)
    out.value("Length change", dl, "in", 6, main=v.find == "l")
    out.value("Temperature change", dt, "degF", 2, main=v.find == "t")
    out.value("", dt / 1.8, "degC", 2)
    out.dl, out.dt = dl, dt


def draw(v, out):
    g = Drawing("Thermal expansion", caption="Change in length exaggerated")
    up = out.dl >= 0
    d = 1.2 if up else -1.2
    g.rect(0, 2.2, 10, 3.4)
    g.rect(0, 0, 10 + d, 1.2, TOOL if up else WATER, TOOLINK if up else DIM)
    g.line(10, -.6, 10, 3.6, SOFT, 1, DASH)
    g.text(5, 2.8, "before", size=12)
    g.text(5, .6, f"{'+' if out.dt >= 0 else ''}{fg(out.dt, 4)} °F", size=12)
    g.dim(0, 3.4, 10, 3.4, f"{fg(v.length)} in", 16)
    g.dim(min(10, 10 + d), 0, max(10, 10 + d), 0, f"{fx(out.dl, 6)} in", -16)
    return g


calc = Calculator(
    "Thermal expansion",
    "Length change from temperature change, or the other way round, for many materials.",
    [Choice("mat", "Material", lambda v: [(str(i), m[0]) for i, m in enumerate(materials(v))] + [("other", "Other (type it in)")]),
     Num("cte", "Coefficient of expansion", 10.0, "ppm/degF", show=lambda v: v.mat == "other"),
     Num("length", "Nominal length of object", 1.0, "in"),
     Choice("find", "Find", [("l", "Length change"), ("t", "Temperature change")]),
     Num("dt", "Temperature change", 100.0, "degF", show=lambda v: v.find == "l"),
     Num("dl", "Length change", 0.0001, "in", show=lambda v: v.find == "t"),
     Data("data", "Materials: name, ppm/degF", "EXPAND.DAT", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
