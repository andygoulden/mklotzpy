"""
The drill chart, made interactive. It can:

* find the nearest drill to a hole size
* find the size of a drill from its number, letter, fraction or metric name
* choose a tapping drill for any tap and any percentage of thread
* choose the drill for thread-*forming* (roll) taps
* plan a sequence of drills for opening up a large hole in steps

Edit the data block so that it lists only the drills you own. Each line is `name <tab> size in inches`.

### How it works

Tapping drill = `D - K × (%/100) / tpi`. `K` is 1.299 for the American National form (and the sharp
crested threads that most taps cut) or 1.083 for the Unified and ISO forms. Most published charts match
1.299 at 75%. For forming taps it is `D - 0.0068 × % / tpi`. In step drilling, each drill removes about the
same share of the hole's area.

| Material | Suggested % of thread |
|---|---|
| Mild and untreated steel | 60 - 65 |
| High carbon or stainless steel | 50 |
| High speed steel | 55 |
| Free-cutting stainless | 60 |
| Cast iron | 70 - 75 |
| Wrought aluminium | 65 |
| Cast aluminium | 75 |
| Copper | 60 |
| Free-cutting brass | 70 |
| Drawn brass | 65 |
| Manganese bronze, Monel | 55 - 60 |
| Nickel silver | 50 - 60 |
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


OPS = [("d", "Find drill from hole size"), ("s", "Find size from drill name"), ("t", "Tapping drill"),
       ("f", "Drill for thread-forming tap"), ("x", "Step drilling plan")]
tap = lambda v: v.op in "tf"
NUMBERED = {"0000": .021, "000": .034, "00": .047}


def drills(v):
    out = []
    for l in data_lines(v.data):
        f = [x.strip() for x in l.split("\t") if x.strip()]
        if len(f) < 2:
            f = l.rsplit(None, 1)
        if len(f) >= 2 and atof(f[1]) > 0:
            out.append((atof(f[1]), f[0]))
    need(out, "No drills were found in the data.")
    return sorted(out)


def is_metric(name):
    return "mm" in name and "=" not in name


def nearest(dr, size, metric=True):
    pool = [i for i, d in enumerate(dr) if metric or not is_metric(d[1])]
    return min(pool or range(len(dr)), key=lambda i: abs(dr[i][0] - size))


def around(out, dr, k, size, pct=None):
    rows = []
    for i in range(max(0, k - 4), min(len(dr), k + 5)):
        r = ["►" if i == k else "", dr[i][1], dr[i][0], f"{dr[i][0] - size:+.4f}"]
        rows.append(r + ([pct(dr[i][0])] if pct else []))
    out.table(["", "Drill", "Size (in)", "Difference"] + (["% thread"] if pct else []), rows, [0, 0, 4, 0, 0], "Nearest drills")
    out.near = [dr[i] for i in range(max(0, k - 3), min(len(dr), k + 4))]


def tap_size(s):
    """'#6', '-6' or a size in inches."""
    t = s.strip()
    if t[:1] in "#-" and len(t) > 1:
        n = t[1:]
        if n in NUMBERED:
            return NUMBERED[n]
        need(n.isdigit(), f"“{s}” is not a tap number.")
        return 0.060 + 0.013 * int(n)
    try:
        return num(t)
    except ValueError:
        raise CalcError("Enter the tap as a size in inches (1/4, 0.25) or a number (#6).") from None


def compute(v, out):
    dr = drills(v)
    out.near, out.td, out.steps = [], None, None
    if v.op == "d":
        k = nearest(dr, v.size)
        out.main("Closest drill", dr[k][1])
        out.value("Its size", f"{fx(dr[k][0])} in = {fx(dr[k][0] * MPI, 3)} mm")
        around(out, dr, k, v.size)
        out.target = v.size
    elif v.op == "s":
        n = v.name.strip().lower()
        need(n, "Enter a drill name.")
        k = next((i for i, d in enumerate(dr) if d[1].lower() == n), None)
        if k is None:
            k = next((i for i, d in enumerate(dr) if n in [p.strip() for p in d[1].lower().replace("=", " or ").split(" or ")]), None)
        if k is None:
            k = next((i for i, d in enumerate(dr) if n in d[1].lower()), None)
        need(k is not None, f"No drill called “{v.name}” is in the data.")
        out.main(f"Drill {dr[k][1]}", f"{fx(dr[k][0])} in = {fx(dr[k][0] * MPI, 3)} mm")
        around(out, dr, k, dr[k][0])
        out.target = dr[k][0]
    elif v.op in "tf":
        metric = v.units == "m"
        td = v.tdm / MPI if metric else tap_size(v.tdi)
        p = MPI / v.pm if metric else v.tpi
        need(td > 0 and p > 0, "The tap diameter and pitch must be greater than zero.")
        out.value("Tap diameter", f"{fx(td)} in = {fx(td * MPI)} mm")
        out.value("Tap pitch", f"{fx(p)} threads/in = {fx(MPI / p)} mm/thread")
        if v.op == "t":
            k0 = (0.75 if v.form == "n" else 0.625) * tand(60)
            size = td - 0.01 * v.dot * k0 / p
            out.value("Thread form constant", k0)
            pct = lambda s: f"{100 * (td - s) * p / k0:.0f}"
        else:
            size = (v.tdm - v.dot * v.pm / 147.06) / MPI if metric else td - 0.0068 * v.dot / p
            pct = None
        need(size > 0, "That percentage of thread is impossible for this tap.")
        k = nearest(dr, size)
        out.main(f"Drill size for {fg(v.dot)}% thread", f"{fx(size)} in = {fx(size * MPI)} mm")
        out.main("Closest drill", f"{dr[k][1]}  ({fx(dr[k][0])} in)")
        around(out, dr, k, size, pct)
        out.td, out.target, out.p = td, size, 1 / p
    else:
        need(0 < v.frac <= 100, "The percentage per step must be between 0 and 100.")
        met = v.metric == "y"
        kf = nearest(dr, v.final, met)
        df = dr[kf][0]
        if abs(df - v.final) > 1e-9:
            out.text(f"The final size is not in the drill list. Using the closest: {dr[kf][1]} ({fx(df)} in).")
        need(0 <= v.pilot < df, "The pilot hole must be smaller than the final hole.")
        full, area, f = df * df, v.pilot ** 2, v.frac / 100
        rows = [("Pilot", v.pilot, f"{100 * area / full:.0f}")] if v.pilot else []
        first = True
        for _ in range(200):
            area = min(full, f * full if first and area < f * full else area + f * full)
            first = False
            k = nearest(dr, math.sqrt(area), met)
            rows.append((dr[k][1], dr[k][0], f"{100 * area / full:.0f}"))
            if k == kf or area >= full:
                break
        out.main("Number of drills after the pilot", len(rows) - bool(v.pilot))
        out.table(["Drill", "Size (in)", "% of material removed"], rows, [0, 4, 0], "Drilling sequence")
        out.steps = rows


def draw(v, out):
    if out.steps:
        g = Drawing("Opening up the hole in steps")
        for i, (n, d, _) in reversed(list(enumerate(out.steps))):
            g.circle(0, 0, d / 2, PART if i % 2 else HOLE)
            g.text(d / 2 * cosd(45), d / 2 * sind(45), "", size=8)
            if len(out.steps) <= 10:
                a = 60 - 120 * i / max(1, len(out.steps) - 1)
                g.leader(d / 2 * cosd(a), d / 2 * sind(a), f"{n}", 90 + 8 * (len(out.steps) - i), -a * 0.9)
        return g
    if out.td:
        g = Drawing("Tapped hole, enlarged")
        R, r, p = out.td / 2, out.target / 2, out.p
        n, W = 6, out.td * 1.1
        for s in (1, -1):
            pts = []
            for i in range(n):
                pts += [(s * r, -i * p), (s * R, -(i + .5) * p)]
            pts += [(s * r, -n * p), (s * W, -n * p), (s * W, 0)]
            g.poly(pts)
        g.axis(0, .5 * p, 0, -(n + .5) * p)
        g.dim(-R, 0, R, 0, f"tap ø {fx(out.td)}", 30)
        g.dim(-r, -n * p, r, -n * p, f"drill ø {fx(out.target)}", -18)
        for s in (1, -1):
            g.line(s * R, 0, s * R, -n * p, TOOLINK, 1, DASH)
        return g
    g = Drawing("Neighbouring drill sizes", equal=False)
    lo = min(min(d[0] for d in out.near), out.target)
    hi = max(max(d[0] for d in out.near), out.target)
    for i, (s, n) in enumerate(out.near):
        g.line(lo, -i, hi, -i, GRID, 1)
        g.dot(s, -i, 6, SERIES[0])
        g.text(lo, -i, n, dx=-12, anchor="e", size=11)
        g.text(s, -i, fx(s), dx=11, dy=-9, anchor="w", size=11, color=SOFT)
    g.line(out.target, .7, out.target, -len(out.near) + .3, TOOLINK, 1.5, DASH)
    g.text(out.target, .7, f"wanted {fx(out.target)}", dy=-8, size=11, color=TOOLINK)
    g.line(lo - (hi - lo) * .02, 0, lo - (hi - lo) * .02, -1, "#ffffff", .1)
    return g


calc = Calculator(
    "Drill and tapping-drill finder",
    "Nearest drill, drill sizes, tapping drills for any % of thread, and step-drilling plans.",
    [Choice("op", "What to find", OPS),
     Num("size", "Hole size", 0.2, "in", show=lambda v: v.op == "d", help="Fractions such as 1-1/2 are fine"),
     Text("name", "Drill name", "F", show=lambda v: v.op == "s", help="e.g. 6, F, 3.10 mm, 3/8, 1-1/4"),
     Choice("units", "Tap", [("i", "Inch"), ("m", "Metric")], show=tap),
     Text("tdi", "Tap diameter", "1/4", "in or #", show=lambda v: tap(v) and v.units == "i", help="Size in inches, or a number such as #6"),
     Num("tpi", "Threads per inch", 20.0, "tpi", show=lambda v: tap(v) and v.units == "i"),
     Num("tdm", "Tap diameter", 6.0, "mm", show=lambda v: tap(v) and v.units == "m"),
     Num("pm", "Pitch of tap", 1.0, "mm", show=lambda v: tap(v) and v.units == "m"),
     Choice("form", "Thread form", [("n", "American National / standard (1.299)"), ("u", "Unified / ISO (1.083)")], show=lambda v: v.op == "t"),
     Num("dot", "Depth of thread wanted", 75.0, "%", show=tap),
     Num("final", "Final hole size", 1.0, "in", show=lambda v: v.op == "x"),
     Num("pilot", "Pilot hole size", 0.25, "in", show=lambda v: v.op == "x"),
     Num("frac", "Material to remove in each step", 20.0, "%", show=lambda v: v.op == "x"),
     Choice("metric", "Include metric drills", [("y", "Yes"), ("n", "No")], show=lambda v: v.op == "x"),
     Data("data", "Drills you own: name <tab> inches", "DRILL.DAT", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
