# Decimal to fraction

Simplest fraction that matches a decimal to a given accuracy.

Turn a decimal into a fraction that is as simple as your accuracy allows: 3.14159 is 3 & 16/113, or 355/113, to within 0.01%. It is useful for choosing gear ratios or finding a practical
fraction for an awkward dimension.

## How it works

The decimal part is expanded as a *continued fraction*. Each extra term gives the best possible fraction with a denominator of that size, and the first that meets your accuracy is chosen. As in the original, the error is a percentage of the part after the decimal point.

The table shows each step, so you can choose a coarser or finer one.

![The fraction part as a share of one](rfrac.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number to approximate | 3.14159 | `x` |
| Desired approximation accuracy | 0.01 % | `eps` |

## Example

With the starting values above:

```text
Fraction            = 3 & 16/113
                    = 355/113
As a decimal        = 3.14159292
Approximation error = +0.00206254 %

Better and better approximations
Fraction part  Whole number as a fraction     Decimal  Error %
-------------  --------------------------  ----------  --------
1/7            22/7                        3.14285714  +0.89
15/106         333/106                     3.14150943  -0.057
16/113         355/113                     3.14159292  +0.0021
415/2931       9208/2931                   3.14158990  -7e-05
431/3044       9563/3044                   3.14159001  +9.3e-06
3432/24239     76149/24239                 3.14159000  -2.9e-07
14159/100000   314159/100000               3.14159000  exact
```

## Running it

Choose it in the Windows program, or run `python rfrac.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python rfrac.py name=value`.
