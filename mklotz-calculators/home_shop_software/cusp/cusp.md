# Ball-mill cusp height

Step-over for a ball-nose cutter that keeps ridges below a chosen height.

A ball-nose cutter leaves ridges (cusps) between passes when it is used to machine a flat or gently
curved surface. This tells you how far to step over between passes to keep the ridges below a chosen
height.

## How it works

Two circles of radius `R` whose centres are `S` apart cross at height `C` above their lowest points.
Solving for the step-over gives `S = 2 sqrt(2 R C - C²)`.

![Cusps left by a ball cutter](cusp.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Ball mill diameter | 0.25 in | `b` |
| Desired cusp height | 0.001 in | `c` |

## Example

With the starting values above:

```text
Spacing between successive cuts            = 0.0316 in
Step-over as a fraction of cutter diameter = 12.6 %
```

## Running it

Choose it in the Windows program, or run `python cusp.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cusp.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Kevin Van de Velde wanted to mill a flat surface with a ball mill as a CNC exercise.  He was interested in knowing how far he could move the cutter between successive passes without raising too much of a 'cusp' between successive cuts.

The geometry of the situation is shown in the .jpg included in the zip file. I wrote a short program to calculate, given the ball mill size and desired cusp height, the distance the mill should be moved between passes.

![Marv's original drawing](cusp.png)
