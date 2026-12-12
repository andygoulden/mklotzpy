# Polycone (pyramid) layout

All the lengths and angles of a pyramid on a regular polygon base.

Lay out a pyramid with any number of sides: a tetrahedron, a square pyramid, a lampshade or a hopper. "Polycone" was
Marv's own name for a cone whose base is a regular polygon.

Enter the number of sides, the length of one side of the base and the height to the tip. The drawing shows
the flat faces ready to mark out.

## How it works

With base radius `r` and the distance `a` from the centre to the middle of a side, each face is a triangle of height
`sqrt(h² + a²)` and its sloping edges are `sqrt(h² + r²)` long. The *interior angle* is the angle between two
neighbouring faces; bevel each face's edge at half of it.

![The finished shape](polycone.svg)

![Pattern for the faces, laid flat](polycone-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of polygon sides | 4 | `n` |
| Length of polygon side | 6 | `c` |
| Height | 10 | `h` |

## Example

With the starting values above:

```text
Base
----
Diameter of surrounding circle = 8.4853
Radius of surrounding circle   = 4.2426
Centre to middle of side       = 3.0000
Area of base                   = 36.0000

Triangular faces
----------------
Face height                    = 10.4403
Sloping edge length            = 10.8628
Base angle                     = 73.9681 deg
Tip angle                      = 32.0638 deg
Slope of face from horizontal  = 73.3008 deg
Slope of edge from horizontal  = 67.0102 deg
Exterior angle between faces   = 85.2638 deg
Interior angle between faces   = 94.7362 deg
Bevel on each joining edge     = 47.3681 deg
Area of one face               = 31.3209

Complete polycone
-----------------
Total area, with base          = 161.2837
Volume                         = 120.0000
```

## Running it

Choose it in the Windows program, or run `python polycone.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python polycone.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

People keep asking me questions about the geometry of 'polycone' shapes.  The name is my own invention since I don't know of any generic mathematical name for such shapes.  I'm referring to three dimensional figures whose base is a regular polygon and whose sides are equilateral triangles all of which meet at a point.  A tetrahedron is a three-sided polycone.  A pyramid is a four-sided polycone.  Frequently stained glass lampshades are frustrums of polycones.

This program will calculate most of the relevant lengths and angles associated with such figures if given:

```text
the number of sides
the length of one side of the polygonal base
the perpendicular height of the polycone, i.e., the height
  measured from the center of the base to the cone tip
```

If I've left out some dimension you need to know, contact me and I'll add it.

mklotz@alum.mit.edu
