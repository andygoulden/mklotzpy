"""
Old gears usually have a 14.5° pressure angle and newer ones 20°, and the two do not run together. To
tell which you have, measure across several teeth with a vernier caliper and compare with the two
figures given here.

### How it works

The span over `k` teeth of a gear with `N` teeth, pitch radius `R` and pressure angle `a` is

`R cos a ( t/R + 2π(k-1)/N + 2(tan a - a) )`,  where `t` is the tooth thickness on the pitch circle.

The difference can be small, so measure carefully. A worn gear, or one cut with plenty of backlash, will
measure slightly less than the figures here.

### Correction to the original

A slip in the original's table (53 for 63) made it use six teeth instead of five for 14.5° gears
of 53 to 62 teeth.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.gears import involute
LIMITS = {14.5: ((18, 2), (37, 3), (50, 4), (62, 5), (75, 6), (87, 7), (100, 8), (110, 9)),
          20.0: ((18, 2), (27, 3), (36, 4), (45, 5), (54, 6), (63, 7), (72, 8), (81, 9))}


def span(n, dp, pa, k):
    r, a = n / dp / 2, pa * RPD
    return r * math.cos(a) * (0.5 * PI / dp / r + TWOPI * (k - 1) / n + 2 * (math.tan(a) - a))


def compute(v, out):
    need(v.n >= 12 and v.dp > 0, "The gear needs at least 12 teeth and a pitch greater than zero.")
    out.spans = []
    for pa, lim in LIMITS.items():
        k = next((k for top, k in lim if v.n <= top), None)
        if k is None:
            out.text(f"There are too many teeth for the {fg(pa)}° table (maximum {lim[-1][0]}).")
            continue
        m = span(v.n, v.dp, pa, k)
        out.main(f"{fg(pa)}° pressure angle: span over {k} teeth", f"{fx(m)} in = {fx(m * MPI, 3)} mm")
        out.spans.append((pa, k, m))
    need(out.spans, "This gear has too many teeth for either table.")


def draw(v, out):
    res = []
    for pa, k, m in out.spans:
        g = Drawing(f"{fg(pa)}°: caliper over {k} teeth")
        r = v.n / v.dp / 2
        rb, ra, rr = r * cosd(pa), r + 1 / v.dp, r - 1.2 / v.dp
        half = min(170, 180 / v.n * (k + 5))
        pts = involute(v.n, v.dp, pa, 0, 0, 90 if k % 2 else 90 + 180 / v.n)
        if half < 120:                                             # show only the teeth near the caliper
            low = max(range(len(pts)), key=lambda i: abs(atan2d(*pts[i])))
            pts = [p for p in pts[low:] + pts[:low] if abs(atan2d(*p)) < half]
            pts += [(s * rr * .75 * sind(half), rr * .75 * cosd(half)) for s in ((1, -1) if pts[-1][0] > 0 else (-1, 1))]
        g.poly(pts)
        top, t = ra + 1.2 / v.dp, .7 / v.dp
        for s in (1, -1):
            g.rect(s * m / 2, rb - .9 / v.dp, s * (m / 2 + t), top, TOOL, TOOLINK)
        g.line(-m / 2, rb, m / 2, rb, TOOLINK, 1, DASH)
        g.dim(-m / 2, top, m / 2, top, f"{fx(m)} in", 12)
        g.caption = "The jaws touch the teeth where the dashed line meets them"
        res.append(g)
    return res


calc = Calculator(
    "Gear pressure angle by measurement",
    "Tell 14.5° gears from 20° gears with a caliper across several teeth.",
    [Int("n", "Number of teeth on gear", 30), Num("dp", "Diametral pitch of gear", 6.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
