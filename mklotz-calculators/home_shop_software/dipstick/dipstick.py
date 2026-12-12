"""
How much is left in the tank? Enter the wetted length of a dipstick that stands vertically on the
bottom of the tank and get the percentage remaining, plus a table for marking the stick in equal
steps of volume. Nine tank shapes are covered.

### How it works

Each shape has a formula for the volume below a given liquid level, and the table is made by solving
that formula backwards for the level. Lying-down tanks use the area of a circular segment,
`(R² θ - (R - h) c) / 2`, where `c` is the width of the liquid surface. Dished ends are added up in thin slices.
Only the *fraction* matters, so any consistent units will do.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


SHAPES = [("a", "Horizontal cylinder"), ("b", "Sphere"), ("c", "Horizontal elliptical tank"), ("d", "Vertical cartouche"),
          ("e", "Horizontal cartouche"), ("f", "Bucket (cone frustum)"), ("g", "Barrel (curved sides)"),
          ("h", "Horizontal cylinder, hemispherical ends"), ("i", "Horizontal cylinder, dished ends")]
on = lambda keys: (lambda v: v.shape in keys)


def seg(r, h):
    """Area of a circle of radius r below height h."""
    h = min(max(h, 0.0), 2 * r)
    t = 2 * acs((r - h) / r)
    return 0.5 * r * r * (t - math.sin(t))


def dish(h, r, c):
    """Wetted volume of one dished end (spherical cap of height c on a circle of radius r)."""
    R, n, total = (r * r + c * c) / (2 * c), 400, 0.0
    for i in range(n):
        x = (i + 0.5) / n * c
        rp = math.sqrt(max(0.0, R * R - (R - c + x) ** 2))
        if rp > abs(r - h) or h > r:
            total += seg(rp, h - (r - rp)) if rp else 0.0
    return total * c / n


def tank(v):
    """(height, full volume or None, volume-or-area function)."""
    s = v.shape
    if s == "a":
        return v.dia, None, lambda h: seg(v.dia / 2, h)
    if s == "b":
        r = v.dia / 2
        return v.dia, 4 / 3 * PI * r ** 3, lambda h: PI * h * h * (r - h / 3)
    if s == "c":
        return v.ht, None, lambda h: seg(v.ht / 2, h) * v.wd / v.ht
    if s == "d":
        need(v.ht >= v.wd, "A vertical cartouche must be taller than it is wide.")
        r, l = v.wd / 2, v.ht - v.wd
        return v.ht, None, lambda h: (seg(r, h) if h <= r else PI * r * r / 2 + v.wd * (h - r) if h <= r + l
                                      else seg(r, h - l) + l * v.wd)
    if s == "e":
        need(v.wd >= v.ht, "A horizontal cartouche must be wider than it is tall.")
        return v.ht, None, lambda h: seg(v.ht / 2, h) + h * (v.wd - v.ht)
    if s == "f":
        rs, rb = v.ds / 2, v.db / 2
        def f(h):
            r = rs + (rb - rs) * h / v.ht
            return PI * h * (rs * rs + rs * r + r * r) / 3
        return v.ht, f(v.ht), f
    if s == "g":
        rs, rb, H = v.ds / 2, v.db / 2, v.ht
        f = lambda h: PI * (rb * rb * h + (rs * rs - rb * rb) * (H * H * h - 2 * H * h * h + 4 * h ** 3 / 3) / (H * H))
        return H, f(H), f
    if s == "h":
        need(v.len >= v.dia, "The overall length must be at least the diameter.")
        r = v.dia / 2
        f = lambda h: seg(r, h) * (v.len - v.dia) + PI * h * h * (r - h / 3)
        return v.dia, f(v.dia), f
    r, c = v.dia / 2, (v.len - v.cyl) / 2
    need(c > 0, "The overall length must be more than the cylindrical length.")
    need(c <= r, "The ends bulge by more than a hemisphere - check the lengths.")
    f = lambda h: seg(r, h) * v.cyl + 2 * dish(h, r, c)
    return v.dia, PI * r * r * v.cyl + PI * c * (3 * r * r + c * c) / 3, f


def size(v):
    return v.dia if v.shape in "abhi" else v.ht


def compute(v, out):
    need(min(v.dia, v.wd, v.ht, v.db, v.ds, v.len, v.cyl) > 0, "Dimensions must be greater than zero.")
    H, vol, f = tank(v)
    need(0 <= v.h <= H * (1 + 1e-9), f"The wetted length must be between 0 and the tank height ({fg(H)}).")
    need(0 < v.inc <= 100, "The percentage step must be between 0 and 100.")
    full = f(H)
    out.main("Tank is filled to", 100 * f(v.h) / full, "% of capacity", 2)
    if vol:
        out.value("Total volume of tank", vol, "cubic units", 3)
        out.value("Volume remaining", f(v.h), "cubic units", 3)
    rows = []
    for p in frange(v.inc, 100, v.inc) + ([100.0] if abs(100 / v.inc - round(100 / v.inc)) > 1e-9 else []):
        a, b = 0.0, H
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if f(m) / full < p / 100 else (a, m)
        rows.append((p, (a + b) / 2))
    out.table(["Volume %", "Wetted length"], rows, [2, 2], "Dipstick calibration")
    out.H, out.rows = H, rows


def draw(v, out):
    g = Drawing(dict(SHAPES)[v.shape])
    s, H = v.shape, out.H
    def half(y):
        """Half width of the tank outline at height y."""
        if s in "ab": return math.sqrt(max(0, (H / 2) ** 2 - (y - H / 2) ** 2))
        if s == "c": return v.wd / H * math.sqrt(max(0, (H / 2) ** 2 - (y - H / 2) ** 2))
        if s == "d":
            r = v.wd / 2
            d = r - y if y < r else y - (H - r) if y > H - r else 0
            return math.sqrt(max(0, r * r - d * d))
        if s == "e": return (v.wd - H) / 2 + math.sqrt(max(0, (H / 2) ** 2 - (y - H / 2) ** 2))
        if s == "f": return (v.ds + (v.db - v.ds) * y / H) / 2
        if s == "g":
            rb, rs = v.db / 2, v.ds / 2
            return math.sqrt(max(0, rb * rb + (rs * rs - rb * rb) * ((H - 2 * y) / H) ** 2))
        if s == "h": return (v.len - v.dia) / 2 + math.sqrt(max(0, (H / 2) ** 2 - (y - H / 2) ** 2))
        r, c = v.dia / 2, (v.len - v.cyl) / 2
        R = (r * r + c * c) / (2 * c)
        return v.cyl / 2 + math.sqrt(max(0, R * R - (y - r) ** 2)) - (R - c)
    def shape(top, **k):
        ys = [top * (1 - math.cos(PI * i / 48)) / 2 for i in range(49)]
        g.poly([(half(y), y) for y in ys] + [(-half(y), y) for y in reversed(ys)], **k)
    shape(H, fill=HOLE)
    if v.h > 0:
        shape(v.h, fill=WATER, color="", width=0)
    shape(H, fill="")
    x = 0
    g.line(x, 0, x, H * 1.12, TOOLINK, 3)
    for p, y in out.rows[:-1]:
        g.line(x, y, x + 0.03 * H, y, TOOLINK, 1)
        if len(out.rows) <= 12:
            g.text(x + 0.03 * H, y, f"{fg(p)}%", dx=4, anchor="w", size=10, color=TOOLINK)
    w = half(v.h)
    g.dim(-w * .5, 0, -w * .5, v.h, f"{fx(v.h, 2)}")
    e = max(half(y * H / 40) for y in range(41))
    g.dim(e, 0, e, H, f"{fg(H)}", -16)
    return g


calc = Calculator(
    "Tank contents from a dipstick",
    "Percentage remaining and dipstick calibration for nine shapes of tank.",
    [Choice("shape", "Tank shape", SHAPES),
     Num("dia", "Tank diameter", lambda v: 100.0 if v.shape == "i" else 10.0, show=on("abhi")),
     Num("len", "Overall tank length", lambda v: 1000.0 if v.shape == "i" else 20.0, show=on("hi")),
     Num("cyl", "Length of cylindrical portion", 960.0, show=on("i")),
     Num("wd", "Tank horizontal dimension", lambda v: 4.0 if v.shape == "d" else 10.0, show=on("cde")),
     Num("db", "Diameter at big end / middle", lambda v: 8.0 if v.shape == "g" else 4.0, show=on("fg")),
     Num("ds", "Diameter at small end(s)", lambda v: 6.0 if v.shape == "g" else 3.0, show=on("fg")),
     Num("ht", "Tank height", lambda v: {"c": 7.0, "d": 10.0, "e": 4.0, "g": 5.0}.get(v.shape, 6.0), show=on("cdefg")),
     Num("h", "Wetted dipstick length", lambda v: size(v) / 3), Num("inc", "Volume step for the table", 10.0, "%")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
