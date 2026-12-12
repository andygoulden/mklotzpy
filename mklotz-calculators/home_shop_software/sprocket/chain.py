"""
How far apart should two sprockets be for a chain of a given number of links? The chain should be an even number of pitches long if it is to be
joined without a cranked link.

### How it works

With chain length `L` in pitches of `P`, and `N` and `n` teeth on the large and small sprockets:

`C = P/8 ( 2L - N - n + sqrt( (2L - N - n)² - 0.810 (N - n)² ) )`

The result is the theoretical distance. In practice allow a little slack, and make one shaft adjustable.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    a, b = 2 * v.l - v.nl - v.ns, v.nl - v.ns
    need(v.p > 0 and min(v.nl, v.ns) >= 5, "The pitch must be greater than zero and each sprocket needs at least 5 teeth.")
    need(a > 0 and a * a > .81 * b * b, "The chain is too short to go round these sprockets.")
    out.c = v.p / 8 * (a + math.sqrt(a * a - .81 * b * b))
    r = [v.p / sind(180 / n) / 2 for n in (v.nl, v.ns)]
    out.main("Distance between sprocket centres", out.c, "in")
    out.value("Pitch diameter, large sprocket", 2 * r[0], "in")
    out.value("Pitch diameter, small sprocket", 2 * r[1], "in")
    if out.c < r[0] + r[1] + .6 * v.p:
        out.warn("The sprockets would touch each other - use a longer chain.")
    if v.l % 2:
        out.text("An odd number of pitches needs a cranked (offset) link.")
    out.r = r


def draw(v, out):
    g = Drawing("Chain drive")
    (R, r), c, p = out.r, out.c, v.p
    d = asnd(max(-1, min(1, (R - r) / c)))
    g.circle(0, 0, R - .3 * p)
    g.circle(c, 0, r - .3 * p, PART2)
    chain = g.arc_pts(0, 0, R, 90 - d, 270 + d, 60) + g.arc_pts(c, 0, r, -90 + d, 90 - d, 60)
    chain.append(chain[0])
    g.path(chain, "#c9d1d9", 5)
    cum, step = [0.0], 0.0                      # roller positions at equal spacing round the path
    for a, b in zip(chain, chain[1:]):
        cum.append(cum[-1] + math.dist(a, b))
    n = round(v.l)
    j = 0
    for i in range(min(n, 400)):
        s = cum[-1] * i / n
        while cum[j + 1] < s:
            j += 1
        t = (s - cum[j]) / max(1e-12, cum[j + 1] - cum[j])
        g.circle(chain[j][0] + t * (chain[j + 1][0] - chain[j][0]), chain[j][1] + t * (chain[j + 1][1] - chain[j][1]), .2 * p, TOOL, TOOLINK, 1)
    for x, n_, rr in ((0, v.nl, R), (c, v.ns, r)):
        g.text(x, 0, f"{n_} teeth", dy=-14, size=12)
    y = -(R + p)
    g.line(0, 0, 0, y, DIM, .8)
    g.line(c, 0, c, y, DIM, .8)
    g.dim(0, y, c, y, f"{fx(out.c)} in", -6)
    return g


calc = Calculator(
    "Sprocket centre distance",
    "Distance between two sprockets for a given chain length.",
    [Num("p", "Chain pitch", 1.0, "in"), Num("l", "Chain length", 48.0, "pitches"), Int("nl", "Teeth in large sprocket", 18),
     Int("ns", "Teeth in small sprocket", 9)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
