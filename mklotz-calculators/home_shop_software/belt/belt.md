# Belt length - any number of pulleys

Flat belt length, wrap angles and spans for an arbitrary arrangement of pulleys and idlers.

Length of a flat belt that runs round any arrangement of pulleys, including idlers that press on the
outside of the belt.

List the pulleys in **counter-clockwise order around the belt path**, one per line:

`x, y, diameter, flag` - the flag is `1` if the pulley is inside the belt loop and `-1` if it is
outside (an idler).

## How it works

Each straight span is the common tangent of two neighbouring circles: an outside tangent when both
pulleys are on the same side of the belt and a crossed tangent when they are not. The change of
belt direction at each pulley gives its wrap angle, and the belt length is the sum of the spans and
the wrapped arcs. A pulley that comes out with a negative wrap is not touched by the belt, so the
belt may go slack there.

![Belt path](belt.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Pulleys: x, y, diameter, flag | data in `BELT.DAT` | `pulleys` |

## Example

With the starting values above:

```text
Total belt length = 11.410
WARNING: Negative wrap at pulley 6 - the belt may go slack there.

No       x       y   Diam  Side     Wrap deg  Wrap length  Span to next
--  ------  ------  -----  -------  --------  -----------  ------------
 1  -2.360   0.465  0.250  inside      136.5        0.298         2.896
 2   0.325  -0.620  0.250  inside      202.9        0.443         0.315
 3   0.000   0.000  1.000  outside     222.9        1.945         0.366
 4   0.690   0.220  0.250  inside      126.8        0.277         1.092
 5   0.540   1.330  0.750  inside      116.4        0.762         1.565
 6  -1.100   1.230  0.250  outside      -0.3       -0.001         1.453
```

## Running it

Choose it in the Windows program, or run `python belt.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python belt.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

I was designing a flat belt power transmission system that used several pulleys and needed to calculate the required belt length as well as the required sizes for some cone pulleys that used an existing belt to obtain a selection of operating speeds.

BELT allows one to enter (via the ASCII data file) the x,y locations of the pulleys (as many as 200) and their diameters and then attempts to calculate the belt length needed.  If any pulleys overlap (presumably due to user input error!) it will note that fact and exit.  If any of the pulleys are "slack" (i.e., not contacted by the belt), it will note that error as well. Instructions for how to enter the data are given in the sample data file.

If you have only two pulleys, it may be simpler and faster to use QBELT, although two pulley problems can be solved using BELT.  QBELT doesn't require a data file - all input is done directly on the screen.

PULLEY is used to calculate the size of the second pulley in a two pulley system when the belt length and pulley separation is already known. PULLEY searchs for the unknown pulley diameter in the range between a tenth and ten times the diameter of the known pulley with an accuracy controlled by user input.  It's rare for pulley diameters to exceed a factor of ten in relative size but, if that's required, contact me.

Note that all the programs assume a flat belt system so no allowance is made for the pitch diameter of the pulley, as would be necessary in the case of V-belt pulleys.  Also, remember to use consistent units when specifying dimensions (location, diameter, length, etc.).  The programs don't presume the units used so they will work with any measurement system so long as the units input are consistent.
