# Eccentric turning - slotted tube

Outside diameter of a slotted tube that offsets work in a three-jaw chuck.

A neater way to turn eccentrics in a three-jaw chuck: slip the bar into a short piece of thick tube
with a slot cut in its wall, so that one chuck jaw passes through the slot and bears directly on the
work while the other two grip the tube.

## How it works

With bar radius `R`, offset `e` and `r = R - e`, the tube's outside diameter must be
`2 sqrt(7 R² - 9 R r + 3 r²)`. The bore of the tube is the diameter of the bar. One jaw touches the bar and
the other two touch the tube, so all three are at the same distance from the offset centre.

![Slotted tube in a three-jaw chuck](eccentub.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of parent stock | 1 in | `D` |
| Required eccentric offset | 0.1 in | `e` |

## Example

With the starting values above:

```text
Outside diameter of tube = 1.3115 in
Bore of tube             = 1.0000 in
Wall thickness           = 0.1557 in
```

## Running it

Choose it in the Windows program, or run `python eccentub.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python eccentub.py name=value`.
