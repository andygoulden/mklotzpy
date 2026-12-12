# Pulley size for a given belt

Diameter of the second pulley when belt length and centre distance are fixed.

Find the size of the second pulley when the belt length, the centre distance and the first pulley are
already fixed - the situation when making stepped (cone) pulleys that must all suit one belt.

The original program searched between one tenth and ten times the known pulley, to an accuracy you
typed in. This version solves the same belt-length equation to full precision.

![Open flat belt](pulley.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of known pulley | 1.4 | `d1` |
| Separation between pulley centres | 2.5 | `sep` |
| Belt length | 8.21 | `length` |

## Example

With the starting values above:

```text
Diameter of second pulley = 0.603
Belt length               = 8.210
Belt span between pulleys = 2.468

Known pulley
------------
Diameter                  = 1.400
Wrap angle                = 198.34 deg
Wrap length               = 2.423

Calculated pulley
-----------------
Diameter                  = 0.603
Wrap angle                = 161.66 deg
Wrap length               = 0.851
```

## Running it

Choose it in the Windows program, or run `python pulley.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python pulley.py name=value`.
