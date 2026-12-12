"""
Choose lathe change gears to cut a thread that is not on the chart, or to get a particular feed, from
the gears you actually own.

The data block holds, in this order: the largest number of gear pairs to try, the pitch of your
leadscrew in threads per inch (several values if a quick-change box gives you a choice), a line with
`-1`, and then the tooth counts of your change gears.

### How it works

The train must make the leadscrew turn `leadscrew tpi / wanted tpi` times per spindle turn. Every set
of drivers and driven gears is tried and those inside the tolerance are listed, best first. In a pair
such as `20:50` the first gear is the driver. Pairs can be rearranged to suit your banjo, since
`20:50 35:80` and `35:50 20:80` give the same ratio. The original listed such rearrangements
separately and could miss some trains; this version lists each distinct set once.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import trains, pair_text, draw_train


def read(text):
    vals = [atof(r[0]) for r in data_rows(text)]
    need(len(vals) > 3 and any(x < 0 for x in vals[1:]), "The data needs: number of pairs, leadscrew pitch(es), -1, then the gears.")
    cut = next(i for i, x in enumerate(vals) if i and x < 0)
    return max(1, min(9, int(vals[0]))), sorted(vals[1:cut]), sorted(int(x) for x in vals[cut + 1:])


def compute(v, out):
    maxpair, screws, gears = read(v.data)
    need(screws and len(gears) > 1, "Enter at least one leadscrew pitch and two gears.")
    tpi = 25.4 / v.pmm if v.units == "m" else v.tpi
    out.value("Thread to cut", tpi, "tpi", 3)
    out.value("", 25.4 / tpi, "mm pitch", 4)
    out.best = None
    for s in screws:
        ratio = s / tpi
        out.heading(f"Effective leadscrew pitch {fg(s)} tpi")
        how = "slower than" if ratio < 1 else "faster than" if ratio > 1 else "at the same rate as"
        out.value("Required ratio (leadscrew/spindle)", ratio, places=6)
        out.text(f"The leadscrew turns {how} the spindle.")
        for n in range(1, maxpair + 1):
            found = trains(gears, ratio, v.acc / 100, n, v.tick)
            if not found:
                out.text(f"No solutions with {n} gear pair{'s' * (n > 1)}.")
                continue
            if out.best is None or found[0][0] < out.best[0] - 1e-12:
                out.best = found[0]
            rows = [(pair_text(a, b), r, f"{100 * (r / ratio - 1):+.2E}", s / r) for _, a, b, r in found[:200]]
            more = f" (best 200 of {len(found)})" if len(found) > 200 else ""
            out.table(["Driver:driven", "Ratio", "Error %", "Thread tpi"], rows, [0, 6, 0, 4],
                      f"Solutions with {n} gear pair{'s' * (n > 1)}{more}")
    if not out.best:
        out.warn("No solution found. Allow a larger error or more gear pairs.")


def draw(v, out):
    return draw_train(out.best[1], out.best[2], "Best gear train found") if out.best else None


calc = Calculator(
    "Change gears for threading",
    "Find change-gear trains that cut a wanted thread pitch from your own set of gears.",
    [Choice("units", "Thread to cut", [("i", "Imperial"), ("m", "Metric")]),
     Num("tpi", "Thread pitch to cut", 21.0, "tpi", show=lambda v: v.units == "i"),
     Num("pmm", "Thread pitch to cut", 1.0, "mm", show=lambda v: v.units == "m"),
     Num("acc", "Allowable thread pitch error", 0.01, "%"),
     Data("data", "Lathe data: max pairs, leadscrew tpi, -1, gears", "CHANGE.DAT")],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
