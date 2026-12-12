# Dividing head - plates required

Hole circles needed to index every number of divisions up to a limit.

Which hole circles must you own, or make, to be able to index every number of divisions up to some
limit? Useful when making a dividing head or shopping for plates.

## How it works

For each number of divisions the leftover fraction of a crank turn is reduced to its lowest terms, and
its denominator is the smallest circle that will do. A circle can be left out when another one on the
list is a multiple of it.

![Circles needed, shown as rings of holes](dplates.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Dividing head worm gear ratio | 40 | `ratio` |
| Maximum number of divisions needed | 50 | `n` |

## Example

With the starting values above:

```text
Number of hole circles needed = 17

Hole circles required for all divisions up to 50
------------------------------------------------
4, 5, 6, 17, 19, 21, 23, 27, 29, 31, 33, 37
39, 41, 43, 47, 49
```

## Running it

Choose it in the Windows program, or run `python dplates.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python dplates.py name=value`.
