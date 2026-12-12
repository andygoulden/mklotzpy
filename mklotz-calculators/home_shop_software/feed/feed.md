# Milling feed rate

Find speed, teeth, chip load or feed from the other three.

Spindle speed, number of teeth, chip load and feed rate are tied together. Fill in any three and leave
the one you want to find blank.

## How it works

`feed (in/min) = rpm × teeth × chip load`. Enter the feed either per minute or per revolution. If the
speed is the unknown, the feed must be per minute.

![Milling cutter and feed](feed.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Speed | 500 rpm | `speed` |
| Number of cutting edges | 4 teeth | `edges` |
| Chip load | 0.002 in/edge | `load` |
| Feed | (blank) | `ipm` |
| or Feed | (blank) | `ipr` |

## Example

With the starting values above:

```text
Speed         = 500 rpm
Cutting edges = 4
Chip load     = 0.0020 in/edge
Feed          = 4.0000 in/min
              = 0.0080 in/rev
```

## Running it

Choose it in the Windows program, or run `python feed.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python feed.py name=value`.
