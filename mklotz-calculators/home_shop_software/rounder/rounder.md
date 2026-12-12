# Rounding over with a ball-end mill

Cutter positions for milling a rounded edge in steps.

Round over an edge in the milling machine with a ball-end mill, when the part cannot be turned or pivoted. The ball is stepped
round the edge, touching the wanted curve at each position. The small scallops left behind come off with a file.

Start with the ball just touching the top of the edge, above the centre of the radius. For each step, move sideways by
`A` and down by `D`. `B` and `C` are the same positions measured from other starting points. Rough the corner off with a
hacksaw first, leaving your reference surface intact.

## How it works

The ball's centre stays `R + r` from the centre of the curve: `A = (R+r) sin t`, `B = (R+r) cos t`,
`C = (R+r)(1 - sin t)` and `D = (R+r)(1 - cos t)`.

![Ball positions round the edge](rounder.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Workpiece radius | 1 in | `rw` |
| Ball-end mill diameter | 0.25 in | `dm` |
| Angular increment | 5 deg | `step` |

## Example

With the starting values above:

```text
Radius of ball's path (R + r)   = 1.1250 in
Height of scallops left to file = 0.0090 in

Position of ball-end mill
Angle  A across      B      C  D down
-----  --------  -----  -----  ------
  0.0     0.000  1.125  1.125   0.000
  5.0     0.098  1.121  1.027   0.004
 10.0     0.195  1.108  0.930   0.017
 15.0     0.291  1.087  0.834   0.038
 20.0     0.385  1.057  0.740   0.068
 25.0     0.475  1.020  0.650   0.105
 30.0     0.562  0.974  0.562   0.151
 35.0     0.645  0.922  0.480   0.203
 40.0     0.723  0.862  0.402   0.263
 45.0     0.795  0.795  0.330   0.330
 50.0     0.862  0.723  0.263   0.402
 55.0     0.922  0.645  0.203   0.480
 60.0     0.974  0.563  0.151   0.562
 65.0     1.020  0.475  0.105   0.650
 70.0     1.057  0.385  0.068   0.740
 75.0     1.087  0.291  0.038   0.834
 80.0     1.108  0.195  0.017   0.930
 85.0     1.121  0.098  0.004   1.027
 90.0     1.125  0.000  0.000   1.125
```

## Running it

Choose it in the Windows program, or run `python rounder.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python rounder.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Let's say I have a 3" x 2" x 1/4" piece of metal and I want to round off one of the 2" edges with a 1" radius.  I can't do the job on the lathe for obvious reasons.  There can't be any holes in the finished product so I can't conveniently pivot the workpiece against a cutter to form the radius.

One approach is to rough out the radius on the milling machine using a ball-ended mill.

Assume:

```text
R = radius of desired profile (1" in the example)
d = diameter of ball mill
r = radius of ball mill = d/2
theta = an angle (see below)
```

Now assume the work is mounted in the vise with the 2" edge sticking up and aligned with the x axis.  Assume the end of the ball mill is just touching the (center of) the 2" edge.  Let theta be measured from the vertical about the center of the radius to be cut.  Thus theta = 0 corresponds to the starting position just described.  Now, it's easy to show that for some other value of theta, the ball mill will just be tangent to the desired radius if its position (i.e. the position of the center of the ball) is given by:

```text
x = (R+r) * sin(theta)  [=0 when theta=0]
z = (R+r) * (1 - cos(theta))  [=0 when theta=0]
```

where z is measured positive downward from the starting position and x is measured +\- along the x axis from the starting position.  So, if we step theta by small amounts and make cuts with the tool positioned at the x,z positions corresponding to each value of theta, we'll cut succesive "scallops" into the workpiece, each of which is tangent to the required radius profile at that angle.  If the increments in theta are small enough, the resulting scallops will often be small enough to ignore.  If they're not, ten minutes with a fine file will produce an acceptable finish.

ROUNDER allows you to specify R, d, and the theta increment and produces a file which contains a table of the values of:

```text
(R+r) * sin(theta)  [x in the example]
(R+r) * cos(theta)
(R+r) * (1 - sin(theta))
(R+r) * (1 - cos(theta)) [z in the example]
```

The second and third values above may seem superfluous but not everyone may want to set up the cut as in my example.  As you try different approaches, you'll find that being able to generate the other values is an asset.  If you don't need them, just cross out their columns on the printed copy of the data file that you carry to the shop.

A good suggestion is to rough out the profile of the radius with hacksaw or whatever so the ball mill doesn't have to chew through a lot of material.  Just be sure to leave whatever starting reference point you're going to use intact so you can accurately locate for the reference.
