# Rotary table divisions

A table of rotary-table angles for any number of divisions.

A table of rotary-table settings for any number of divisions, in decimal degrees and in degrees, minutes and seconds. Print it
and tick off each cut as you make it.

## How it works

Division `k` of `N` is at `360 k / N` degrees. Each figure is calculated afresh, so rounding errors do not build up.

![13 divisions](rotary.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of divisions | 13 | `n` |

## Example

With the starting values above:

```text
Angle between divisions = 27.6923 deg
                        = 27° 41' 32"

Rotary table settings
Division  Decimal deg  Deg  Min  Sec
--------  -----------  ---  ---  ---
       0       0.0000    0    0    0
       1      27.6923   27   41   32
       2      55.3846   55   23    5
       3      83.0769   83    4   37
       4     110.7692  110   46    9
       5     138.4615  138   27   42
       6     166.1538  166    9   14
       7     193.8462  193   50   46
       8     221.5385  221   32   18
       9     249.2308  249   13   51
      10     276.9231  276   55   23
      11     304.6154  304   36   55
      12     332.3077  332   18   28
      13     360.0000    0    0    0
```

## Running it

Choose it in the Windows program, or run `python rotary.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python rotary.py name=value`.
