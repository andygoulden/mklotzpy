# Sag of a hanging cable

Droop and length of a chain or cable hung between two supports.

A chain or cable hung between two points at the same level takes up a curve called a catenary. Find how far it droops and how long it is from its tension, its weight and the distance
between the supports. It is handy for judging the sag in a tape measure, a stretched wire or a power line.

## How it works

With tension `T` at the lowest point and weight `w` per foot, the curve's parameter is `a = T / w`. For a span `L`:

* droop = `a (cosh(L / 2a) - 1)`
* length = `2 a sinh(L / 2a)`

![Shape of the cable](catenary.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Tension in cable | 0.67442707 lbf | `t` |
| Cable weight per unit length | 0.00044091 lb/ft | `w` |
| Straight-line distance between supports | 1.6404199 ft | `d` |

## Example

With the starting values above:

```text
Droop at centre of span           = 0.000219905 ft  =  0.00263886 in
Cable length                      = 1.640420027 ft
Extra length over a straight line = 7.86111e-08 ft  =  9.43333e-07 in
Tension at the supports           = 0.674427 lbf
Slope at the supports             = 0.0307 deg
```

## Running it

Choose it in the Windows program, or run `python catenary.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python catenary.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

A catenary (name derived from the Latin word for chain) is the shape assumed by an flexible, non-extensible chain or cable hung from two points under the influence of gravity.

This program allows one to compute the droop at the middle of the chain and the total length of the chain as a function of the support separation, the chain tension and the chain weight per unit length.
