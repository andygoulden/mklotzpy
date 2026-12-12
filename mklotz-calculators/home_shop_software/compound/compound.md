# Compound slide angle for fine feeds

Angle that makes the compound slide advance the tool by a fraction of its travel.

Swing the lathe's compound slide to a shallow angle and its dial becomes a fine feed: with a 10:1
reduction, one thousandth on the dial moves the tool one ten-thousandth towards the work.

## How it works

If the slide is set at angle `A` to the lathe axis, moving it a distance `s` advances the tool
`s × sin A` towards the work, so `A = asin(ratio)`. Check how your own compound is marked: many are
graduated from the cross-slide instead, in which case set the complement.

![Compound slide angle, seen from above](compound.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Required movement ratio | 0.1 | `ratio` |

## Example

With the starting values above:

```text
Compound angle from lathe axis           = 5.7392 deg
                                         = 5° 44' 21"
Complement of this angle                 = 84.2608 deg
                                         = 84° 15' 39"
Diameter change per unit of slide travel = 0.2000
```

## Running it

Choose it in the Windows program, or run `python compound.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python compound.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Most of us are familiar with the process of angling the compound slide so that a given movement of the slide produces a lesser movement of the tool towards the work.  For instance, if the compound is angled 30 degrees to the lathe centerline, a movement of x, measured on the slide graduated dial, will move the tool a distance of x/2 towards the work.  This, in turn, means that the slide graduated dial now reads directly in diameter reduction of the work. Dialing in x will reduce the *diameter* of the work by x.

Another popular trick is to set the compound at an angle such that the infeed movement to slide movement ratio is 0.1.  That way the graduated dial will read directly in 0.0001" of tool movement.

This (terribly simple) program lets you enter the desired ratio:

```text
infeed movement/slide movement
```

and calculates the angle required to achieve that ratio.  Note that the ratio must be less than one - the program will ding you if you try to use something greater than one.

Lathe manufacturers aren't consistent about how they calibrate the compound protractor so you may actually need to set the complement of the angle on the protractor.  For your convenience, the program prints out the complement.
