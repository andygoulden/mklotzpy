"""
Design a straight vernier scale, so that a tool you build can be read more finely than its main scale is
divided.

The default example is a ruler marked in eighths of an inch, to be read to 1/32 in.

### How it works

Choose the number of vernier divisions `n` so that one main division divided by `n` is the reading you want.
The whole vernier normally spans one major division less one small division, and each of its divisions is
that span divided by `n`. Reading: find the one vernier line that coincides with a main-scale line.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from fractions import Fraction


def frac_text(x):
    f = Fraction(x).limit_denominator(1024)
    if abs(float(f) - x) > 1e-6 * max(1, abs(x)):
        return ""
    w, r = divmod(f.numerator, f.denominator)
    s = (f"{w}-" if w else "") + f"{r}/{f.denominator}" if r else str(w)
    return f"  ({s})" if r else ""


def compute(v, out):
    need(v.dm > 0 and v.nm >= 2 and v.read > 0, "All values must be greater than zero, with at least two subdivisions.")
    xlm = v.dm / v.nm
    nv = round(xlm / v.read)
    need(nv >= 2 and abs(xlm / v.read - nv) < 1e-6 * nv,
         "One main-scale division must be a whole number of vernier readings. Change the reading or the subdivisions.")
    span = v.span if v.span else v.dm - xlm
    xlv = span / nv
    out.main("Number of vernier divisions", nv)
    out.main("Each vernier division spans", f"{fx(xlv)}{frac_text(xlv)}")
    out.value("Length of vernier scale", f"{fx(span)}{frac_text(span)}")
    out.value("Each main-scale division spans", f"{fx(xlm)}{frac_text(xlm)}")
    out.value("Vernier reads to", f"{fx(v.read, 6)}{frac_text(v.read)}")
    k = math.ceil(xlv / xlm - 1e-9)
    if abs(k * xlm - xlv - v.read) > 1e-6 * xlm:
        out.warn("With this length the lines do not step by the wanted reading. Use "
                 f"{', '.join(fx(nv * (j * xlm - v.read)) for j in range(1, 5))} and so on.")
    out.xlm, out.nv, out.xlv = xlm, nv, xlv


def draw(v, out):
    g = Drawing("Vernier set at one reading past zero", equal=False)
    n = max(v.nm, math.ceil(out.nv * out.xlv / out.xlm) + 1)
    L = n * out.xlm
    g.rect(-.04 * L, 0, L * 1.04, 1.3, PART2)
    off = v.read
    g.rect(off - .03 * L, -1.1, off + out.nv * out.xlv + .03 * L, 0, PART)
    for i in range(n + 1):
        major = i % v.nm == 0
        g.line(i * out.xlm, 0, i * out.xlm, .75 if major else .45, INK, 1.6 if major else 1)
        if major:
            g.text(i * out.xlm, .75, fg(i * out.xlm), dy=-9, size=12, bold=True)
    for i in range(out.nv + 1):
        x = off + i * out.xlv
        hit = abs(x / out.xlm - round(x / out.xlm)) < 1e-6
        g.line(x, 0, x, -.5, TOOLINK if hit else INK, 2.5 if hit else 1)
        if out.nv <= 12 or i % 5 == 0:
            g.text(x, -.5, str(i), dy=10, size=12, color=TOOLINK if hit else INK, bold=hit)
    g.caption = f"The highlighted lines coincide at 1, so the reading is {fg(v.read)}"
    return g


calc = Calculator(
    "Linear vernier design",
    "Work out the divisions of a straight vernier scale.",
    [Num("dm", "Length of one major division on main scale", 1.0), Int("nm", "Subdivisions in one major division", 8),
     Num("read", "Reading wanted from the vernier", 0.03125, help="Fractions such as 1/32 are fine"),
     Num("span", "Length of vernier scale", None, optional=True, help="Leave blank for the usual length")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
