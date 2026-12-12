# Cone flat pattern

Sheet-metal layout for rolling a cone or frustum.

Flat pattern for rolling a cone or tapered tube from sheet - funnels, chimney caps, reducers and lamp
shades.

Mark two arcs from one centre, cut out the sector between them and roll it up. The overlap allowance
is extra length round the large edge for a soldered, riveted or welded seam.

## How it works

Rolled flat, the frustum becomes part of a ring. With half-angle `A = atan((D2 - D1) / (2 H))` the ring
radii are `D1 / (2 sin A)` and `D2 / (2 sin A)`, and the sector angle is the large circumference
(plus overlap) divided by the larger radius.

![Flat pattern](cone.svg)

![Finished cone](cone-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Small diameter of cone | 3 | `d1` |
| Large diameter of cone | 5 | `d2` |
| Height of cone | 10 | `h` |
| Overlap allowance for joining | 0.25 | `olap` |

## Example

With the starting values above:

```text
Angle of pattern               = 36.3915 deg
Smaller radius of pattern      = 15.0748
Larger radius of pattern       = 25.1247
Length of edge (slant height)  = 10.0499
Chord of smaller radius        = 9.5096
Arc length for smaller radius  = 9.5748
Chord of larger radius         = 15.6911
Arc length for larger radius   = 15.9580
Small circumference            = 9.4248
Large circumference            = 15.7080
Cone half-angle (side to axis) = 5.7106 deg
```

## Running it

Choose it in the Windows program, or run `python cone.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cone.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

I wanted to make a conical flue for one of my Stirling engines. Technically, the flue was a frustrum of a cone - that's the shape you get when you slice off the pointy end of a cone along a plane parallel to the base of the cone.

I needed to make a flat pattern which I would cut out of light sheet metal and then roll to produce the required shape.  I wanted the edges to overlap by a 1/4" so I'd have some material for silver soldering the frustrum once rolled.

The mathematics weren't obvious and I knew I'd never remember what I'd done if I had to do it again - hence the program.

```text
FLAT PATTERNS FOR CONICAL PARTS

small diameter of cone [3] ?
large diameter of cone [5] ?
height of cone [10] ?
overlap allowance for joining [0.25] ?

small diameter = 3.0000
small circumference = 9.4248
large diameter = 5.0000
large circumference = 15.7080
cone height = 10.0000
overlap allowance = 0.2500

included angle of pattern = 36.3915 deg
smaller radius of pattern = 15.0748
  chord of smaller radius = 9.5096
  arc length for smaller radius = 9.5748
larger radius of pattern = 25.1247
  chord of larger radius = 15.6911
  arc length for larger radius = 15.9580
length of edge = 10.0499
cone included angle = 5.7106 deg
```

Mark a point on a piece of paper.  From that point swing an arc with radius 15.0748.  Then swing another arc with radius 25.1247.  Draw a line from that point to the left edge of the arcs.  Measure 36.3915 deg from the point and draw another line.  Cut a piece of metal to match the area between the two arcs and the two straight lines, roll it and you'll have the required frustrum with the 1/4" overlap for soldering.
