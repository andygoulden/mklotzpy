"""
Circular Error Probable: the radius of the circle within which half of all shots, or half of all holes drilled on a milling machine with small random errors in both axes, will fall. You can ask
for other probabilities too, such as 0.9.

Give the average (mean) and spread (standard deviation, sigma) of the error along each axis. *Rho* is the correlation between the two errors; leave it at 0 if they are independent.

### How it works

The chance of landing within a given radius of the target is found by adding up the two-dimensional normal distribution inside the circle, and the radius is adjusted until it matches the
probability you asked for.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def axes(v):
    """Spread along, and direction of, the two independent axes of the error ellipse."""
    a, b, c = v.s1 ** 2, v.s2 ** 2, v.rho * v.s1 * v.s2
    t = math.hypot(a - b, 2 * c)
    big = (a + b + t) / 2
    return math.sqrt(big), math.sqrt(a * b - c * c) / math.sqrt(big), .5 * math.atan2(2 * c, a - b) if t else 0.0


def inside(r, m1, m2, s1, s2, n=400):
    """Chance of falling within r of the target, for independent errors."""
    lo, hi = max(-r, m1 - 9 * s1), min(r, m1 + 9 * s1)
    if lo >= hi:
        return 0.0
    a, b = math.asin(lo / r), math.asin(hi / r)
    phi = lambda z: math.erf(z / math.sqrt(2))
    tot = 0.0
    for i in range(n + 1):
        t = a + (b - a) * i / n
        x, h = r * math.sin(t), r * math.cos(t)
        f = math.exp(-.5 * ((x - m1) / s1) ** 2) * h * (phi((h - m2) / s2) - phi((-h - m2) / s2)) / 2
        tot += f * (1 if i in (0, n) else 4 if i % 2 else 2)
    return tot * (b - a) / n / 3 / (s1 * math.sqrt(TWOPI))


def compute(v, out):
    need(v.s1 > 0 and v.s2 > 0, "Both sigmas must be greater than zero.")
    need(-.9999 <= v.rho <= .9999, "Rho must be between -1 and 1 (but not exactly -1 or 1).")
    need(0 < v.p < .999999, "The probability must be between 0 and 1.")
    s1, s2, t = axes(v)
    m1, m2 = v.m1 * math.cos(t) + v.m2 * math.sin(t), -v.m1 * math.sin(t) + v.m2 * math.cos(t)
    lo, hi = 0.0, math.hypot(m1, m2) + 8 * s1
    for _ in range(60):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if inside(r, m1, m2, s1, s2) < v.p else (lo, r)
    out.r = r
    out.main(f"CEP({fg(v.p)})", r)
    out.rows = [(q, hi2) for q, hi2 in ((q, level(q, m1, m2, s1, s2)) for q in (.25, .5, .75, .9, .95, .99))]
    out.table(["Probability", "Radius"], out.rows, [2, 4], "Other probabilities")


def level(p, m1, m2, s1, s2):
    lo, hi = 0.0, math.hypot(m1, m2) + 8 * s1
    for _ in range(40):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if inside(r, m1, m2, s1, s2, 200) < p else (lo, r)
    return r


def draw(v, out):
    g = Drawing("Error ellipse and CEP circle")
    s1, s2, t = axes(v)
    e = lambda k: [(v.m1 + k * (s1 * math.cos(u) * math.cos(t) - s2 * math.sin(u) * math.sin(t)),
                    v.m2 + k * (s1 * math.cos(u) * math.sin(t) + s2 * math.sin(u) * math.cos(t))) for u in (TWOPI * i / 90 for i in range(90))]
    g.poly(e(2), "#eef2f6", SOFT, 1)
    g.poly(e(1), PART, INK, 1.2)
    g.circle(0, 0, out.r, "", TOOLINK, 2.4)
    L = max(out.r, 2 * s1 + math.hypot(v.m1, v.m2)) * 1.1
    g.axis(-L, 0, L, 0)
    g.axis(0, -L, 0, L)
    g.cross(0, 0)
    g.leader(out.r * cosd(50), out.r * sind(50), f"CEP {fx(out.r)}", 50, -24, TOOLINK)
    g.caption = "Shaded: one and two sigma ellipses.  Circle: holds the chosen share of results."
    return g


calc = Calculator(
    "Circular error probable",
    "Radius that contains a given share of results with random x and y errors.",
    [Num("m1", "Mean error, axis 1", 0.0), Num("s1", "Sigma, axis 1", 1.0), Num("m2", "Mean error, axis 2", 0.0), Num("s2", "Sigma, axis 2", 1.0),
     Num("rho", "Correlation (rho)", 0.0), Num("p", "CEP probability", 0.5)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
