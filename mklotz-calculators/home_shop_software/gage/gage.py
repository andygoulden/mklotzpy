"""
Gauge numbers mean different things for wire and for sheet metal. This looks up the size for a gauge
number, or the nearest gauge for a thickness, in either system.

Wire sizes are American Wire Gauge (Brown & Sharpe). Sheet sizes are the US Manufacturers' Standard
Gauge for steel. The data block holds the wire table, a line starting `xx`, and then the sheet table, each
as `gauge, size in inches`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def tables(v):
    out, k = ([], []), 0
    for r in data_rows(v.data):
        if r[0].lower().startswith("xx"):
            k += 1
        elif len(r) > 1 and k < 2:
            out[k].append((r[0], atof(r[1])))
    return out


def compute(v, out):
    t = tables(v)[v.kind == "s"]
    need(t, "No gauges were found in the data.")
    what = "Sheet" if v.kind == "s" else "Wire"
    if v.find == "s":
        i = next((i for i, g in enumerate(t) if g[0] == v.gauge.strip()), None)
        need(i is not None, f"{what} gauge “{v.gauge}” is not in the table.")
        out.main(f"Size of {what.lower()} gauge {t[i][0]}", t[i][1], "in")
    else:
        i = min(range(len(t)), key=lambda i: abs(t[i][1] - v.size))
        out.main(f"Closest {what.lower()} gauge", t[i][0])
        out.value("Its size", t[i][1], "in")
    out.value("", t[i][1] * MPI, "mm")
    if v.kind == "w":
        out.value("Cross-sectional area", PI / 4 * (t[i][1] * MPI) ** 2, "mm²")
    near = t[max(0, i - 4):i + 5]
    out.table(["", "Gauge", "Size (in)", "Size (mm)"], [("►" if g is t[i] else "", g[0], g[1], g[1] * MPI) for g in near],
              [0, 0, 4, 3], "Neighbouring gauges")
    out.near, out.pick = near, t[i]


def draw(v, out):
    g = Drawing("Gauge sizes to scale")
    x, top = 0.0, max(s for _, s in out.near)
    for n, s in out.near:
        on = n == out.pick[0]
        if v.kind == "w":
            x += s / 2
            g.circle(x, 0, s / 2, TOOL if on else PART, TOOLINK if on else INK)
            g.text(x, -top / 2, n, dy=14, bold=on, color=TOOLINK if on else INK)
            x += s / 2 + top * .22
        else:
            g.rect(x, 0, x + s, 5 * top, TOOL if on else PART, TOOLINK if on else INK)
            g.text(x + s / 2, 0, n, dy=14, bold=on, color=TOOLINK if on else INK)
            x += s + top * .6
    return g


calc = Calculator(
    "Wire and sheet gauges",
    "Convert between gauge number and size for wire and sheet metal.",
    [Choice("kind", "Material", [("w", "Wire"), ("s", "Sheet")]), Choice("find", "Find", [("s", "Size from gauge"), ("g", "Gauge from size")]),
     Text("gauge", "Gauge designation", "10", show=lambda v: v.find == "s"),
     Num("size", "Thickness or diameter", 0.1, "in", show=lambda v: v.find == "g"),
     Data("data", "Gauges: wire, xx, sheet", "GAGE.DAT", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
