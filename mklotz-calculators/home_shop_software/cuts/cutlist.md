# Cutting list - longest piece first

Cut parts from standard lengths with minimum waste (Mike Graham's method).

Mike Graham's answer to the same problem as CUTS: cut a list of parts from standard lengths with
little waste. It is often better than CUTS and is never slow.

The first line of the data is the standard length. Each following line is `quantity, length`.

## How it works

CUTS picks the best pieces for each bar. This method works the other way round: it takes the pieces
from longest to shortest and cuts each one from the shortest offcut it will fit, starting a new bar
only when it must. Computer scientists call this *best-fit decreasing*.

![Cutting plan](cutlist.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Standard length, then quantity, length | data in `CUTS.DAT` | `data` |

## Example

With the starting values above:

```text
Standard lengths needed              = 12
Waste                                = 5.250
Number of pieces                     = 51
Total length of pieces               = 66.750
Theoretical minimum standard lengths = 12
Theoretical minimum waste            = 5.250

Bar  Cut these pieces                                  Left over
---  ------------------------------------------------  ---------
  1  2.55, 2.55, 0.9                                       0.000
  2  2.55, 2.55, 0.9                                       0.000
  3  2.55, 2.55, 0.9                                       0.000
  4  2.55, 1.95, 1.35                                      0.150
  5  1.95, 1.95, 1.95                                      0.150
  6  1.95, 1.95, 1.95                                      0.150
  7  1.95, 1.65, 1.65, 0.6                                 0.150
  8  1.65, 1.65, 1.65, 0.9                                 0.150
  9  1.65, 1.35, 1.35, 1.35                                0.300
 10  1.35, 0.9, 0.9, 0.9, 0.9, 0.6, 0.45                   0.000
 11  0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6      0.000
 12  0.45, 0.45, 0.45, 0.45                                4.200
```

## Running it

Choose it in the Windows program, or run `python cutlist.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cutlist.py name=value`.
