# Factors of a number

Prime factors and all divisors of a whole number.

Break a whole number into its prime factors, and list every number that divides it exactly. It is useful for choosing gears and dividing-plate
holes, where only the factors matter.

## How it works

The number is divided by 2, 3, 5 and so on up to its square root. Whatever is left is prime. Numbers up to 10,000,000,000,000 (ten million million) are accepted; the DOS version stopped at about
two thousand million.

![Factor tree](factor.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number to factor | 360 | `n` |

## Example

With the starting values above:

```text
Prime factors     = 360 = 2³ · 3² · 5
Number of factors = 24

All pairs of factors
Factor  × Factor
------  --------
1       360
2       180
3       120
4       90
5       72
6       60
8       45
9       40
10      36
12      30
15      24
18      20
```

## Running it

Choose it in the Windows program, or run `python factor.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python factor.py name=value`.
