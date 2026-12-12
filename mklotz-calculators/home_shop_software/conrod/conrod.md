# Connecting rod clearance

Clearance between the connecting rod and the bottom of the cylinder at the worst crank angle.

Will the connecting rod hit the bottom edge of the cylinder (or the crosshead guide)? This finds the
clearance between the rod's centre line and the cylinder edge at the worst point, when crank and rod
are at right angles. Half the width of the rod must be less than this clearance.

## How it works

With the rod at right angles to the crank, the distance from gudgeon pin to crank centre is
`sqrt(R² + L²)` and the rod leans at `phi = atan(R / L)`. The rest is the geometry of similar triangles
between the rod's centre line, the cylinder axis and the bottom edge of the wall. The numbered points
match the sketch that came with the original program.

## Correction to the original

In the sketch, triangle 2-3-5 has its right angle at point 2, so the clearance 2-3 is `d35 × cos phi`.
The DOS program divided by `cos phi` instead, which made the clearance look larger than it is (by about
6% with the default dimensions). This version uses the corrected formula and also shows the original
program's figure for comparison.

![Worst case: rod at right angles to crank](conrod.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Connecting rod length (centre-to-centre) | 2.4 | `conl` |
| Crank radius | 0.6 | `r` |
| Height of cylinder bottom above crank centre | 1.5 | `w` |
| Cylinder diameter | 1 | `d` |

## Example

With the starting values above:

```text
Clearance, con rod centreline to cylinder bottom = 0.2489
Rod lean angle phi                               = 14.0362 deg
Distance, gudgeon pin to crank centre            = 2.4739
Distance 3-4 (half the bore)                     = 0.5000
Distance 4-5                                     = 0.2435
Distance 3-5                                     = 0.2565
Distance 2-3                                     = 0.2489
Distance 1-3                                     = 0.5154
Distance 1-2                                     = 0.2665
Distance 1-4                                     = 0.1250
Distance 2-5                                     = 0.0622
Clearance as printed by the original DOS program = 0.2644
```

## Running it

Choose it in the Windows program, or run `python conrod.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python conrod.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

When designing an engine it's important to ensure that the connecting rod doesn't foul the bottom of the cylinder when it's at its maximum lateral extension.  Tom Roach, in South Africa, had this problem and, between us we arrived at a rational way to define the problem and make the requisite calculations.

The worst case condition, corresponding to maximum lateral extension of the con rod, occurs when the angle between the crank radius and the con rod is 90 degrees.  At this position we'd like to know the distance between the con rod centerline and the bottom edge of the cylinder wall measured along a line perpendicular to the con rod centerline.  This distance defines the maximum possible half-width of the con rod at that point consistent with no fouling. The engine designer should ensure that his con rod thickness is less than that value.  In the accompanying jpg diagram (CONROD.JPG), this distance is measured between the points labeled '2' and '3' when the angle beta is equal to 90 degrees.

For the convenience of designers (and me), the length A-C, the angle phi and some of the related lengths are also printed out.

For a complete time history of the position of A, the gudgeon pin location, as a function of the crank rotation angle, theta, see the program CROD available on my page.

```text
E-mail: mklotz@alum.mit.edu
Home Shop Freeware - Tools for People Who Build Things
http://www.geocities.com/mklotz.geo
```

Tom sent me his own words about this program.

---

This program calculates the minimum distance between the centre-line of an engine's connecting rod and the bottom of the cylinder wall. For example:as an engine rotates and the connecting-rod moves up and down the cylinder, the connecting rod risks fouling the bottom of the cylinder. This will happen if the rod is too short for the designed width of the cylinder. Under these circumstances, the distance between the engine's crankshaft and the bottom of the cylinder will have to be increased and the connecting rod lengthened so its side-to-side motion is reduced. Alternatively, part of the cylinder wall can be cut-away so as to produce the required clearance.

This program calculates the minimum distance that is available when the connecting rod and the crank, to which it is attached, are at right angles to one and another. If the calculated distance is greater than half the width of the connecting rod, then there is no danger of the rod fouling the side of the cylinder.

If you are designing an engine, you will be able to use this program to ensure your parameters do not result in a catastrophe! You can run the program as often as you like with a suitable selection of parameters until you find one set that "fits". This program will save you the effort of drawing a mess of scale diagrams!

Please note that it does not matter to the application if the measurements you enter are in inches or metric, just do not mix the two systems.

![Marv's original drawing](conrod.png)
