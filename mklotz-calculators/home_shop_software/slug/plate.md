# Chain drilling a round plate

Ring of holes for cutting a disc out of flat stock.

Cut a round plate from flat stock by drilling a ring of nearly touching holes and breaking through the webs between them. This gives
the number of holes and where to drill them, leaving some metal outside the finished size for turning.

To cut a large *hole* instead, use SLUG.

## How it works

The holes are centred on a circle of diameter `plate + 2 × allowance + drill`. As many are fitted as will leave at least the
web you asked for, and the web is then adjusted so that they are evenly spaced.

![Chain-drilled plate](plate.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of final plate | 3 in | `d1` |
| Radial allowance for finish machining | 0.05 in | `h` |
| Drill diameter | 0.25 in | `dh` |
| Approximate web thickness | 0.05 in | `w` |

## Example

With the starting values above:

```text
Number of holes                          = 35
Diameter of drilling circle              = 3.350 in
Final web thickness                      = 0.050 in
Angle between adjacent holes             = 10.286 deg
Straight distance between adjacent holes = 0.300 in
```

## Running it

Choose it in the Windows program, or run `python plate.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python plate.py name=value`.
