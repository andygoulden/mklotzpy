# Tapered flutes with a ball mill

Depths of cut and tilt angle for milling tapered flutes.

Mill tapered flutes, as on an engine column, with a plain ball-nose cutter. The column is tilted
slightly so that the cutter goes deeper, and so cuts wider, as it moves along.

## How it works

A ball of radius `R` cuts a groove of half-width `r` when it is `R - sqrt(R² - r²)` deep. The difference
between the depths at the two ends, divided by the length, gives the tangent of the tilt.

![Flute seen from above](flute.svg)

![Cutter depth at each end](flute-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Ball mill diameter | 0.5 in | `d` |
| Flute radius at small end | 0.1 in | `rs` |
| Flute radius at large end | 0.2 in | `rf` |
| Length of flute | 3 in | `l` |

## Example

With the starting values above:

```text
Depth of cut at small end   = 0.0209 in
Depth of cut at large end   = 0.1000 in
Workpiece inclination angle = 1.5109 deg
                            = 1° 30' 39"
```

## Running it

Choose it in the Windows program, or run `python flute.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python flute.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

One way to make tapered flutes (e.g., on an engine support column) is to tilt the workpiece and plunge cut with a ball mill.  As the cut progresses along the inclined workpiece, it becomes wider, thus forming the tapered flute.

The attachend drawing identifies the variables involved and the program computes the required initial depth of cut and the inclination angle.

![Marv's original drawing](flute.png)
