# Gears for a ratio - two pairs

Find two pairs of gears, of any size within limits, that give a ratio.

Find two pairs of gears for an awkward ratio, when you are free to make or buy gears of any size
between two limits. The default values come from a builder who needed a ratio of 1.9945 for an orrery.

## How it works

The original chose the first pair and used continued fractions to find the second, which could miss
some trains. This version finds them all, each listed once whatever order its gears are in.

![Best train](gearf2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Desired ratio | 1.9945 | `ratio` |
| Allowable ratio error | 0.01 % | `err` |
| Minimum number of gear teeth | 16 | `gmin` |
| Maximum number of gear teeth | 40 | `gmax` |

## Example

With the starting values above:

```text
Desired ratio                = 1.994500
Solutions found              = 14
Best gears (driver : driven) = 33:21  33:26
Ratio they give              = 1.994505
Error                        = 0.000275 %

Two pairs of gears
Gears            Ratio  Error %
------------  --------  ---------
33:21  33:26  1.994505  +0.000275
31:16  35:34  1.994485  -0.000737
31:17  35:32  1.994485  -0.000737
18:19  40:19  1.994460  -0.002014
20:19  36:19  1.994460  -0.002014
24:19  30:19  1.994460  -0.002014
36:19  40:38  1.994460  -0.002014
18:16  39:22  1.994318  -0.009116
26:16  27:22  1.994318  -0.009116
27:16  39:33  1.994318  -0.009116
27:22  39:24  1.994318  -0.009116
36:22  39:32  1.994318  -0.009116
35:18  40:39  1.994302  -0.009928
35:26  40:27  1.994302  -0.009928
```

## Running it

Choose it in the Windows program, or run `python gearf2.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gearf2.py name=value`.
