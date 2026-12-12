# Chord length for dividing a circle

Divider setting that steps off a circle into equal parts.

Set your dividers to this distance and they will step round a circle in exactly the number of
divisions you want. Useful for marking out bolt holes, spokes or clock dials directly on the work.

## How it works

Each division subtends `360 / N` degrees at the centre, so the straight-line distance between
neighbouring points is `D × sin(180 / N)`.

![Stepping off a circle](chord.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of divisions | 5 | `n` |
| Diameter of circle | 1 | `d` |

## Example

With the starting values above:

```text
Chord length           = 0.5878
Angle of each division = 72.0000 deg
```

## Running it

Choose it in the Windows program, or run `python chord.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python chord.py name=value`.
