# Soddy circles

The circles that touch three mutually touching circles, outside and in the gap.

Given three circles that all touch each other, find the circle that just surrounds them (the outer Soddy circle)
and the small one that fits in the gap between them (the inner Soddy circle). Use it with PLUG to find the size
of hole that any three pins will fit.

## How it works

Descartes' circle theorem relates the curvatures `k = 1/r` of four touching circles:
`(k1 + k2 + k3 + k4)² = 2 (k1² + k2² + k3² + k4²)`. Frederick Soddy rediscovered it in 1936 and published it as a poem.

![Soddy circles](soddy.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of first circle | 0.245 | `d1` |
| Diameter of second circle | 0.249 | `d2` |
| Diameter of third circle | 0.253 | `d3` |

## Example

With the starting values above:

```text
Diameter of outer Soddy circle = 0.5366004
Diameter of inner Soddy circle = 0.0385147
```

## Running it

Choose it in the Windows program, or run `python soddy.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python soddy.py name=value`.
