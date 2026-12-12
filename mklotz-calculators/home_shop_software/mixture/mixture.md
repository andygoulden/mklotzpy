# Mixtures and dilutions

Amounts and strengths when two solutions are mixed, or one is diluted.

Mix two solutions, or dilute one. Both strengths must be known (use 0% for water or another diluent). Then
enter any two of: amount of A, amount of B, amount of mixture and strength of mixture.

## How it works

`strength × amount` is conserved: `Cm (A + B) = Ca A + Cb B`.

Use the same kind of percentage throughout, by weight or by volume, and amounts in matching units. Volumes of
some liquids, such as alcohol and water, do not quite add up.

![Mixing A and B](mixture.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Strength of solution A | 10 % | `ca` |
| Strength of solution B | 0 % | `cb` |
| Amount of solution A | 1 | `va` |
| Amount of solution B | (blank) | `vb` |
| Amount of mixture | (blank) | `vm` |
| Strength of mixture | 2.5 % | `cm` |

## Example

With the starting values above:

```text
Amount of solution A (10%) = 1
Amount of solution B (0%)  = 3
Amount of mixture          = 4
Strength of mixture        = 2.5 %
Proportions A : B          = 1 : 3
```

## Running it

Choose it in the Windows program, or run `python mixture.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python mixture.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

MIXTURE allows one to calculate mixture variables and dilutions. Dilutions are treated as mixing a solution with another solution that has a 0% concentration of the active ingredient.

Several comments are in order.

First, concentrations should be specified in consistent percentages. If you specify the first concentration as Ca % (by volume) then it's only logical to specify the concentration of the second solution by volume.  If specifying concentrations by weight the same constraint of consistency applies.

Second the 'amounts' should have consistent units - with each other and with the concentrations specified.  If specifying concentration by volume then use a consistent set of volume units.  If by weight then use weight units.  The program indicates no 'amount' units in its answers - the appropriate unit is assumed to be the one you used in inputting data.

Third, the program makes no attempt to check for all the forms of idiocy possible with such a calculator - if you try to mix up a 50% solution by diluting a 10% reagent and get a stupid answer or the program hangs up, that's your problem, not mine.

On the other hand, if you find any legitimate errors, contact me at: mklotz@alum.mit.edu.
