# Circle through three points (coordinates)

Radius and centre of a circle from the coordinates of three points on it.

Find the radius and centre of the circle that passes through three points whose x and y coordinates you know, for instance from the dials of a milling machine.

If you can measure only the distances between the points, use CIRC3.

## How it works

The centre is where the perpendicular bisectors of the lines joining the points cross.

![Circle through the points](circ3c.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Point 1 - x | 3.121 | `x1` |
| Point 1 - y | 4.121 | `y1` |
| Point 2 - x | 1 | `x2` |
| Point 2 - y | 5 | `y2` |
| Point 3 - x | -1.121 | `x3` |
| Point 3 - y | 4.121 | `y3` |

## Example

With the starting values above:

```text
Radius of circle   = 2.9985
Diameter of circle = 5.9969
Centre x           = 1.0000
Centre y           = 2.0015
```

## Running it

Choose it in the Windows program, or run `python circ3c.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python circ3c.py name=value`.
