# Conical wedge

Volume of the piece cut from a cone by a plane parallel to its axis.

Slice a cone with a cut parallel to its axis and the piece that comes off is a *conical wedge*. This finds its volume from the size of the cone and the *sagitta* of the piece: its width at the base, measured along a
diameter from the edge to the cut.

A sagitta larger than the radius gives the volume of the larger piece.

## How it works

The volume is the exact integral, with `c = (r - s)/r` and `t = acos(c)`: `h r² (t - 2 c sin t + c³ ln(tan t + 1/c)) / 3`.

![Side view](wedgeco.svg)

![The base from above](wedgeco-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Cone base diameter | 2 | `d` |
| Height of cone | 10 | `h` |
| Sagitta of wedge base | 0.5 | `s` |

## Example

With the starting values above:

```text
Volume of conical wedge    = 1.1526
Volume of complete cone    = 10.4720
Wedge volume / cone volume = 0.1101
Height of the cut face     = 5.0000
```

## Running it

Choose it in the Windows program, or run `python wedgeco.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python wedgeco.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Imagine a cone being sliced by a plane parallel to the axis of the cone.  If the slicing is done along a line offset from the axis, the cone will be divided into two pieces.  The smaller of these two pieces is referred to as a conical wedge.  Calculating the volume of this wedge involves an ugly triple integral which yields a complex formula.  This program implements that formula in a user-friendly format.

The program asks for the "sagitta" of the wedge.  This is the distance from the edge (i.e., circumference) of the cone base to the plane which slices the cone, measured along a diameter of the cone base.
