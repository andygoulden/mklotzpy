"""Helpers shared by small families of shop calculators: bar cutting, dividing heads, materials."""
import math

from .drawing import Drawing, PART, PART2, TOOL, TOOLINK, HOLE, INK, SOFT, SERIES
from .util import CalcError, atof, cosd, data_lines, data_rows, fg, fx, need, sind


# ---- cutting bars -------------------------------------------------------------
def read_pieces(rows):
    """[(count, size)] sorted by decreasing size."""
    out = []
    for r in rows:
        need(len(r) >= 2, "Each piece needs a count and a length: " + ", ".join(r))
        n, s = int(atof(r[0])), atof(r[1])
        need(s > 0 and n >= 0, "Piece lengths must be greater than zero.")
        if n:
            out.append((n, s))
    need(out, "Enter at least one piece to cut.")
    return sorted(out, key=lambda p: -p[1])


def draw_bars(bars, sizes, title, kerf=0.0):
    """bars = [(label, length, [piece, ...])]; one colour per piece size."""
    g = Drawing(title, equal=False)
    top = max(b[1] for b in bars)
    shown = bars[:18]
    for i, (label, length, cuts) in enumerate(shown):
        y, x = -i * 1.0, 0.0
        g.rect(0, y - 0.36, length, y + 0.36, HOLE, SOFT, 1)
        for c in cuts:
            k = next((j for j, s in enumerate(sizes) if abs(s - c) < 1e-6), 0)
            g.rect(x, y - 0.36, x + c, y + 0.36, SERIES[k] if k < 8 else PART2, "#ffffff", 1.5)
            if c / top > 0.07:
                g.text(x + c / 2, y, fg(c, 4), size=11, color="#ffffff" if k in (0, 5, 6, 7) else INK)
            x += c + kerf
        g.text(0, y, label, dx=-8, anchor="e", size=11, color=SOFT)
        if length - x > 1e-6:
            g.text(length, y, f"{fg(length - x, 3)} left", dx=8, anchor="w", size=11, color=SOFT)
    if len(bars) > len(shown):
        g.caption = f"First {len(shown)} of {len(bars)} bars shown"
    return g


# ---- dividing heads --------------------------------------------------------------
def read_head(text):
    """(worm ratio, holes in rapid index plate or -1, [hole circles], [gears])."""
    vals = [int(atof(r[0])) for r in data_rows(text)]
    need(len(vals) >= 3, "The data needs the worm ratio, rapid-index holes (or -1), then the hole circles.")
    ratio, rapid, rest = vals[0], vals[1], vals[2:]
    need(ratio > 0, "The worm ratio must be greater than zero.")
    gears = []
    if -1 in rest:
        i = rest.index(-1)
        rest, gears = rest[:i], rest[i + 1:]
    return ratio, rapid, sorted(h for h in rest if h > 0), sorted(x for x in gears if x > 0)


def crank(ratio, n):
    """Full turns, and the remaining fraction (num, den) in lowest terms."""
    need(n >= 1, "The number of divisions must be at least 1.")
    full, rem = divmod(ratio, n)
    g = math.gcd(rem, n) if rem else n
    return full, rem // g, n // g


def draw_plate(holes, step, full, title="Dividing head hole plate"):
    g = Drawing(title)
    g.circle(0, 0, 1.18, PART)
    g.circle(0, 0, 0.12, HOLE)
    end = 90 - 360 * step / holes
    if step:
        g.sector(0, 0, 1.12, 90, end, TOOL, "", 0, inner=0.2)
    for i in range(holes):
        a = 90 - 360 * i / holes
        on = i in (0, step)
        g.circle(cosd(a), sind(a), min(0.05, 2.0 / holes), TOOLINK if on else HOLE, INK, 1)
    g.line(0, 0, cosd(end), sind(end), TOOLINK, 3)
    g.line(0, 0, 0, 1, SOFT, 2, (6, 4))
    g.text(0, 1.18, "start", dy=-10, size=11, color=SOFT)
    g.caption = f"{full} full turn{'s' if full != 1 else ''}, then {step} spaces on the {holes}-hole circle"
    return g


# ---- material tables:  name <tab> number <tab> number -------------------------------
def read_named(text, columns=1, stop=None):
    """[(name, v1, v2...)] from tab-separated lines (several tabs count as one)."""
    out = []
    for l in data_lines(text):
        if stop and stop in l:
            break
        f = [x.strip() for x in l.split("\t") if x.strip()]
        if len(f) < columns + 1:                 # tolerate spaces instead of tabs
            f = l.rsplit(None, columns)
        if len(f) >= columns + 1:
            out.append((f[0],) + tuple(atof(x) for x in f[1:columns + 1]))
    if not out:
        raise CalcError("No usable entries were found in the data.")
    return out


def names(rows):
    """Choice options for rows returned by read_named()."""
    return [(str(i), r[0]) for i, r in enumerate(rows)]
