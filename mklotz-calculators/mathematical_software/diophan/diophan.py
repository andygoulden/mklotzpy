"""
Find whole numbers `x` and `y` that satisfy `a x + b y = c`, where `a`, `b` and `c` are whole numbers too. Problems like this are called Diophantine equations. Here is one: how many 172 mm and 20 mm
blocks, added or subtracted, make exactly 1000 mm?

If there is one solution there are infinitely many. They follow a simple pattern, and the ones nearest the origin are listed.

### How it works

A solution exists only if `c` divides exactly by the greatest common divisor of `a` and `b`. Euclid's algorithm, run backwards, then finds one.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def egcd(a, b):
    """g, x, y with a x + b y = g."""
    x, y, u, w = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        x, u = u, x - q * u
        y, w = w, y - q * w
    return (a, x, y) if a > 0 else (-a, -x, -y)


def compute(v, out):
    a, b, c = v.a, v.b, v.c
    need(a and b, "Neither a nor b can be zero.")
    g, x, y = egcd(a, b)
    out.value("Greatest common divisor of a and b", g)
    out.sol = None
    if c % g:
        out.warn(f"No solution: {c} cannot be divided exactly by {g}.")
        return
    dx, dy = b // g, a // g
    x, y = x * (c // g), y * (c // g)
    k = round((y * dy - x * dx) / (dx * dx + dy * dy))            # nearest to the origin
    x, y = x + k * dx, y - k * dy
    out.main("x", f"{x} + k × ({dx})")
    out.main("y", f"{y} - k × ({dy})")
    out.text("where k is any whole number")
    out.sol = [(k, x + k * dx, y - k * dy) for k in range(-5, 6)]
    out.table(["k", "x", "y", "a x + b y"], [(k, p, q, a * p + b * q) for k, p, q in out.sol], 0, "Some solutions")
    pos = []
    for k in sorted({-(x // dx) + i for i in range(-1, 2)} | {y // dy + i for i in range(-1, 2)}):
        if x + k * dx >= 0 and y - k * dy >= 0:
            pos.append((x + k * dx, y - k * dy))
    if pos:
        out.value("With neither below zero, for example", f"x = {pos[0][0]}, y = {pos[0][1]}")


def draw(v, out):
    if not out.sol:
        return None
    g = Chart("Whole-number points on the line", "x", "y")
    g.line([out.sol[0][1], out.sol[-1][1]], [out.sol[0][2], out.sol[-1][2]], f"{v.a}x + {v.b}y = {v.c}")
    g.points([s[1] for s in out.sol], [s[2] for s in out.sol], "solutions")
    return g


calc = Calculator(
    "Whole-number equations (Diophantine)",
    "Integers x and y that satisfy a x + b y = c.",
    [Int("a", "Value of a", 172), Int("b", "Value of b", 20), Int("c", "Value of c", 1000)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
