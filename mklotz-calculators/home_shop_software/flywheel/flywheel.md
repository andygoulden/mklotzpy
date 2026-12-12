# Tapered-spoke flywheel

Hole positions and rotary-table settings for a flywheel with tapered spokes.

Lay out and mill a flywheel with elegant tapered spokes on a rotary table. Each opening between the
spokes is bounded by one inner hole and two outer holes; the metal between them is milled away along
the edges of the spokes.

Use the same size of hole all round and a small outer offset for strongly tapered spokes. Give either the
distance from the spoke's centre line to the outer holes, or the angle.

## How it works

With `N` spokes the inner hole lies at `θ1 = 180/N` from a spoke's centre line and the outer holes at `θ2`.
To mill the edge of a spoke, the rotary table must be turned by the angle `φ` that brings the edge parallel
to the table's travel:

`R1 sin(θ1 + φ) - r1 = R2 sin(θ2 + φ) - r2`

Both sides are then the distance `X` from the wheel's centre to the edge. The second solution rounds `θ2` and
`φ` to whole degrees, for easier settings, and adjusts `R1` to suit.

![Flywheel](flywheel.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of spokes | 6 | `n` |
| Radius on which inner holes lie | 0.44 in | `r1` |
| Radius on which outer holes lie | 1.367 in | `r2` |
| Diameter of inner holes | 0.1875 in | `d1` |
| Diameter of outer holes | 0.1875 in | `d2` |
| Place outer holes by | Angle from spoke centre line<br>*choices: Angle from spoke centre line (`a`), Distance from spoke centre line (`d`)* | `by` |
| Angle to outer hole centre | 7 deg | `theta2` |
| Distance to outer hole centre *(not always shown)* | 0.1666 in | `offset` |

## Example

With the starting values above:

```text
As specified
------------
Radius of inner holes (R1)              = 0.440 in
Radius of outer holes (R2)              = 1.367 in
Spoke centre line to outer hole centre  = 0.167 in
Angle to inner hole (theta 1)           = 30.000 deg
Angle to outer hole (theta 2)           = 7.000 deg
Angle between outer holes in one space  = 46.000 deg
Spoke width at hub                      = 0.252 in
Spoke width at rim                      = 0.146 in
Minimum radial web length               = 1.115 in
Rotate table to mill a spoke edge (phi) = 3.133 deg
Offset table by X plus half the cutter  = 0.147 in

Rotary table settings (deg)
Spoke  Inner hole  Outer hole A  Outer hole B
-----  ----------  ------------  ------------
    1      30.000         7.000        53.000
    2      90.000        67.000       113.000
    3     150.000       127.000       173.000
    4     210.000       187.000       233.000
    5     270.000       247.000       293.000
    6     330.000       307.000       353.000

Nearest whole-degree solution
-----------------------------
Radius of inner holes (R1)              = 0.436 in
Radius of outer holes (R2)              = 1.367 in
Spoke centre line to outer hole centre  = 0.167 in
Angle to inner hole (theta 1)           = 30.000 deg
Angle to outer hole (theta 2)           = 7 deg
Angle between outer holes in one space  = 46.000 deg
Spoke width at hub                      = 0.248 in
Spoke width at rim                      = 0.146 in
Minimum radial web length               = 1.119 in
Rotate table to mill a spoke edge (phi) = 3 deg
Offset table by X plus half the cutter  = 0.144 in

Rotary table settings (deg)
Spoke  Inner hole  Outer hole A  Outer hole B
...
```

## Running it

Choose it in the Windows program, or run `python flywheel.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python flywheel.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

I like to make tapered spoke flywheels for my engines because I think they look rather elegant.  Since most of my engine models are small, I machine the flywheels from solid stock rather than fabricating them from separate pieces.

Starting with a cylindrical blank on the lathe, I machine a reduced thickness web that separates the central hub from the rim.  Then I mount this blank on the rotary table and define the corners of the cutouts with holes drilled through the web.  After these holes are drilled, I use a milling cutter to machine away the material defined by the holes in the web - what remains are the tapered spokes.

The included .jpg image should make clear how this process works and what the associated calculations are.

The calculations are tricky and error-prone - especially those for offsetting the rotary table to cut along the spoke edge.  I wrote a program to do all the calculations and produce an output file to print and take to the shop.  Note that the important angle, phi, is found by solving a transcendental equation by iteration - something to try one's patience if done by hand but a piece of cake for a computer.

For an arbitrary choice of spoke dimensions, the angles for drilling the outer holes in the web can get to be messy as the first part of the solution obtained with the defaults will show.  Since the exact spoke dimensions are seldom critical, the program also generates a solution in which the angles for the outer holes are integer values and adjusts the other dimensions to suit this choice.  Just ignore this solution and live with the messy angles if you're finicky about the spoke proportions.

The spoke tapering can be defined in two ways.  Either the offset of the outer hole from the spoke centerline (d2 in the diagram) or the angle of the outer hole relative to the spoke centerline (theta2 in the diagram) can be specified.  The program allows you to use either method.

Although the diagram shows the inner and outer holes as different diameters, this is not required.  The defaults are set up for the case where the inner and outer holes are the same diameter and the tapering is accomplished by angling the outer holes seven degrees away from the spoke centerline.

As with most of my programs, no attempt is made to check for unreasonable inputs.  Your construction sketch should be examined for problems such as overlapping holes, etc.  If you find real errors in the program, contact me at mklotz@alum.mit.edu.

![Marv's original drawing](flywheel.png)
