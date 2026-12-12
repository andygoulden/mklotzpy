# Radius of curvature from rollers

Measure a convex radius with two rollers and gauge blocks.

Measure the radius of a convex curved edge accurately with a surface plate, gauge blocks and two equal
rollers. Rest the part on the rollers, measure the gap under its lowest point and the distance over the
rollers.

## How it works

With roller radius `r`, gap `g` and `w = m/2 - r` (half the distance between roller centres):

`R = ( (r - g)² + w² - r² ) / ( 2 (2r - g) )`

![Part resting on two rollers](mradius.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of rollers (d) | 0.25 | `d` |
| Measurement across rollers (m) | 2 | `m` |
| Gap (g) | 0.1 | `g` |

## Example

With the starting values above:

```text
Radius of curvature = 2.5021
Diameter            = 5.0042
```

## Running it

Choose it in the Windows program, or run `python mradius.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python mradius.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

If you have a part with a radiused edge and you need to find the radius, there are many ways to do it.  This is one of the more accurate ways to do it.  You will need a surface plate, gage blocks and two rollers with well-known diameters.  The included .jpg file shows the setup and associated mathematics. The simplistic program performs the calculation, given the measured quantities.

![Marv's original drawing](mradius.png)
