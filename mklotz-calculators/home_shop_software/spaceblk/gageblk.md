# Gauge blocks from an 81-piece set

Fewest standard gauge blocks that make a given height.

Choose gauge blocks from the standard 81-piece inch set to make a given height.

The set contains 0.1001 - 0.1009 by 0.0001, 0.101 - 0.149 by 0.001, 0.050 - 0.950 by 0.050, and 1, 2, 3 and 4 inches.

## How it works

Marv's program took away the ten-thousandths, then the thousandths, and so on. This version finds the combination that uses the *fewest*
blocks, which also finds some small heights the original could not. For your own set of blocks, use SPACEBLK.

![The stack](gageblk.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Required spacer size | 3.6742 in | `x` |

## Example

With the starting values above:

```text
Gauge blocks (81-piece set) = 3 + 0.45 + 0.124 + 0.1002
Total of blocks             = 3.6742 in

Blocks, largest first
 Block  Remaining
------  ---------
3.0000     0.6742
0.4500     0.2242
0.1240     0.1002
0.1002     0.0000
```

## Running it

Choose it in the Windows program, or run `python gageblk.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gageblk.py name=value`.
