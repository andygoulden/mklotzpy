# Circle through three points (distances)

Radius of an arc from the distances between three points on it.

Find the circle that passes through three points when you can measure only the distances between them. It is ideal for finding the original diameter of a broken gear or
flywheel from a fragment.

Mark three points on the edge, number them 1 to 3 in any order and measure between each pair. Space them as widely as you can, because the result is very sensitive to
measuring errors when they are close together.

To find the centre, set a compass to the radius and strike an arc from each point. They cross at the centre. If you know the coordinates of the points instead, use CIRC3C.

## How it works

`radius = a b c / (4 × area)`, where `a`, `b` and `c` are the distances and the area of their triangle comes from Heron's formula.

![Circle through the points](circ3.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Length 1-2 | 2 | `d12` |
| Length 1-3 | 1.1 | `d13` |
| Length 2-3 | 1.1 | `d23` |

## Example

With the starting values above:

```text
Radius   = 1.3202
Diameter = 2.6404
```

## Running it

Choose it in the Windows program, or run `python circ3.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python circ3.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Given any three points that aren't colinear, one can find a circle that passes through all three points.  An example might be the case where you want to make a replacement for a gear and you only have a fragment of the original part.  What was the diameter of the original?

Number the three points 1-3.  Which point receives which number doesn't matter.  Measure the distances between each pair of points and enter the data into the program as instructed.  Assuming you've measured correctly and the points don't lie in a straight line, the program will then deliver up the radius of the circle that passes through all three points.

To find the center of the circle, set your compass to the specified radius and use it to draw a circle around each of the three points.  The point where the three circles intersect is the center of the circle.

As mentioned, CIRC3 takes as input the distances between the three points.  Several folks have requested a version of the program that accepts the Cartesian coordinates of the points and outputs the radius and the coordinates of the center of the circle.  CIRC3C was written to do this.
