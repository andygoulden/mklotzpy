"""
Arithmetic with fractions, keeping the answer as an exact fraction: `3 3/4 + 1 1/2 = 5 1/4`. Enter whole numbers, fractions, mixed numbers such as `3 3/4`, or decimals.

It also finds the greatest common divisor and least common multiple.

### How it works

Everything is done in whole numbers and reduced to lowest terms, so there is no rounding.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from fractions import Fraction


def read(s, label):
    s = s.strip().replace("&", " ")
    neg = s.startswith("-")
    try:
        parts = [Fraction(p) for p in s.lstrip("+-").replace("-", " ").split()]
        need(1 <= len(parts) <= 2, "")
        x = sum(parts)
    except (ValueError, ZeroDivisionError, CalcError):
        raise CalcError(f"{label} is not a number I can read. Try something like 3 3/4.") from None
    return -x if neg else x


def mixed(x):
    s = "-" if x < 0 else ""
    x = abs(x)
    w, r = divmod(x.numerator, x.denominator)
    return s + (str(w) if not r else f"{w} {r}/{x.denominator}" if w else f"{r}/{x.denominator}")


def compute(v, out):
    a, b = read(v.a, "The first number"), read(v.b, "The second number")
    o = v.op
    need(o != "/" or b, "You cannot divide by zero.")
    if o in "gl":
        need(a > 0 and b > 0, "Use numbers greater than zero for the common divisor or multiple.")
        n, d = (math.gcd, math.lcm) if o == "g" else (math.lcm, math.gcd)
        r = Fraction(n(a.numerator, b.numerator), d(a.denominator, b.denominator))
    else:
        r = {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b}[o]()
    out.main("Answer", mixed(r))
    out.value("As a decimal", float(r), places=6)
    if r.denominator > 1 and abs(r) > 1:
        out.value("As an improper fraction", f"{r.numerator}/{r.denominator}")
    if r.denominator > 64:
        out.value("Nearest 64th", mixed(Fraction(round(r * 64), 64)))
    out.v = (a, b, r)


def draw(v, out):
    if min(out.v) < 0 or max(out.v) > 24 or max(out.v) == 0:
        return None
    g = Drawing("The numbers as bars", equal=False)
    names = [mixed(x) for x in out.v]
    for i, (x, n) in enumerate(zip(out.v, names)):
        y = -i * 1.5
        g.rect(0, y, float(x), y + 1, TOOL if i == 2 else PART, TOOLINK if i == 2 else INK, 1.4)
        if x.denominator <= 64 and x * x.denominator <= 200:
            for k in range(1, x.numerator):
                g.line(k / x.denominator, y, k / x.denominator, y + (1 if k % x.denominator == 0 else .35), INK if k % x.denominator == 0 else SOFT, 1)
        g.text(0, y + .5, n, dx=-12, anchor="e", bold=i == 2)
    return g


calc = Calculator(
    "Fraction calculator",
    "Exact arithmetic with fractions and mixed numbers.",
    [Text("a", "First number", "3 3/4"),
     Choice("op", "Operation", [("+", "add"), ("-", "subtract"), ("*", "multiply by"), ("/", "divide by"), ("g", "greatest common divisor with"), ("l", "least common multiple with")]),
     Text("b", "Second number", "1 1/2")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
