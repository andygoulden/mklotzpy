# Turning a U-shaped groove

Plunge cuts for a semicircular groove made with a smaller round tool.

Cut a semicircular groove round a disc, as for a pipe-bending die or pulley, with a smaller round-nosed tool. The groove is made by a series of plunge cuts, each at a
distance `X` from the centre of the groove and to a depth `DOC` below the surface. Do both sides. Roughing out first makes life easier.

## How it works

The centre of the tool follows a circle of radius `groove radius - tool radius`. Equal steps in angle leave smaller cusps near the sides than equal steps
across.

![Groove and tool positions](ugroove.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Groove radius | 1 in | `rw` |
| Lathe tool diameter | 0.25 in | `dm` |
| Steps | Equal angles<br>*choices: Equal angles (`a`), Equal distances (`l`)* | `by` |
| Angular increment | 5 deg | `dt` |
| Linear increment *(not always shown)* | 0.0625 in | `dx` |

## Example

With the starting values above:

```text
Groove radius                   = 1.0000 in
Tool diameter                   = 0.2500 in
Plunge cuts in all (both sides) = 37

Cuts from one side to the middle (in)
    X  Depth of cut
-----  ------------
0.875         0.125
0.872         0.201
0.862         0.277
0.845         0.351
0.822         0.424
0.793         0.495
0.758         0.562
0.717         0.627
0.670         0.687
0.619         0.744
0.562         0.795
0.502         0.842
0.438         0.883
0.370         0.918
0.299         0.947
0.226         0.970
0.152         0.987
0.076         0.997
0.000         1.000
```

## Running it

Choose it in the Windows program, or run `python ugroove.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ugroove.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Adrian Hodgson in the UK wanted a program to allow him to make pipe dies on his lathe.  The job involves cutting a U-shaped groove in the workpiece to form a sort of giant O-ring groove.

I wrote a simple program to compute the incremental cuts needed to do this using a round-nosed tool.  (Things go easier if the groove is first roughed out with a roughing tool.)  Small cusps are left behind and some file work is necessary to finish the die.

When the program runs, it produces a table of values of 'X' and 'DOC'.  X is the spacing of the plunge cut from the center of the groove and DOC is the depth of cut to make at that offset.
