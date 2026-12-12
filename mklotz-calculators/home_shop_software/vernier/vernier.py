"""
Divide a circle into many parts with two drilled plates and a pin. One plate is fixed, and the other turns on the same centre with the work. Because
the plates have different numbers of holes, lining up different pairs of holes gives many more positions than there are holes: 360 divisions need a
36-hole plate and a 40-hole plate.

The table says which pair to pin for each division. Holes in one plate are lettered (A-Z, then a-z, then A' and so on) and those in the
other are numbered. Start with A and 1 aligned. Change *Show division* to see any position on the drawing.

### How it works

The plates have `n1` and `n2` holes with `1/n1 - 1/n2 = 1/N`, as nearly as whole numbers allow, so that every one of the `N` divisions can be reached. Of
all such pairs, the one with the fewest holes is chosen. Not every hole in the lettered plate is actually used, so the number you need to drill is
also given.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def letter(i):
    s = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    return s[i % 52] + "'" * (i // 52)


def compute(v, out):
    n = v.n
    need(2 <= n <= 5000, "Use between 2 and 5000 divisions.")
    best = None
    for n1 in range(2, n):
        n2 = n * n1 // (n - n1)
        if n2 <= 1 or n1 == n2 or math.lcm(n1, n2) % n:
            continue
        if best is None or n1 + n2 <= sum(best):
            best = (n1, n2)
    f, m = [], n
    for p in range(2, n + 1):
        while m % p == 0:
            f.append(p)
            m //= p
        if m == 1:
            break
    out.value("Factors", f"{n} = " + " · ".join(f"{p}^{f.count(p)}" if f.count(p) > 1 else str(p) for p in sorted(set(f))))
    out.pair = None
    if not best:
        out.warn("No pair of plates gives this number of divisions. Use a single plate.")
        return
    n1, n2 = sorted(best)
    out.main("Holes in lettered plate", n1)
    out.main("Holes in numbered plate", n2)
    L = math.lcm(n1, n2)
    used1, used2, rows, pair = set(), set(), [], {}
    where = {}
    for i1 in range(n1 - 1, -1, -1):
        where[i1 * (L // n1)] = i1
    per = {}
    for k in range(n + 1):
        ang = k * (L // n)
        hit = min(((where[(i2 * (L // n2) + ang) % L], i2) for i2 in range(n2) if (i2 * (L // n2) + ang) % L in where), default=None)
        used1.add(hit[0])
        used2.add(hit[1])
        pair[k] = hit
        rows.append((k, k * 360 / n, f"{letter(hit[0])}{hit[1] + 1}"))
        if k % 50 == 0:
            v.tick()
    out.value("Holes actually needed, lettered plate", len(used1))
    out.value("Holes actually needed, numbered plate", len(used2))
    if n1 + n2 > n:
        out.warn(f"These plates need {n1 + n2} holes, more than a single plate with {n}. Use a single plate.")
    out.value("Reverse direction", "read the list backwards")
    out.table(["Division", "Angle (deg)", "Holes to align"], rows, [0, 4, 0], "Settings")
    k = max(0, min(n, v.show))
    out.pair, out.ns, out.used1 = pair[k], (n1, n2, k), used1


def draw(v, out):
    if not out.pair:
        return None
    n1, n2, k = out.ns
    i1, i2 = out.pair
    g = Drawing(f"Division {k}: pin {letter(i1)} to {i2 + 1}")
    g.circle(0, 0, 1.32, PART2)
    g.circle(0, 0, 1.0, PART)
    g.circle(0, 0, .12, HOLE)
    rh = min(.055, 2.0 / max(n1, n2))
    ang = 360 * k / v.n
    for n, r, off, lab in ((n1, 1.16, 0, letter), (n2, .84, ang, lambda i: str(i + 1))):
        for i in range(n):
            a = 90 - 360 / n * i - off
            hit = i == (i1 if n is n1 and r > 1 else i2)
            g.circle(r * cosd(a), r * sind(a), rh * (1.5 if hit else 1), TOOLINK if hit else HOLE if r < 1 or i in out.used1 else "", TOOLINK if hit else INK, 1)
            if n <= 45:
                q = r + (.10 if r > 1 else -.12)
                g.text(q * cosd(a), q * sind(a), lab(i), size=10, color=TOOLINK if hit else SOFT, bold=hit)
    a = 90 - 360 / n1 * i1
    g.line(.7 * cosd(a), .7 * sind(a), 1.28 * cosd(a), 1.28 * sind(a), TOOLINK, 2)
    g.caption = "Outer ring = lettered plate (fixed).  Inner ring = numbered plate, turned with the work."
    return g


calc = Calculator(
    "Two-plate angular vernier",
    "Divide a circle with two drilled plates and a pin.",
    [Int("n", "Number of divisions required", 360), Int("show", "Show division", 1, help="Changes only the drawing")],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
