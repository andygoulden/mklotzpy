"""
Solve a set of simultaneous linear equations, such as `x + y = 3` and `x - y = 1`.

Write each equation with its unknowns in the same order. The first line of the data says how many unknowns there are. Then each line holds one equation's coefficients and its constant, separated by commas. If an unknown does not appear in an equation, enter zero for it.

So `3y - 2z + 7.5w = 34.25` with unknowns x, y, z and w is entered as `0, 3, -2, 7.5, 34.25`.

You need as many *independent* equations as there are unknowns: `x + y = 3` and `2x + 2y = 6` are really the same equation.

### How it works

Gaussian elimination with exact fractions, so there are no rounding errors to worry about.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from fractions import Fraction


def compute(v, out):
    rows = data_rows(v.data)
    need(rows, "Enter the number of unknowns, then one equation to a line.")
    n = int(atof(rows[0][0]))
    need(1 <= n <= 50, "The number of unknowns must be from 1 to 50.")
    need(len(rows) - 1 >= n, f"There should be {n} equations, but only {len(rows) - 1} were found.")
    m = []
    for i, r in enumerate(rows[1:n + 1], 1):
        need(len(r) >= n + 1, f"Equation {i} should have {n} coefficients and a constant.")
        try:
            m.append([Fraction(t) for t in r[:n + 1]])
        except (ValueError, ZeroDivisionError):
            raise CalcError(f"Equation {i} contains something that is not a number.") from None
    a = [r[:] for r in m]
    det = Fraction(1)
    for i in range(n):
        p = next((k for k in range(i, n) if a[k][i]), None)
        if p is None:
            raise CalcError("These equations are not independent, so there is no single solution.")
        if p != i:
            a[i], a[p], det = a[p], a[i], -det
        det *= a[i][i]
        a[i] = [t / a[i][i] for t in a[i]]
        for k in range(n):
            if k != i and a[k][i]:
                f = a[k][i]
                a[k] = [s - f * t for s, t in zip(a[k], a[i])]
        v.tick()
    out.x = [float(a[i][n]) for i in range(n)]
    for i, x in enumerate(out.x):
        out.main(f"x{i + 1}", x, places=6)
    out.heading("Equations")
    for r in m:
        s = " ".join(f"{float(c):+g}·x{j + 1}" for j, c in enumerate(r[:n]) if c)
        out.text(f"{s or '0'} = {float(r[n]):g}")
    out.value("Determinant", fg(float(det), 8))
    out.m = m


def draw(v, out):
    if len(out.x) != 2:
        return None
    g = Chart("Where the two lines cross", "x1", "x2")
    x, y = out.x
    w = max(1, abs(x), abs(y))
    for i, (a, b, c) in enumerate(out.m):
        if b:
            g.line([x - w, x + w], [float((c - a * Fraction(t)) / b) for t in (x - w, x + w)], f"equation {i + 1}")
        else:
            g.vline(float(c / a), f"equation {i + 1}")
    g.points([x], [y], "solution")
    return g


calc = Calculator(
    "Simultaneous equations",
    "Solve up to 50 linear equations in as many unknowns.",
    [Data("data", "Number of unknowns, then one equation per line", "SIMUL.DAT", height=12)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
