# Pulley centre distance

Centre distance for two pulleys and a belt of known length.

Find the centre distance between two pulleys when the belt and both pulleys already exist.

The original program searched for the answer to an accuracy you typed in; this version solves for it
directly to full precision. The flat open belt length used is
`2 × span + R1 (π - 2φ) + R2 (π + 2φ)` with `sin φ = (R2 - R1) / C` and `span = sqrt(C² - (R2 - R1)²)`.

![Open flat belt](pcd.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of driver pulley | 1.4 | `d1` |
| Diameter of driven pulley | 0.603 | `d2` |
| Belt length | 8.21 | `length` |

## Example

With the starting values above:

```text
Pulley centre distance    = 2.500
Belt length               = 8.210
Belt span between pulleys = 2.468

Driver pulley
-------------
Diameter                  = 1.400
Wrap angle                = 198.34 deg
Wrap length               = 2.423

Driven pulley
-------------
Diameter                  = 0.603
Wrap angle                = 161.66 deg
Wrap length               = 0.851
```

## Running it

Choose it in the Windows program, or run `python pcd.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python pcd.py name=value`.
