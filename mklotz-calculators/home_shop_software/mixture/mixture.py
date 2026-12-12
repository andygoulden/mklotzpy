"""
Mix two solutions, or dilute one. Both strengths must be known (use 0% for water or another diluent). Then
enter any two of: amount of A, amount of B, amount of mixture and strength of mixture.

### How it works

`strength × amount` is conserved: `Cm (A + B) = Ca A + Cb B`.

Use the same kind of percentage throughout, by weight or by volume, and amounts in matching units. Volumes of
some liquids, such as alcohol and water, do not quite add up.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    a, b, m, c = v.va, v.vb, v.vm, v.cm
    need(sum(x is not None for x in (a, b, m, c)) == 2, "Enter exactly two of the four items below the strengths, and leave the others blank.")
    ca, cb = v.ca, v.cb
    if c is not None:
        need(ca != cb, "Both solutions have the same strength, so the mixture cannot have a different one.")
        need(min(ca, cb) <= c <= max(ca, cb), f"The mixture must be between {fg(min(ca, cb))}% and {fg(max(ca, cb))}%.")
        f = (c - cb) / (ca - cb)                       # share of A in the mixture
        if a is not None:
            need(f > 0, "That strength contains none of solution A.")
            m = a / f
        elif b is not None:
            need(f < 1, "That strength contains none of solution B.")
            m = b / (1 - f)
        a = m * f
        b = m - a
    else:
        if a is None: a = m - b
        elif b is None: b = m - a
        m = a + b
        need(m > 0 and a >= 0 and b >= 0, "The mixture must be larger than either part.")
        c = (a * ca + b * cb) / m
    sig = lambda x: fg(x, 5)
    (out.main if v.va is None else out.value)(f"Amount of solution A ({fg(ca)}%)", sig(a))
    (out.main if v.vb is None else out.value)(f"Amount of solution B ({fg(cb)}%)", sig(b))
    (out.main if v.vm is None else out.value)("Amount of mixture", sig(m))
    (out.main if v.cm is None else out.value)("Strength of mixture", sig(c), "%")
    if a and b:
        out.value("Proportions A : B", f"1 : {fg(b / a, 5)}" if b >= a else f"{fg(a / b, 5)} : 1")
    out.r = (a, b, m, c)


def draw(v, out):
    a, b, m, c = out.r
    g = Drawing("Mixing A and B", equal=False)
    top = max(abs(v.ca), abs(v.cb), 1e-9)
    def shade(p):
        t = min(1, abs(p) / top)
        lo, hi = (222, 238, 250), (74, 144, 214)
        return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(lo, hi))
    for x, amt, p, n in ((0, a, v.ca, "A"), (2, b, v.cb, "B"), (4, m, c, "mixture")):
        g.rect(x, 0, x + 1.2, amt / m, shade(p), "", 0)
        g.path([(x, 1.1), (x, 0), (x + 1.2, 0), (x + 1.2, 1.1)], INK, 2)
        g.text(x + .6, 0, f"{n}\n{fg(amt, 5)} at {fg(p, 5)}%", dy=24, size=12)
    g.text(1.6, .5, "+", size=20)
    g.text(3.6, .5, "=", size=20)
    return g


calc = Calculator(
    "Mixtures and dilutions",
    "Amounts and strengths when two solutions are mixed, or one is diluted.",
    [Num("ca", "Strength of solution A", 10.0, "%"), Num("cb", "Strength of solution B", 0.0, "%", help="0 for water"),
     Num("va", "Amount of solution A", 1.0, optional=True), Num("vb", "Amount of solution B", None, optional=True),
     Num("vm", "Amount of mixture", None, optional=True), Num("cm", "Strength of mixture", 2.5, "%", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
