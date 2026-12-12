# Plane triangle

Solve a triangle from any three of its sides and angles.

Solve any flat triangle. Number the sides 1 to 3 and enter any three of the sides and angles, including at least one side. Leave the other boxes blank. Each angle is the one *opposite* the side of the same number.

Two sides and an angle that is not between them can describe two different triangles. If so, both are given.

## How it works

The law of cosines and the law of sines. The circle through the corners has a radius of `side / (2 sin(opposite angle))`.

![The triangle](triangle.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Side 1 | 3 | `s1` |
| Side 2 | 4 | `s2` |
| Side 3 | 5 | `s3` |
| Angle opposite side 1 | (blank) | `a1` |
| Angle opposite side 2 | (blank) | `a2` |
| Angle opposite side 3 | (blank) | `a3` |

## Example

With the starting values above:

```text
Side 1                           = 3.0000
Side 2                           = 4.0000
Side 3                           = 5.0000
Angle opposite side 1            = 36.8699 deg
Angle opposite side 2            = 53.1301 deg
Angle opposite side 3            = 90.0000 deg
Area                             = 6.0000
Radius of circle through corners = 2.5000
Radius of circle inside          = 1.0000
```

## Running it

Choose it in the Windows program, or run `python triangle.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python triangle.py name=value`.
