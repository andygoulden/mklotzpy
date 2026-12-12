"""
Fit a curve to your own measurements. List pairs of `x, y` in the data block and choose one of four types of curve:

* polynomial: `Y = A0 + A1 X + A2 X² + A3 X³ + ...`
* logarithmic: `Y = A + B ln(X)`
* exponential: `Y = A exp(B X)`
* power: `Y = A X^B`

A summary shows the error at each point and how good the fit is. `R²` is close to 1 for a good fit. Use the lowest order of polynomial that does the job, because a high order can wiggle wildly between
your points.

### How it works

Ordinary least squares. The exponential and power curves are fitted to the logarithms of the data, as in the original, but the quality figures here are all measured on `Y` itself.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from fractions import Fraction


def rows(v):
    p = sorted((atof(r[0]), atof(r[1])) for r in data_rows(v.data) if len(r) > 1)
    need(len(p) >= 2, "There are too few data points to fit a curve.")
    return p


def polyfit(p, deg):
    """Least-squares polynomial, worked in exact fractions so that high orders stay accurate."""
    x = [Fraction(repr(a)) for a, _ in p]
    y = [Fraction(repr(b)) for _, b in p]
    n = deg + 1
    pw = [sum(a ** k for a in x) for k in range(2 * n - 1)]
    m = [[pw[i + j] for j in range(n)] + [sum(b * a ** i for a, b in zip(x, y))] for i in range(n)]
    for i in range(n):
        for k in range(i + 1, n):
            f = m[k][i] / m[i][i]
            m[k] = [a - f * b for a, b in zip(m[k], m[i])]
    c = [Fraction(0)] * n
    for i in reversed(range(n)):
        c[i] = (m[i][n] - sum(m[i][j] * c[j] for j in range(i + 1, n))) / m[i][i]
    return [float(a) for a in c]


def line(u, w):
    n = len(u)
    a, b = sum(u) / n, sum(w) / n
    sxx = sum((x - a) ** 2 for x in u)
    need(sxx > 0, "All the x values are the same.")
    k = sum((x - a) * (y - b) for x, y in zip(u, w)) / sxx
    return b - k * a, k


def compute(v, out):
    p = rows(v)
    k = v.kind
    usable = [q for q in p if (q[0] > 0 or k in ("poly", "exp")) and (q[1] > 0 or k in ("poly", "log"))]
    if len(usable) < len(p):
        which = {"log": "x", "exp": "y", "pow": "x and y"}[k]
        out.warn(f"This type of curve needs {which} above zero, so {len(p) - len(usable)} of the {len(p)} points had to be left out.")
        p = usable
        need(len(p) >= 2, f"This type of curve needs {which} above zero, and too few of the points are.")
    x, y = [a for a, _ in p], [b for _, b in p]
    if k == "poly":
        most = min(len(set(x)) - 1, 12)
        need(1 <= v.deg <= most, f"The order must be from 1 to {most} for this data.")
        c = polyfit(p, v.deg)
        def f(t):
            r = 0.0
            for a in reversed(c):
                r = r * t + a
            return r
        sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
        terms = [(a, "" if i == 0 else " X" if i == 1 else " X" + "".join(sup[int(d)] for d in str(i))) for i, a in enumerate(c)]
        text = "Y = " + fg(c[0]) + "".join(f" {'-' if a < 0 else '+'} {fg(abs(a))}{s}" for a, s in terms[1:])
        out.main("Best fit", text)
        for i, a in enumerate(c):
            out.value(f"A{i}", fg(a, 10))
        extra = v.deg
    else:
        if k == "log":
            a, b = line([math.log(t) for t in x], y)
            f, text = lambda t: a + b * math.log(t), f"Y = {fg(a)} {'-' if b < 0 else '+'} {fg(abs(b))} ln(X)"
        elif k == "exp":
            a, b = line(x, [math.log(t) for t in y])
            a = math.exp(a)
            f, text = lambda t: a * math.exp(b * t), f"Y = {fg(a)} exp({fg(b)} X)"
        else:
            a, b = line([math.log(t) for t in x], [math.log(t) for t in y])
            a = math.exp(a)
            f, text = lambda t: a * t ** b, f"Y = {fg(a)} X^{fg(b)}"
        out.main("Best fit", text)
        out.value("A", fg(a, 10))
        out.value("B", fg(b, 10))
        extra = 1
    n = len(p)
    my = sum(y) / n
    sst = sum((t - my) ** 2 for t in y)
    sse = sum((f(a) - b) ** 2 for a, b in p)
    if sst > 0:
        r2 = 1 - sse / sst
        out.main("R² (1 is a perfect fit)", r2, places=6)
        if n > extra + 1:
            out.value("Adjusted for number of terms", 1 - (1 - r2) * (n - 1) / (n - extra - 1), places=6)
    worst = max(abs(f(a) - b) for a, b in p)
    out.value("Largest error", fg(worst if worst > 1e-9 * max(map(abs, y)) else 0.0))
    g8 = lambda t: fg(t if abs(t) > 1e-11 * max(map(abs, y)) else 0.0, 7)
    out.table(["No", "x", "y", "Fitted y", "Error", "Error %"],
              [(i + 1, fg(a, 7), fg(b, 7), g8(f(a)), g8(f(a) - b), fx(100 * (f(a) - b) / b, 3) if b else "-") for i, (a, b) in enumerate(p)], 0, "Data and fitted curve")
    out.f, out.p = f, p


def draw(v, out):
    g = Chart("Data and fitted curve", "X", "Y")
    a, b = out.p[0][0], out.p[-1][0]
    xs = [a + (b - a) * i / 200 for i in range(201)]
    g.line(xs, [out.f(x) for x in xs], "fitted curve")
    g.points([p[0] for p in out.p], [p[1] for p in out.p], "your data")
    return g


calc = Calculator(
    "Curve fitting",
    "Fit a polynomial, logarithmic, exponential or power curve to data.",
    [Choice("kind", "Type of fit", [("poly", "Polynomial"), ("log", "Logarithmic"), ("exp", "Exponential"), ("pow", "Power")]),
     Int("deg", "Order of polynomial", 3, show=lambda v: v.kind == "poly"), Data("data", "Data: x, y", "CURFIT.DAT", height=14)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
