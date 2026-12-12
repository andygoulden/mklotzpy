# Polygonal tenon

Depth of cut for milling a square, hex or other tenon on round stock.

Mill a square, hexagonal or other regular tenon on the end of round stock held in an indexing fixture. Touch the cutter on the stock, lower it by the
depth of cut, mill a flat, index and repeat.

Tenons with an even number of sides are sized across the flats. With an odd number there are no opposite flats, so give the diameter
of the circle round the corners instead. A five-sided one makes a key for tamper-proof screws.

## How it works

`depth = stock radius - distance from centre to flat`, where that distance is half the size across flats, or
`(corner circle / 2) cos(180/N)`.

![End view of tenon](tenon.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of stock | 0.5 | `ds` |
| Number of sides on tenon | 5 | `n` |
| Distance across flats *(not always shown)* | 0.25 | `daf` |
| Diameter of circle round the corners | 0.25 | `dc` |

## Example

With the starting values above:

```text
Depth of cut                            = 0.1489
Angle between flats                     = 72.00 deg
Circle through tenon corners (diameter) = 0.2500
Width of each flat                      = 0.1469
```

## Running it

Choose it in the Windows program, or run `python tenon.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python tenon.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

A common metal work operation involves cutting a regular polygonal tenon on the end of a shaft.  Most frequently, the tenon is square or hexagonal.

I generally do this by mounting the cylindrical stock in a Spindex on the milling machine.  Zero the cutter against the stock surface, then lower it by the required depth-of-cut (doc).  Take a cut, rotate the Spindex by the required angle, cut and repeat these operations until the tenon is formed.

Calculating the required doc when the tenon has an even number of sides is relatively straight-forward but recently I wanted to make a pentagonal tenon to serve as an "Allen key" to remove some tamper-proof bolts. Tenons with an even number of sides are easily specified by the "across flats" measurment but, with an odd number of sides that's not easily done with accuracy.  A better procedure is to specify the diameter of the circle that just circumscribes the required tenon polygon.  Formulas that relate diameter of inscribed and circumscribed circles to other properties of regular polygons are available in most mathematics handbooks.

The program will calculate the required doc (and Spindex rotation angle) given the size of the stock, number of sides on the polygon, and either the distance across flats (for even sides) or diameter of circumscribing circle (for odd sides).  It does no checking for idiocy.  If you want to cut a 1" across flats hexagon on a piece of 0.25" diameter stock, you need more help than any program can ever supply.
