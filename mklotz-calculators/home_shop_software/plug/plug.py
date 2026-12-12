"""
Measure a hole that is bigger than any of your plug gauges by filling it with three of them. The method was devised
by Les Saunders. Enter the range of your gauge set and the size of hole to check, and this lists the sets of
three that fit it.

Three pins of about the same size sit more securely, so *allowable difference* limits how far each may be
from the size that three equal pins would need.

### How it works

The circle that just surrounds three touching circles is the *outer Soddy circle*. Every pair of gauges in range is
tried, and the third that completes the circle is worked out directly. Holes up to 2.155 times the largest gauge can be
measured.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.circles import soddy, soddy_centre, three


def thirds(h, d1, d2):
    """Diameters of the two circles touching d1, d2 and the inside of h."""
    k, k1, k2 = -1 / h, 1 / d1, 1 / d2
    s = k * k1 + k * k2 + k1 * k2
    if s < 0:
        return []
    return [1 / x for x in (k + k1 + k2 + 2 * math.sqrt(s), k + k1 + k2 - 2 * math.sqrt(s)) if x > 1e-12]


def compute(v, out):
    need(0 < v.dmin < v.dmax and v.dd > 0, "Check the range of plug gauges.")
    count = round((v.dmax - v.dmin) / v.dd) + 1
    need(3 <= count <= 5000, "The gauge set must have between 3 and 5000 plugs.")
    size = lambda i: v.dmin + i * v.dd
    big = soddy(size(count - 1), size(count - 2), size(count - 3))
    out.value("Largest hole that can be measured", big, "in")
    need(v.hole <= big, "That hole is too big for three plugs from this set.")
    one = v.hole * math.sqrt(3) / (2 + math.sqrt(3))
    out.value("Size of three equal pins", one, "in")
    lo = max(0, math.ceil((one - v.dif - v.dmin) / v.dd - 1e-9))
    hi = min(count - 1, math.floor((one + v.dif - v.dmin) / v.dd + 1e-9))
    found = set()
    for i in range(lo, hi + 1):
        v.tick()
        for j in range(i + 1, hi + 1):
            for d3 in thirds(v.hole, size(i), size(j)):
                k0 = round((d3 - v.dmin) / v.dd)
                for step in (1, -1):
                    k = k0 if step == 1 else k0 - 1
                    while lo <= k <= hi and abs(soddy(size(i), size(j), size(k)) - v.hole) <= v.tol:
                        if k not in (i, j):
                            found.add(tuple(sorted((i, j, k))))
                        k += step
        need(len(found) < 100000, "Far too many sets fit. Reduce the tolerance or the allowable difference.")
    rows = []
    for t in found:
        d = [size(i) for i in t]
        s = soddy(*d)
        rows.append((*d, s, s - v.hole))
    rows.sort(key=lambda r: (round(abs(r[4]), 9), r))
    out.value("Sets of three found", len(rows))
    out.best = rows[0] if rows else None
    if not rows:
        out.warn("No set fits. Increase the tolerance or the allowable difference.")
        return
    out.main("Best set of plugs", ",  ".join(fx(x) for x in rows[0][:3]))
    out.main("Hole they fit", rows[0][3], "in", 7)
    out.table(["Plug 1", "Plug 2", "Plug 3", "Hole", "Error"], [(*r[:4], f"{r[4]:+.7f}") for r in rows[:200]], [4, 4, 4, 7, 0],
              "Closest first" + (f" (200 of {len(rows)})" if len(rows) > 200 else ""))


def draw(v, out):
    if not out.best:
        return None
    ds, s = out.best[:3], out.best[3]
    g = Drawing("Best set in the hole")
    x, y = soddy_centre(ds, s)
    g.rect(x - .62 * s, y - .6 * s, x + .62 * s, y + .6 * s, PART2)
    g.circle(x, y, s / 2, HOLE)
    for (cx, cy), d in zip(three(*ds), ds):
        g.circle(cx, cy, d / 2, TOOL, TOOLINK)
        g.text(cx, cy, fx(d), size=12)
    g.dim(x - s / 2, y, x + s / 2, y, f"hole {fx(s, 6)}", .6 * 300)
    return g


calc = Calculator(
    "Measure a hole with three plugs",
    "Choose three plug gauges that together fit a larger hole.",
    [Num("dmin", "Smallest plug gauge available", 0.0608, "in"), Num("dmax", "Largest plug gauge available", 0.9998, "in"),
     Num("dd", "Plug-to-plug increment", 0.001, "in"), Num("hole", "Nominal hole diameter to measure", 0.5366, "in"),
     Num("tol", "Allowable tolerance on hole diameter", 0.00001, "in"), Num("dif", "Allowable difference in pin sizes", 0.05, "in")],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
