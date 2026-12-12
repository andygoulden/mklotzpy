# Internal taper from two balls

Angle of a tapered hole measured with two balls and a depth gauge.

Measure the taper of a socket, such as a Morse taper hole, with two balls of different size and a depth
gauge. Drop in the small ball and measure the depth to its top, then do the same with the large ball.

## How it works

The centres of the balls are `X = (Hs + Rs) - (Hl + Rl)` apart along the axis, and each ball touches the
wall at right angles. So the half angle is `φ = asin((Rl - Rs) / X)`.

## Correction to the original

The DOS program printed `sin φ` as the taper "in/in". The taper per inch of length is really
`tan φ` (on the radius) or `2 tan φ` (on the diameter), and those are the figures given here. For slow tapers
the difference is tiny.

![Two balls in a tapered hole](ftaper.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of small ball | 0.5 | `ds` |
| Depth to top of small ball | 2 | `hs` |
| Diameter of large ball | 0.75 | `dl` |
| Depth to top of large ball | 1 | `hl` |

## Example

With the starting values above:

```text
Taper included angle          = 16.4264 deg
Taper half angle              = 8.2132 deg
Taper on diameter             = 0.28868 per unit length
                              = 3.4641 in/ft
Distance between ball centres = 0.8750
```

## Running it

Choose it in the Windows program, or run `python ftaper.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ftaper.py name=value`.

## Original notes

![Marv's original drawing](ftaper.png)
