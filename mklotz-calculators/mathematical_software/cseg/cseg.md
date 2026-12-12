# Segment of a circle

Radius, angle, chord, height, arc and area from any two of them.

Work out everything about a segment of a circle (the piece cut off by a straight line) from any two of its measurements. It covers arches, curved windows, flats milled on round bar and
finding a large radius from its chord and height.

Fill in exactly two of the boxes and leave the others blank.

## How it works

With radius `r` and angle `A`: chord = `2 r sin(A/2)`, height = `r (1 - cos(A/2))`, arc = `r A` and area = `r² (A - sin A) / 2`, with `A` in radians. When the arc and either the chord
or height are known there is no formula, so the angle is found by trial.

If the radius and chord are given, the segment smaller than a semicircle is assumed. Where an arc and a height fit two different segments, the flatter one is given.

![Segment of a circle](cseg.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Radius of segment | 2 | `r` |
| Included angle | 90 deg | `a` |
| Chord | (blank) | `c` |
| Height (sagitta) | (blank) | `h` |
| Arc length | (blank) | `s` |

## Example

With the starting values above:

```text
Radius                     = 2.0000
Included angle             = 90.0000 deg
Chord                      = 2.8284
Height (sagitta)           = 0.5858
Arc length                 = 3.1416
Area of segment            = 1.1416
Area of sector (pie slice) = 3.1416
```

## Running it

Choose it in the Windows program, or run `python cseg.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cseg.py name=value`.
