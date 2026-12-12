# Fraction calculator

Exact arithmetic with fractions and mixed numbers.

Arithmetic with fractions, keeping the answer as an exact fraction: `3 3/4 + 1 1/2 = 5 1/4`. Enter whole numbers, fractions, mixed numbers such as `3 3/4`, or decimals.

It also finds the greatest common divisor and least common multiple.

## How it works

Everything is done in whole numbers and reduced to lowest terms, so there is no rounding.

![The numbers as bars](fraction.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| First number | 3 3/4 | `a` |
| Operation | add<br>*choices: add (`+`), subtract (`-`), multiply by (`*`), divide by (`/`), greatest common divisor with (`g`), least common multiple with (`l`)* | `op` |
| Second number | 1 1/2 | `b` |

## Example

With the starting values above:

```text
Answer                  = 5 1/4
As a decimal            = 5.250000
As an improper fraction = 21/4
```

## Running it

Choose it in the Windows program, or run `python fraction.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python fraction.py name=value`.
