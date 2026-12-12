# Revolver-style tool holder

Lay out a ring of equal holes for holding small tools.

A holder for small tools, such as jeweller's screwdrivers, shaped like the cylinder of a revolver: a ring of equal holes
bored in a round block on a central spindle. Enter the hole size, the space wanted between holes and the wall
outside them.

Allow for the heads of the tools if they are wider than their bodies. For holes of different sizes, use VREV.

## How it works

The holes lie on a circle of radius `(space + hole) / (2 sin(180/N))`.

![Cylinder from above](revolver.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of holes | 6 | `n` |
| Diameter of holes | 0.25 in | `d` |
| Spacing between hole edges | 0.5 in | `space` |
| Wall outside the holes | 0.25 in | `t` |

## Example

With the starting values above:

```text
Radius for hole placement            = 0.750 in
Required stock diameter              = 2.250 in
Angle between holes                  = 60.000 deg
Solid core diameter inside the holes = 1.250 in
```

## Running it

Choose it in the Windows program, or run `python revolver.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python revolver.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

I like revolver cylinder holders for sets of small tools (e.g., jeweler's screwdrivers).

What's that you ask?  Imagine taking a cylindrical piece of wood or metal and drilling some (off-axis) holes in it so it looks like a revolver cylinder.  Fit it with a thin central shaft and stick that shaft into a heavy base so the cylinder sits "up in the air" above the base with the cylinder holes oriented vertically.

Now, when you place your jeweler's screwdrivers in the holes, their tips will be visible in the space between the bottom of the cylinder and the top of the base.  You can select the one you need easily.  The tools stay together and it's easy to move them as a unit.

I've used this trick for enough of my tiny tools that I finally wrote a short program to sort out the calculations for making the (revolver) cylinder.
