# Gears for a ratio - one pair

Find one pair of gears, of any size within limits, that gives a ratio.

Find a single pair of gears for a given ratio, when you are free to make or buy gears of any size
between two limits. For two pairs use GEARF2, and for more use GEARFIND.

## How it works

Every pair of tooth counts in the range is tried. The ratio is first gear : second gear.

![Best pair](gearf1.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Desired ratio | 2.54 | `ratio` |
| Allowable ratio error | 0.5 % | `err` |
| Minimum number of gear teeth | 15 | `gmin` |
| Maximum number of gear teeth | 100 | `gmax` |

## Example

With the starting values above:

```text
Desired ratio                = 2.540000
Solutions found              = 18
Best gears (driver : driven) = 94:37
Ratio they give              = 2.540541
Error                        = 0.021281 %

1 pair of gears
Gears     Ratio  Error %
-----  --------  ---------
94:37  2.540541  +0.021281
66:26  2.538462  -0.060569
99:39  2.538462  -0.060569
61:24  2.541667  +0.065617
89:35  2.542857  +0.112486
71:28  2.535714  -0.168729
56:22  2.545455  +0.214746
84:33  2.545455  +0.214746
38:15  2.533333  -0.262467
76:30  2.533333  -0.262467
79:31  2.548387  +0.330201
81:32  2.531250  -0.344488
51:20  2.550000  +0.393701
43:17  2.529412  -0.416860
86:34  2.529412  -0.416860
74:29  2.551724  +0.461580
91:36  2.527778  -0.481190
97:38  2.552632  +0.497306
```

## Running it

Choose it in the Windows program, or run `python gearf1.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gearf1.py name=value`.
