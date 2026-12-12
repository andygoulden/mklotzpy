# Belt length - two pulleys

Belt length, wrap angles and span for two pulleys and a flat belt.

Quick belt-length calculation for the everyday case of two pulleys and an open flat belt.

The belt consists of two straight spans and an arc on each pulley. The larger pulley is wrapped by
more than half a turn and the smaller one by less. No allowance is made for belt thickness or for the
pitch line of a V-belt.

![Open flat belt](qbelt.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of smaller pulley | 2 | `d1` |
| Diameter of larger pulley | 6 | `d2` |
| Separation between pulley centres | 6 | `sep` |

## Example

With the starting values above:

```text
Belt length               = 25.239
Belt span between pulleys = 5.657

Smaller pulley
--------------
Diameter                  = 2.000
Wrap angle                = 141.06 deg
Wrap length               = 2.462

Larger pulley
-------------
Diameter                  = 6.000
Wrap angle                = 218.94 deg
Wrap length               = 11.464
```

## Running it

Choose it in the Windows program, or run `python qbelt.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python qbelt.py name=value`.
