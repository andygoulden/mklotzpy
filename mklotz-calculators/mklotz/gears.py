"""Gear-train searching and drawing shared by the gear calculators."""
import math
from bisect import bisect_left, bisect_right
from itertools import combinations, combinations_with_replacement

from .drawing import Drawing, PART, PART2, SOFT, INK
from .util import need


def trains(gears, ratio, tol, pairs, tick=lambda: None, limit=5000, repeat=False):
    """All trains of `pairs` gear pairs drawn from `gears` whose ratio
    (product of drivers / product of driven) is within `tol` (a fraction) of `ratio`.

    With repeat=True any tooth count may be used more than once.
    Returns [(abs_error, drivers, driven, actual_ratio)] sorted by error.
    """
    gears = sorted(gears)
    if ratio <= 0 or not gears or (2 * pairs > len(gears) and not repeat):
        return []
    combos = {}
    pick = combinations_with_replacement if repeat else combinations
    for n, idx in enumerate(pick(range(len(gears)), pairs)):
        if n % 5000 == 0:
            tick()
        teeth = tuple(gears[i] for i in idx)
        if teeth not in combos:
            combos[teeth] = math.prod(teeth)
    table = sorted((p, t) for t, p in combos.items())
    prods = [p for p, _ in table]
    found = []
    for n, (p, drv) in enumerate(table):
        if n % 500 == 0:
            tick()
        lo, hi = p / ratio / (1 + tol) * (1 - 1e-12), p / ratio / max(1e-12, 1 - tol) * (1 + 1e-12)
        for q in range(bisect_left(prods, lo), bisect_right(prods, hi)):
            dvn = table[q][1]
            if set(drv) & set(dvn):          # a shared tooth count cancels out: same as a shorter train
                continue
            r = p / prods[q]
            found.append((abs(r / ratio - 1), drv, dvn, r))
        if len(found) > 20 * limit:
            break
    found.sort(key=lambda s: (round(s[0], 12), s[1], s[2]))
    return found[:limit]


def pair_text(drivers, driven):
    """'20:50 - 35:80' with drivers first."""
    return "  ".join(f"{a}:{b}" for a, b in zip(drivers, driven))


def draw_train(drivers, driven, title="", first="spindle", last="leadscrew"):
    """Side-on schematic: pitch circles in mesh, compound gears sharing a shaft."""
    g = Drawing(title)
    x = 0.0
    n = len(drivers)
    for i, (a, b) in enumerate(zip(drivers, driven)):
        ra, rb = a / 2, b / 2
        x2 = x + ra + rb
        for cx, r, t, fill in ((x, ra, a, PART), (x2, rb, b, PART2)):
            g.circle(cx, 0, r, fill)
            g.circle(cx, 0, max(1.5, r * 0.08), "#ffffff")
        g.text(x, ra, f"{a}T", dy=-9, size=12, bold=True)
        g.text(x2, -rb, f"{b}T", dy=10, size=12, bold=True)
        if i == 0:
            g.text(x, -ra, first + "\n(driver)", dy=18, size=11, color=SOFT)
        if i == n - 1:
            g.text(x2, rb, last + "\n(driven)", dy=-18, size=11, color=SOFT)
        x = x2
    g.axis(-drivers[0] / 2 - 5, 0, x + driven[-1] / 2 + 5, 0)
    return g


def tooth_outline(n, rp, ra, rr, cx=0.0, cy=0.0, phase=0.0):
    """Simplified gear outline (straight flanks) for illustration."""
    pts = []
    p = 360 / n
    for i in range(n):
        a = phase + i * p
        for da, r in ((-0.27, rr), (-0.25, rp), (-0.12, ra), (0.12, ra), (0.25, rp), (0.27, rr)):
            t = math.radians(a + da * p)
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


def involute(n, dp, pa, cx=0.0, cy=0.0, centre=90.0, add=1.0, ded=1.2, tooth=0.5, steps=6):
    """Outline of an involute spur gear with a tooth centred at angle `centre` (degrees)."""
    rp, rb = n / dp / 2, n / dp / 2 * math.cos(math.radians(pa))
    ra, rr = rp + add / dp, max(rp - ded / dp, 0.05 * rp)
    inv = lambda r: math.tan(a := math.acos(min(1.0, rb / r))) - a
    half = lambda r: max(0.0, tooth * math.pi / dp / (2 * rp) + inv(rp) - inv(max(r, rb)))
    start = max(rb, rr)
    rs = [start + (ra - start) * i / steps for i in range(steps + 1)]
    if rr < rb:
        rs.insert(0, rr)
    side = [(half(r), r) for r in rs]
    pts = []
    for i in range(n):
        t = math.radians(centre - 360 / n * i)
        for a, r in [(h, r) for h, r in side] + [(-h, r) for h, r in reversed(side)]:
            pts.append((cx + r * math.cos(t + a), cy + r * math.sin(t + a)))
    return pts


def search(v, out, ratio, tol, gears, pairs, repeat):
    """Report every train of 1..pairs pairs within tol %, best first. Sets out.best."""
    need(ratio > 0, "The ratio must be greater than zero.")
    need(tol >= 0, "The allowable error cannot be negative.")
    need(1 <= pairs <= 4, "Use between 1 and 4 pairs of gears.")
    out.best, rows, total = None, [], 0
    for n in range(1, pairs + 1):
        found = trains(gears, ratio, tol / 100, n, v.tick, repeat=repeat)
        total += len(found)
        rows.append((n, found))
        if found and (out.best is None or found[0][0] < out.best[0] - 1e-12):
            out.best = found[0]
    out.value("Solutions found", total)
    if not total:
        out.warn("Nothing is close enough. Allow a larger error, more pairs or a wider choice of gears.")
        return
    out.main("Best gears (driver : driven)", pair_text(out.best[1], out.best[2]))
    out.value("Ratio they give", out.best[3], places=6)
    out.value("Error", 100 * (out.best[3] / ratio - 1), "%", 6)
    for n, found in rows:
        if found:
            more = f", best 200 of {len(found)}" if len(found) > 200 else ""
            out.table(["Gears", "Ratio", "Error %"], [(pair_text(a, b), r, f"{100 * (r / ratio - 1):+.6f}") for _, a, b, r in found[:200]],
                      [0, 6, 0], f"{n} pair{'s' if n > 1 else ''} of gears{more}")