"""
Turn the cutting-speed question round: for each speed your lathe or mill offers, what range of
diameters does it suit in a given material? The result makes a handy card to pin up by the machine.

The data block lists materials as `name <tab> low <tab> high`, where low and high are the recommended
surface speeds in feet per minute. After the word `SPEEDS` come the machine's speeds in rpm.

### How it works

`diameter (in) = 12 × surface speed (ft/min) / (π × rpm)`. The same diameters apply to the work on a
lathe or to the cutter on a mill.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.shop import read_named, names


def compute(v, out):
    mats = read_named(v.data, 2, "SPEEDS")
    name, lo, hi = mats[int(v.mat)]
    need("SPEEDS" in v.data, "Add the word SPEEDS followed by your machine's speeds.")
    speeds = [atof(l) for l in data_lines(v.data.split("SPEEDS", 1)[1].split("\n", 1)[-1])]
    need(speeds and min(speeds) > 0, "Enter at least one machine speed.")
    out.value("Material", name.title())
    out.value("Recommended surface speed", f"{fg(lo)} - {fg(hi)}", "ft/min")
    c = 12 / PI
    out.rows = [(s, c * lo / s, c * hi / s) for s in sorted(speeds)]
    out.table(["Speed (rpm)", "Min diameter (in)", "Max diameter (in)"], out.rows, [0, 3, 3])


def draw(v, out):
    g = Drawing("Diameter range for each speed", equal=False)
    top = max(r[2] for r in out.rows)
    show = [r for r in out.rows if r[1] <= 8] or out.rows
    top = max(r[2] for r in show)
    for i, (s, a, b) in enumerate(show):
        g.rect(a, -i - .3, b, -i + .3, SERIES[0], "", 0)
        g.text(0, -i, f"{s:.0f} rpm", dx=-8, anchor="e", size=11, color=SOFT)
        g.text(b, -i, f"{fx(a, 2)} - {fx(b, 2)} in", dx=8, anchor="w", size=11)
    g.line(0, .6, 0, -len(show) + .4, SOFT, 1)
    return g


calc = Calculator(
    "Diameter range for machine speeds",
    "Which diameters suit each of your machine's speeds in a given material.",
    [Choice("mat", "Material", lambda v: [(k, n.title()) for k, n in names(read_named(v.data, 2, "SPEEDS"))]),
     Data("data", "Materials (low/high sfpm) and SPEEDS", "DIAM.DAT", height=12)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
