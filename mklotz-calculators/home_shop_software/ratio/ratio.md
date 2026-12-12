# Preferred numbers

Evenly proportioned series of sizes (ANSI preferred numbers).

When you need a range of sizes, such as drawers, jars or resistors, *preferred numbers* spread them sensibly: each is the
same percentage bigger than the last. The American National Standard series have 5, 10, 20, 40 or 80 numbers
in each factor of ten. You can also design a series of your own.

## How it works

Number `i` of a series of `m` is `10^(i/m)`. The series starts at 1; the scale factor multiplies every number. Multiply or divide by
ten to carry on the series in either direction.

![The series](ratio.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Series | 10 numbers about 26% apart<br>*choices: 5 numbers about 58% apart (`5`), 10 numbers about 26% apart (`10`), 20 numbers about 12% apart (`20`), 40 numbers about 6% apart (`40`), 80 numbers about 3% apart (`80`), Choose how many numbers (`own`)* | `kind` |
| How many numbers in the series *(not always shown)* | 15 | `m` |
| Scale factor | 10 | `scale` |

## Example

With the starting values above:

```text
Ratio of consecutive numbers = 25.89 % larger

Preferred numbers
N  Number   Scaled  Nearest integer
-  ------  -------  ---------------
0  1.0000  10.0000               10
1  1.2589  12.5893               13
2  1.5849  15.8489               16
3  1.9953  19.9526               20
4  2.5119  25.1189               25
5  3.1623  31.6228               32
6  3.9811  39.8107               40
7  5.0119  50.1187               50
8  6.3096  63.0957               63
9  7.9433  79.4328               79
```

## Running it

Choose it in the Windows program, or run `python ratio.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ratio.py name=value`.
