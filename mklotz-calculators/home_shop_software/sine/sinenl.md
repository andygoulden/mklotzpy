# Sine bar from two touching cylinders

Diameter of a smaller cylinder that sets a small angle beside a larger one.

"We don't need no steenkin' links." Lay two cylinders of slightly different diameters side by side, touching, and a plate across them
lies at a fixed small angle. Make the larger cylinder from stock you have, and turn the smaller to the size
given here.

## How it works

`d1 / d2 = (1 - sin(angle/2)) / (1 + sin(angle/2))`

![Touching cylinders on a flat surface](sinenl.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Diameter of larger cylinder | 0.75 in | `d2` |
| Desired angle | 1.5 deg | `ang` |

## Example

With the starting values above:

```text
Diameter of smaller cylinder = 0.7306 in
Distance between centres     = 0.7403 in
```

## Running it

Choose it in the Windows program, or run `python sinenl.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python sinenl.py name=value`.
