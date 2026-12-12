# Bend allowance

Extra length of metal to allow for a bend in thick material.

How much flat metal is used up in a bend. When sheet or bar of real thickness is bent, the outside
stretches and the inside compresses; only a line somewhere inside the thickness (the neutral axis)
keeps its length. Cut the blank to the sum of the straight parts plus the allowance given here.

## How it works

Allowance = bend angle (radians) × (inside radius + distance to the neutral axis). The distance is
taken as a fraction of the thickness `T` that depends on how sharp the bend is:

| Inside radius | Neutral axis at |
|---|---|
| less than 2 T | 0.333 T |
| 2 T to 4 T | 0.4 T |
| more than 4 T | 0.5 T |

![Bend allowance](bend.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Thickness of material | 0.125 in | `t` |
| Inside radius of bend | 3 in | `r` |
| Angle of bend | 180 deg | `ang` |

## Example

With the starting values above:

```text
Length of material needed for the bend        = 9.6211 in
Length of bend exterior                       = 9.8175 in
Length of bend interior                       = 9.4248 in
Neutral axis position (fraction of thickness) = 0.500
```

## Running it

Choose it in the Windows program, or run `python bend.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python bend.py name=value`.
