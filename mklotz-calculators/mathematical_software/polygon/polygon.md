# Regular polygon

Every dimension of a regular polygon from one of them.

All the properties of a regular polygon (one with equal sides and angles) from any one of its measurements.

With an even number of sides you can enter the distance across the flats. With an odd number, enter the distance from a flat to the opposite corner instead.

## How it works

Everything follows from the radius `r` of the circle through the corners and half the central angle, `h = 180/N`: side = `2 r sin h`, inscribed radius = `r cos h` and area = `N r² sin h cos h`.

![Polygon with 6 sides](polygon.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of sides | 6 | `n` |
| What do you know? | Length of a side<br>*choices: Length of a side (`side`), Across flats (odd: flat to opposite corner) (`flat`), Diameter of circle round the corners (`out`), Diameter of circle inside (`in`)* | `known` |
| Its size | 1 | `x` |

## Example

With the starting values above:

```text
Angle at centre                      = 60.0000 deg
Angle at each corner                 = 120.0000 deg
Length of side                       = 1.0000
Across flats                         = 1.7321
Diameter of circle round the corners = 2.0000
Diameter of largest circle inside    = 1.7321
Perimeter                            = 6.0000
Area                                 = 2.5981
```

## Running it

Choose it in the Windows program, or run `python polygon.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python polygon.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

This program calculates properties of *regular* polygons - polygons with equal length sides.  After entering the number of sides, you have your option of specifying the "size" of the polygon in one of four ways.

Length of a side.

Distance across the flats if number of sides even.

Distance from one flat to the opposite vertex if number of sides odd.

Diameter of circumscribed circle.  That is the circle that passes through each vertex.

Diameter of inscribed circle.  That is the circle that lies inside the polygon and is tangent to each of the edges.

Skip over whichever you *don't* know by pressing the enter key. However, you must specify at least one of the above to obtain a solution. Units don't matter.  All output will be implicitly in the units assumed by you when you answer one of the three questions.

Once one of these three is specified the program will compute and display all relevant information for the polygon.
