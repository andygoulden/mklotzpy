# Spherical triangle

Solve a triangle on a sphere from any three of its sides and angles.

Solve a triangle drawn on the surface of a sphere, as in navigation, astronomy and compound angles. All six parts are angles: the *sides* are measured by the angle they span at the centre
of the sphere. Enter any three of the six and leave the others blank.

Some sets of three describe two different triangles, in which case both are given.

## How it works

The spherical law of cosines solves triangles where three sides, or two sides and the angle between them, are known. Every spherical triangle has a "polar" twin, whose sides are 180° minus its
angles, and that turns the other cases into these ones.

To turn a side into a distance, multiply it by `PI/180` and by the radius of the sphere.

![The triangle on its sphere](sphere.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Side 1 | 60 deg | `s1` |
| Side 2 | 70 deg | `s2` |
| Side 3 | 80 deg | `s3` |
| Angle opposite side 1 | (blank) | `a1` |
| Angle opposite side 2 | (blank) | `a2` |
| Angle opposite side 3 | (blank) | `a3` |

## Example

With the starting values above:

```text
Side 1                = 60.0000 deg
Side 2                = 70.0000 deg
Side 3                = 80.0000 deg
Angle opposite side 1 = 61.5677 deg
Angle opposite side 2 = 72.5892 deg
Angle opposite side 3 = 89.8143 deg
Area of triangle      = 0.767442 × (radius of sphere)²
```

## Running it

Choose it in the Windows program, or run `python sphere.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python sphere.py name=value`.
