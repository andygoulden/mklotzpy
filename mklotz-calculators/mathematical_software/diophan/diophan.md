# Whole-number equations (Diophantine)

Integers x and y that satisfy a x + b y = c.

Find whole numbers `x` and `y` that satisfy `a x + b y = c`, where `a`, `b` and `c` are whole numbers too. Problems like this are called Diophantine equations. Here is one: how many 172 mm and 20 mm
blocks, added or subtracted, make exactly 1000 mm?

If there is one solution there are infinitely many. They follow a simple pattern, and the ones nearest the origin are listed.

## How it works

A solution exists only if `c` divides exactly by the greatest common divisor of `a` and `b`. Euclid's algorithm, run backwards, then finds one.

![Whole-number points on the line](diophan.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Value of a | 172 | `a` |
| Value of b | 20 | `b` |
| Value of c | 1000 | `c` |

## Example

With the starting values above:

```text
Greatest common divisor of a and b   = 4
x                                    = 5 + k × (5)
y                                    = 7 - k × (43)
where k is any whole number

Some solutions
 k    x     y  a x + b y
--  ---  ----  ---------
-5  -20   222       1000
-4  -15   179       1000
-3  -10   136       1000
-2   -5    93       1000
-1    0    50       1000
 0    5     7       1000
 1   10   -36       1000
 2   15   -79       1000
 3   20  -122       1000
 4   25  -165       1000
 5   30  -208       1000
With neither below zero, for example = x = 0, y = 50
```

## Running it

Choose it in the Windows program, or run `python diophan.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python diophan.py name=value`.
