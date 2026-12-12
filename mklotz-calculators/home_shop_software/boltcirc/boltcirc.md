# Bolt circle co-ordinates

X-Y positions for any number of equally spaced holes on a circle.

Co-ordinates for drilling a ring of equally spaced holes using the mill's two slides or a
co-ordinate table, instead of stepping the holes off with dividers.

Angles are measured counter-clockwise from the X axis. Give the position of the bolt-circle centre to
have the co-ordinates relative to some other datum, such as the corner of the plate.

## How it works

Hole *i* is at `x = X0 + R cos(A0 + 360 i / N)`, `y = Y0 + R sin(A0 + 360 i / N)`. The metal left
between neighbouring holes is `2 R sin(180/N)` less the hole diameter.

![Bolt circle](boltcirc.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of holes | 5 | `n` |
| Radius of bolt circle | 1 | `r` |
| Diameter of bolt holes | 0.5 | `dh` |
| Angular offset of first hole | 0 deg | `a0` |
| X offset of bolt circle centre | 0 | `x0` |
| Y offset of bolt circle centre | 0 | `y0` |

## Example

With the starting values above:

```text
Spacing between hole edges = 0.6756
Centre-to-centre chord     = 1.1756

Hole     Angle  X-coord  Y-coord
----  --------  -------  -------
   1    0.0000   1.0000   0.0000
   2   72.0000   0.3090   0.9511
   3  144.0000  -0.8090   0.5878
   4  216.0000  -0.8090  -0.5878
   5  288.0000   0.3090  -0.9511
```

## Running it

Choose it in the Windows program, or run `python boltcirc.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python boltcirc.py name=value`.
