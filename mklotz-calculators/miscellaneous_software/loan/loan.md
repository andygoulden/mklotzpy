# Loan payments

Regular payment, total interest and payment table for a loan.

The payment needed to clear a loan in a given number of equal payments, with a table showing how much of each goes on interest and how much pays off the loan.

The interest rate is *per payment period*. For monthly payments, divide the yearly rate by 12.

## How it works

With `r` as the interest rate per period and `n` payments: `payment = loan × r (1 + r)^n / ((1 + r)^n - 1)`. Figures are rounded only when shown, so the last penny may differ from your lender's.

![Progress of the loan](loan.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Loan amount | 10000 | `p` |
| Number of payments | 10 | `n` |
| Interest rate per period | 6 % | `per` |

## Example

With the starting values above:

```text
Payment each period = 1,358.68
Total cost of loan  = 13,586.80
Total interest      = 3,586.80

Payments
Period  Off the loan  Interest  Total paid off  Total interest  Still owed
------  ------------  --------  --------------  --------------  ----------
     1  758.68        600.00    758.68          600.00          9,241.32
     2  804.20        554.48    1,562.88        1,154.48        8,437.12
     3  852.45        506.23    2,415.33        1,660.71        7,584.67
     4  903.60        455.08    3,318.93        2,115.79        6,681.07
     5  957.82        400.86    4,276.75        2,516.65        5,723.25
     6  1,015.28      343.40    5,292.03        2,860.05        4,707.97
     7  1,076.20      282.48    6,368.23        3,142.52        3,631.77
     8  1,140.77      217.91    7,509.01        3,360.43        2,490.99
     9  1,209.22      149.46    8,718.23        3,509.89        1,281.77
    10  1,281.77      76.91     10,000.00       3,586.80        0.00
```

## Running it

Choose it in the Windows program, or run `python loan.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python loan.py name=value`.
