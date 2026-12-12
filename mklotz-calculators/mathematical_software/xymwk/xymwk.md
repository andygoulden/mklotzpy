# Height-gauge coordinates

Re-reference, align and measure between points read with a height gauge.

Work with the x and y positions of features measured with a height gauge on a surface plate. Clamp the part to an angle plate, measure the height of every feature, turn the plate through 90° and
measure them all again. List the pairs of readings in the data block.

Then you can:

* make any point the origin, so that all the others are measured from it
* line up the x axis with a second point
* find the distance between two points
* find the pitch circle that passes through three points

Points are numbered from 1 in the order you list them. Use 0 or leave the box blank to skip a step. Each point is also given as a radius and angle from the origin, anticlockwise from the x axis.

## How it works

Ordinary coordinate geometry: the points are moved, then rotated so that the second point has `y = 0`. In the DOS program you clicked on the points with the mouse.

![Positions of the points](xymwk.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Make this point the origin | (blank) | `org` |
| Put this point on the x axis | (blank) | `al` |
| Distance from point | 1 | `d1` |
| to point | 2 | `d2` |
| Pitch circle through points | 1, 2, 3 | `circ` |
| Readings: x, y | data in `XYMWK.DAT` | `data` |

## Example

With the starting values above:

```text
Distance from 1 to 2 = 49.9998
Angle of that line   = -30.0002 deg
Pitch circle radius  = 50.0000
Pitch circle centre  = 193.3013, 125.0000

Coordinates
Pt   Read x   Read y        x        y   Radius    Angle  deg min sec
--  -------  -------  -------  -------  -------  -------  -----------
 1  150.000  100.000  150.000  100.000  180.278  33.6901  33° 41' 24"
 2  193.301   75.000  193.301   75.000  207.341  21.2061  21° 12' 22"
 3  150.000  150.000  150.000  150.000  212.132  45.0000  45° 00' 00"
 4  106.699   75.000  106.699   75.000  130.421  35.1038  35° 06' 14"
 5  180.000  140.000  180.000  140.000  228.035  37.8750  37° 52' 30"
```

## Running it

Choose it in the Windows program, or run `python xymwk.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python xymwk.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Many measurement tasks are simplified if one can express the location of various part features in x-y coordinates.  A handy technique for establishing x-y coordinates involves using a surface plate and a height gauge.  Clamp the part to a precision 90 degree angle plate.  Using the height gauge, measure the height of various part features to establish the x coordinates for each feature.  Rotate the angle plate (and attached part) through 90 degrees and measure the same part features to establish the y coordinates for each feature.

Obviously, the x-y coordinates so obtained for each feature will be referenced to the surface plate.  Generally this is not the most convenient reference for checking dimensions or calculating functions of the coordinates (e.g. feature to feature spacing, angles, etc.)

That's where this program becomes useful.  Enter the raw data measured with the height gauge into the data file.  Now, using the program, you can perform a number of useful operations on the data.

Reference

Select this option from the menu.  You will be instructed to select a reference point.  When you do, the selected point becomes the origin of the x-y coordinate system and all the other points are referenced to it.

Align

You pick two points.  The first becomes the origin of the x-y coordinates as above.  Then the coordinate system is rotated so that the second point picked lies on the x-axis.

Distance

By selecting any two points the program will report the distance between them. You can accomplish the same thing by making one of the points the origin. Then the radius displayed for the second point is the distance separating them.

Pitch Circle

Select three points.  The program will calculate the radius and center of the circle that passes through all three points.

In all cases, the program displays the x and y coordinates in the current coordinate system as well as the radius and angle to each of the points.  In standard mathematical notation, the angle is measured positive ccw from the current x-axis.  Radius is, of course, measured relative to the origin.

This program is so general that I won't attempt to give examples of why one might want to do all the operations listed above.  If you're comfortable with Cartesian coordinate systems you'll understand.  If not, it's worth doing a bit of studying.

The menu contains a Snap option.  This is "on" by default when the program begins but can be toggled by clicking on the menu entry.  When on, clicking anywhere near a point in the plot window will cause the program to select the nearest data point - the selection "snaps" to the nearest data point.  When off, the exact location of the mouse cursor is selected.

If you can think of other menu options that might be useful, let me know via email (mklotz@alum.mit.edu) and I'll consider adding them.
