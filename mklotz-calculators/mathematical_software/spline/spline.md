# Cubic spline through points

Smooth curve through a list of points.

Draw a smooth curve through a set of points, as a draughtsman would by bending a flexible strip (a *spline*) round pins. List the points as `x, y` in any order.

The DOS program only drew the curve. This one also lists points along it, so that you can plot or machine it.

## How it works

Each gap between points is bridged by a cubic curve, chosen so that slope and curvature match on both sides of every point. The curvature is zero at the two ends (a "natural" spline).

![Smooth curve through the points](spline.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Find y at this x | (blank) | `x` |
| Steps in the table | 20 | `n` |
| Points: x, y | data in `SPLINE.DAT` | `data` |

## Example

With the starting values above:

```text
Number of points = 4

Points along the curve
        x         y
---------  --------
-180.0000   50.0000
-173.5000   25.3934
-167.0000    1.6557
-160.5000  -20.3443
-154.0000  -39.7377
-147.5000  -55.6675
-141.0000  -67.7852
-134.5000  -76.4300
-128.0000  -81.9899
-121.5000  -84.8529
-115.0000  -85.4069
-108.5000  -84.0402
-102.0000  -81.1405
 -95.5000  -77.0820
 -89.0000  -72.0890
 -82.5000  -66.2962
 -76.0000  -59.8368
 -69.5000  -52.8442
 -63.0000  -45.4516
 -56.5000  -37.7925
 -50.0000  -30.0000
```

## Running it

Choose it in the Windows program, or run `python spline.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python spline.py name=value`.
