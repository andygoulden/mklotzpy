"""
Break a whole number into its prime factors, and list every number that divides it exactly. It is useful for choosing gears and dividing-plate
holes, where only the factors matter.

### How it works

The number is divided by 2, 3, 5 and so on up to its square root. Whatever is left is prime. Numbers up to 10,000,000,000,000 (ten million million) are accepted; the DOS version stopped at about
two thousand million.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def primes(n, tick=lambda: None):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
        if d % 200001 == 0:
            tick()
    return out + [n] if n > 1 else out


def compute(v, out):
    need(2 <= v.n <= 10 ** 13, "Enter a whole number from 2 to 10,000,000,000,000.")
    f = out.f = primes(v.n, v.tick)
    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    text = " · ".join(f"{p:,}" + (str(f.count(p)).translate(sup) if f.count(p) > 1 else "") for p in sorted(set(f)))
    out.main("Prime factors", f"{v.n:,} = {text}" if len(f) > 1 else f"{v.n:,} is prime")
    div = [1]
    for p in sorted(set(f)):
        div = [d * p ** k for d in div for k in range(f.count(p) + 1)]
    div.sort()
    out.value("Number of factors", len(div))
    out.table(["Factor", "× Factor"], [(f"{d:,}", f"{v.n // d:,}") for d in div if d * d <= v.n], 0, "All pairs of factors")


def draw(v, out):
    f = out.f
    if not 2 <= len(f) <= 12:
        return None
    g = Drawing("Factor tree")
    n, x, y = v.n, 0.0, 0.0
    for i, p in enumerate(f[:-1]):
        n //= p
        g.line(x, y - .18, x - .8, y - .82, SOFT, 1.4)
        g.line(x, y - .18, x + .8, y - .82, SOFT, 1.4)
        g.text(x - .8, y - 1, f"{p:,}", size=14, bold=True, color=TOOLINK)
        x, y = x + .8, y - 1
        last = i == len(f) - 2
        g.text(x, y, f"{n:,}", size=14, bold=last, color=TOOLINK if last else INK)
    g.text(0, 0, f"{v.n:,}", size=14)
    g.caption = "Primes are shown in bold"
    return g


calc = Calculator(
    "Factors of a number",
    "Prime factors and all divisors of a whole number.",
    [Int("n", "Number to factor", 360)],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
