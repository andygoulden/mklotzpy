"""
The payment needed to clear a loan in a given number of equal payments, with a table showing how much of each goes on interest and how much pays off the loan.

The interest rate is *per payment period*. For monthly payments, divide the yearly rate by 12.

### How it works

With `r` as the interest rate per period and `n` payments: `payment = loan × r (1 + r)^n / ((1 + r)^n - 1)`. Figures are rounded only when shown, so the last penny may differ from your lender's.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.p > 0 and 1 <= v.n <= 2000, "Enter a loan greater than zero and between 1 and 2000 payments.")
    need(0 <= v.per < 1000, "The interest rate cannot be negative.")
    r = v.per / 100
    m = v.p / v.n if r == 0 else v.p * r / -math.expm1(-v.n * math.log1p(r))
    c = lambda x: f"{x + 0.0:,.2f}"
    out.main("Payment each period", c(m))
    out.main("Total cost of loan", c(m * v.n))
    out.main("Total interest", c(m * v.n - v.p))
    left, ti, rows = v.p, 0.0, []
    for i in range(1, v.n + 1):
        a = left * r
        ti += a
        left = max(0.0, left - (m - a)) if i < v.n else 0.0
        rows.append((i, c(m - a), c(a), c(v.p - left), c(ti), c(left)))
    out.table(["Period", "Off the loan", "Interest", "Total paid off", "Total interest", "Still owed"], rows, 0, "Payments")
    out.rows = rows


def draw(v, out):
    f = lambda i: [float(r[i].replace(",", "")) for r in out.rows]
    x = [0] + [r[0] for r in out.rows]
    g = Chart("Progress of the loan", "Payment number", "Amount")
    g.line(x, [v.p] + f(5), "still owed")
    g.line(x, [0] + f(4), "interest paid so far")
    return g


calc = Calculator(
    "Loan payments",
    "Regular payment, total interest and payment table for a loan.",
    [Num("p", "Loan amount", 10000.0), Int("n", "Number of payments", 10), Num("per", "Interest rate per period", 6.0, "%")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
