# Bucket calibration

Where to mark a tapered bucket so that it measures equal volumes.

Turn a bucket into a measuring vessel: find how far up the sloping side to make marks that divide the
volume into equal parts.

## How it works

A bucket is a frustum of a cone with volume `π h (r² + r R + R²) / 3`. For each fraction of that
volume the height is found directly from `r(h) = r + k h`, then converted to a distance measured
along the slanting side, which is where the mark is made. (The original program hunted for the height
in small steps, so its last decimal place can differ slightly from this exact solution.)

![Marks on the side of the bucket](bucket.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of bucket big end | 4 | `db` |
| Diameter of bucket small end | 3 | `ds` |
| Slant height of bucket | 6 | `sh` |
| Divide volume into how many parts | 4 | `n` |

## Example

With the starting values above:

```text
Total volume of bucket = 57.917 cubic units
Vertical height        = 5.979

Marks, measured from the bottom
Fraction  Volume  Slant height  Vertical height
--------  ------  ------------  ---------------
1/4       14.479         1.857            1.851
2/4       28.959         3.420            3.408
3/4       43.438         4.783            4.766
4/4       57.917         6.000            5.979
```

## Running it

Choose it in the Windows program, or run `python bucket.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python bucket.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Seems like whenever I want to measure or mix something, all the available containers are bucket shaped.  By bucket shaped I mean shaped like a frustrum of a cone - the figure that remains if you slice the pointy end of a cone off with a cut parallel to the base of the cone.

Cylindrical containers are better.  Since their cross-section is constant over their length, they can be divided into n parts easily just by marking off n divisions on their height.  You can't do that with buckets because the cross-section varies with height.

Moreover, all the mathematical formulas for a frustrum use the height measured vertically from the base, not the slant height measured along the sloping side of the container.

Wouldn't it be nice to know what slant heights to mark off to divide a bucket shaped container into n parts?  That's exactly what BUCKET calculates.

Note that no units are called out for the input dimensions.  The calculations are valid for any (consistent) set of length units and the volume will be in units of the cube of the length unit.

Note that, if the bucket has substantial wall thickness, the measurements should be made on the inside of the bucket for accuracy since the wall thickness is not accounted for in the calculations.
