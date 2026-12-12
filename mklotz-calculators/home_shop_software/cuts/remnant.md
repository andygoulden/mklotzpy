# Cutting list - from offcuts

Plan how to cut parts from a collection of random-length remnants, allowing for saw kerf.

Like CUTLIST, but for the rack of odd-length offcuts you already have rather than new standard
lengths. It also allows for the width of the saw cut.

The data holds the saw kerf, then the offcuts as `quantity, length`, then a line with `0,0`, then the
pieces you need as `quantity, length`.

## How it works

The pieces are taken from longest to shortest and each is cut from the shortest offcut that will take
it plus one saw cut.

![Cutting plan for remnants](remnant.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Kerf; remnants; 0,0; pieces (quantity, length) | data in `REMNANT.DAT` | `data` |

## Example

With the starting values above:

```text
Pieces assigned                = 42 of 42
Total length of remnants       = 56.000
Total length of pieces needed  = 50.700
Kerf waste                     = 1.260
Drop waste (offcuts remaining) = 4.040
Kerf + drop waste              = 5.300

Remnant  Cut these pieces                                                  Kerf   Drop
-------  ---------------------------------------------------------------  -----  -----
 10.000  0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.45, 0.45, 0.45, 0.45, 0.45  0.360  3.190
  7.000  1.65, 0.9, 0.9, 0.9, 0.9, 0.9, 0.6                               0.210  0.040
  5.000  1.95, 1.65, 0.9                                                  0.090  0.410
  5.000  1.65, 1.65, 0.9, 0.6                                             0.120  0.080
  5.000  1.65, 1.65, 0.9, 0.6                                             0.120  0.080
  4.000  2.55, 1.35                                                       0.060  0.040
  4.000  2.55, 1.35                                                       0.060  0.040
  4.000  2.55, 1.35                                                       0.060  0.040
  4.000  2.55, 1.35                                                       0.060  0.040
  4.000  2.55, 1.35                                                       0.060  0.040
  4.000  1.95, 1.95                                                       0.060  0.040
```

## Running it

Choose it in the Windows program, or run `python remnant.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python remnant.py name=value`.
