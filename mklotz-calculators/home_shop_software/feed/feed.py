"""
Spindle speed, number of teeth, chip load and feed rate are tied together. Fill in any three and leave
the one you want to find blank.

### How it works

`feed (in/min) = rpm × teeth × chip load`. Enter the feed either per minute or per revolution. If the
speed is the unknown, the feed must be per minute.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    s, n, c, f = v.speed or None, v.edges or None, v.load or None, v.ipm or None
    if f is None and v.ipr:
        if s:
            f = v.ipr * s
        elif n and not c:
            c = v.ipr / n
        elif c and not n:
            n = v.ipr / c
    if f is not None and v.ipr and s and abs(f - v.ipr * s) > 1e-6 * f:
        raise CalcError("The two feed rates disagree - enter only one of them.")
    known = sum(x is not None for x in (s, n, c, f))
    need(known >= 3, "Enter three items. Leave only the unknown one blank.\n"
                     "(To find the speed, the feed must be in inches per minute.)")
    if known == 4:
        need(abs(s * n * c - f) < 1e-6 * f, "All four items are filled in and they disagree - leave one blank.")
    if f is None: f = s * n * c
    elif c is None: c = f / (s * n)
    elif n is None: n = f / (s * c)
    elif s is None: s = f / (n * c)
    out.value("Speed", s, "rpm", 0, v.speed is None)
    out.value("Cutting edges", n, "", 2 if abs(n - round(n)) > 1e-6 else 0, v.edges is None)
    out.value("Chip load", c, "in/edge", 4, v.load is None)
    out.value("Feed", f, "in/min", 4, v.ipm is None)
    out.value("", f / s, "in/rev", 4)
    out.n, out.f, out.s, out.c = n, f, s, c


def draw(v, out):
    g = Drawing("Milling cutter and feed")
    n = max(1, min(24, round(out.n)))
    R, pts = 1.0, []
    for i in range(n):
        a = 360 / n * i
        pts += [(R * cosd(a), R * sind(a)), (.72 * R * cosd(a - 5), .72 * R * sind(a - 5)),
                (.78 * R * cosd(a - .6 * 360 / n), .78 * R * sind(a - .6 * 360 / n))]
    g.rect(-.3, -2.2, 4.2, -.55)
    g.rect(-2.8, -2.2, 0, -1.0)
    if n > 1:
        g.poly(pts[::-1], TOOL, TOOLINK)
    else:
        g.circle(0, 0, R, TOOL, TOOLINK)
    g.circle(0, 0, .2, HOLE)
    g.arc(0, 0, 1.2, 150, 60, TOOLINK, 1.6, arrow="last")
    g.text(0, 1.2, f"{out.s:.0f} rpm,  {fg(out.n, 4)} teeth", dy=-16, color=TOOLINK)
    g.line(4.0, -1.4, 2.4, -1.4, DIM, 2, arrow="last")
    g.text(3.2, -1.4, f"feed {fg(out.f, 5)} in/min", dy=-12, color=DIM)
    g.leader(.75, -.66, f"chip {fx(out.c)} in", 90, -50)
    return g


calc = Calculator(
    "Milling feed rate",
    "Find speed, teeth, chip load or feed from the other three.",
    [Num("speed", "Speed", 500.0, "rpm", optional=True), Num("edges", "Number of cutting edges", 4.0, "teeth", optional=True),
     Num("load", "Chip load", 0.002, "in/edge", optional=True), Num("ipm", "Feed", None, "in/min", optional=True),
     Num("ipr", "or Feed", None, "in/rev", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
