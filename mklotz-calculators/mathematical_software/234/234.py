"""
Solve quadratic, cubic and quartic equations:

* `a x² + b x + c = 0`
* `a x³ + b x² + c x + d = 0`
* `a x⁴ + b x³ + c x² + d x + e = 0`

Arrange your equation in this form, choose its order and enter the coefficients. Every solution is listed, including complex ones,
but for a practical problem you will normally want only the real solutions. The graph shows where the curve crosses zero.

If there is no real solution, check the coefficients. If there are several, something else in the problem usually tells you which one makes sense.

### How it works

Marv used the textbook closed-form solutions, which for some quartics gave up with "no usable real solution to resultant cubic". This version refines all the roots
together (the Durand-Kerner method), so it solves every equation.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


EXAMPLE = {2: (1, -3, 2), 3: (1, -6, 11, -6), 4: (1, -12, -328, 4800, -14400)}


def poly(c, x):
    r = 0
    for k in c:
        r = r * x + k
    return r


def roots(c):
    """All roots of the polynomial with coefficients c, highest power first."""
    c = [k / c[0] for k in c]
    n = len(c) - 1
    size = 1 + max(abs(k) ** (1 / (i + 1)) if k else 0 for i, k in enumerate(c[1:]))
    z = [size * (.4 + .9j) ** i for i in range(n)]
    for _ in range(500):
        move = 0.0
        for i in range(n):
            d = 1
            for j in range(n):
                if j != i:
                    d *= z[i] - z[j]
            if d == 0:
                d = 1e-30
            s = poly(c, z[i]) / d
            z[i] -= s
            move = max(move, abs(s))
        if move < 1e-15 * size:
            break
    out, left = [], z[:]                               # average the members of repeated roots, which converge slowly
    while left:
        near = [w for w in left if abs(w - left[0]) < 2e-3 * max(size * .01, abs(w))]
        mean = sum(near) / len(near)
        size_of = sum(abs(k) * abs(mean) ** (n - i) for i, k in enumerate(c))
        if len(near) > 1 and abs(poly(c, mean)) > 1e-13 * size_of:
            near, mean = left[:1], left[0]
        out += [mean] * len(near)
        left = [w for w in left if not any(w is q for q in near)]
    tidy = lambda w: complex(w.real if abs(w.real) > 1e-12 * size else 0.0, w.imag if abs(w.imag) > 1e-9 * max(abs(w), 1e-3 * size) else 0.0)
    return sorted((tidy(w) for w in out), key=lambda w: (w.imag != 0, round(w.real, 9), -w.imag))


def compute(v, out):
    n = int(v.order)
    c = [v[f"c{k}"] for k in range(n, -1, -1)]
    need(c[0] != 0, f"The coefficient of x{'⁰¹²³⁴'[n]} cannot be zero. Choose a lower order instead.")
    out.c, out.roots = c, roots(c)
    real = [w.real for w in out.roots if w.imag == 0]
    out.main("Real solutions", ",  ".join(fg(x, 10) for x in real) if real else "none")
    out.table(["Solution", "Real part", "Imaginary part"], [(i + 1, w.real, w.imag) for i, w in enumerate(out.roots)], [0, 6, 6], "All solutions")
    out.real = real


def draw(v, out):
    mid = [w.real for w in out.roots]
    a, b = min(mid), max(mid)
    pad = .18 * (b - a) if b > a else max(1, abs(a) * .5)
    a, b = a - pad, b + pad
    xs = [a + (b - a) * i / 240 for i in range(241)]
    g = Chart("The equation as a curve", "x", "value")
    g.line(xs, [poly(out.c, x) for x in xs], "y")
    g.hline(0)
    if out.real:
        g.points(out.real, [0] * len(out.real), "real solutions")
    return g


SUP = ["constant", "x", "x²", "x³", "x⁴"]
calc = Calculator(
    "Quadratic, cubic and quartic equations",
    "Real and complex roots of equations up to fourth order.",
    [Choice("order", "Type of equation", [("2", "Quadratic"), ("3", "Cubic"), ("4", "Quartic")], "4")]
    + [Num(f"c{k}", f"Coefficient of {SUP[k]}" if k else "Constant term",
           (lambda k: lambda v: float(EXAMPLE[int(v.order)][-1 - k]) if k <= int(v.order) else 0.0)(k),
           show=(lambda k: lambda v: int(v.order) >= k)(k)) for k in range(4, -1, -1)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
