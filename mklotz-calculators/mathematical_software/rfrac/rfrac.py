"""
Turn a decimal into a fraction that is as simple as your accuracy allows: 3.14159 is 3 & 16/113, or 355/113, to within 0.01%. It is useful for choosing gear ratios or finding a practical
fraction for an awkward dimension.

### How it works

The decimal part is expanded as a *continued fraction*. Each extra term gives the best possible fraction with a denominator of that size, and the first that meets your accuracy is chosen. As in the original, the error is a percentage of the part after the decimal point.

The table shows each step, so you can choose a coarser or finer one.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from fractions import Fraction


def compute(v, out):
    need(0 <= v.eps <= 100, "The accuracy must be between 0 and 100 %.")
    x = Fraction(repr(abs(v.x)))
    whole, f = divmod(x, 1)
    out.f = None
    if not f:
        out.main("Fraction", str(whole))
        return
    p0, q0, p1, q1, z = 0, 1, 1, 0, f                                   # convergents p1/q1 of f
    rows, best = [], None
    for _ in range(60):
        a = z.numerator // z.denominator
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        if p1:
            e = float((Fraction(p1, q1) - f) / f) * 100
            rows.append((f"{p1}/{q1}" if q1 > 1 else str(p1), f"{whole * q1 + p1}/{q1}", float(whole + Fraction(p1, q1)), f"{e:+.2g}" if e else "exact"))
            if best is None and abs(e) <= v.eps:
                best = (p1, q1, e)
        z -= a
        if not z:
            break
        z = 1 / z
    p, q, e = best
    if q == 1:
        whole, p = whole + p, 0
        out.main("Fraction", str(whole))
    else:
        out.main("Fraction", f"{whole} & {p}/{q}" if whole else f"{p}/{q}")
        if whole:
            out.main("", f"{whole * q + p}/{q}")
    out.value("As a decimal", float(whole + Fraction(p, q)), places=8)
    out.value("Approximation error", f"{e:+.6g}" if e else "0", "%")
    out.table(["Fraction part", "Whole number as a fraction", "Decimal", "Error %"], rows, [0, 0, 8, 0], "Better and better approximations")
    out.f = (p, q, float(f))


def draw(v, out):
    if not out.f or not 1 < out.f[1] <= 130:
        return None
    p, q, f = out.f
    g = Drawing("The fraction part as a share of one", equal=False)
    g.rect(0, 0, 1, 1, "#ffffff")
    g.rect(0, 0, p / q, 1, TOOL, TOOLINK)
    for i in range(1, q):
        g.line(i / q, 0, i / q, .3, SOFT, 1)
    g.line(f, -.1, f, 1.25, INK, 1.6)
    g.text(f, 1.25, f"{fg(f, 8)}", dy=-10)
    g.text(p / q / 2, .65, f"{p}/{q}", bold=True, size=14)
    return g


calc = Calculator(
    "Decimal to fraction",
    "Simplest fraction that matches a decimal to a given accuracy.",
    [Num("x", "Number to approximate", 3.14159), Num("eps", "Desired approximation accuracy", 0.01, "%")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
