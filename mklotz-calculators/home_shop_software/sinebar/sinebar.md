# Sine bar stack

Stack height and gauge blocks for setting a sine bar.

The height of stack needed to set a sine bar to an angle, with the gauge blocks to build it. It also shows how
sensitive the angle is to small errors. Inch blocks are assumed for the block list; the stack height itself is in whatever units you use for
the sine bar's length.

## How it works

`stack = roll distance × sin(angle)`. As the angle nears 90° the setting becomes very sensitive, so for steep angles set
the complement instead. The fewest possible blocks from a standard 81-piece inch set are chosen.

![Sine bar setting](sinebar.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Distance between sine bar rolls | 5 | `roll` |
| Enter angle as | Decimal degrees<br>*choices: Decimal degrees (`d`), Degrees, minutes, seconds (`x`)* | `mode` |
| Angle | 4.9346814 deg | `deg` |
| Degrees *(not always shown)* | 30 deg | `dd` |
| Minutes *(not always shown)* | 7 min | `mm` |
| Seconds *(not always shown)* | 30 sec | `ss` |

## Example

With the starting values above:

```text
Stack height                                = 0.430100
Angle                                       = 4.934681 deg
                                            = 4° 56' 05"
Angle error for .001 error in stack height  = 0.011502 deg
Angle error for .001 error in roll distance = 0.000989 deg
Gauge blocks (81-piece set)                 = 0.2 + 0.13 + 0.1001
Total of blocks                             = 0.4301 in
```

## Running it

Choose it in the Windows program, or run `python sinebar.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python sinebar.py name=value`.
