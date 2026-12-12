# Spur gear pair

Blank sizes, tooth dimensions and centre distance for two meshing spur gears.

Everything needed to cut a pair of spur gears: blank diameters, tooth depth, centre distance and so
on. The method follows John Cooper's article "Spur Gears and Pinions" in *Machinist's Workshop*,
April 1999, and the default values are the example from that article.

## How it works

With `N` teeth and diametral pitch `P` (teeth per inch of pitch diameter, or `25.4 / module`):

| Quantity | Formula |
|---|---|
| Outside diameter | (N + 2) / P |
| Pitch diameter | N / P |
| Addendum, dedendum | 1 / P, 1.2 / P |
| Circular pitch | π / P |
| Tooth thickness | 0.48 × circular pitch (allows some backlash) |
| Centre distance | half the sum of the pitch diameters |

![The pair in mesh](gear.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of teeth on gear 1 | 45 | `n1` |
| Number of teeth on gear 2 | 20 | `n2` |
| Diametral pitch (25.4/module) | 20 | `p` |
| Pressure angle | 20 deg | `phi` |

## Example

With the starting values above:

```text
Both gears
----------
Centre distance      = 1.6250 in = 41.2750 mm
Gear ratio           = 2.250000 : 1
Diametral pitch      = 20.0000
Module               = 1.2700 mm
Addendum             = 0.0500 in = 1.2700 mm
Dedendum             = 0.0600 in = 1.5240 mm
Whole depth          = 0.1100 in = 2.7940 mm
Circular pitch       = 0.1571 in = 3.9898 mm
Tooth thickness      = 0.0754 in = 1.9151 mm

Gear 1: 45 teeth
----------------
Outside diameter     = 2.3500 in = 59.6900 mm
Pitch diameter       = 2.2500 in = 57.1500 mm
Base circle radius   = 1.0572 in = 26.8517 mm
Tooth profile radius = 0.3848 in = 9.7732 mm

Gear 2: 20 teeth
----------------
Outside diameter     = 1.1000 in = 27.9400 mm
Pitch diameter       = 1.0000 in = 25.4000 mm
Base circle radius   = 0.4698 in = 11.9341 mm
Tooth profile radius = 0.1710 in = 4.3437 mm
```

## Running it

Choose it in the Windows program, or run `python gear.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gear.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

John Cooper wrote one of the best articles on homeshop gear making I've seen.  For those of you who haven't seen it yet, the reference is:

```text
"Spur Gears and Pinions" by John A. Cooper
"Machinist's Workshop", 4/99, Volume 12, Number 2, pg.8
```

I've never made a gear but I have several projects on the burner that require same and his article was so well written and complete that I'm encouraged to undertake what has always seemed a most challenging task.

John includes all the required calculations in his article and really nothing more seems to be required.  Despite his thoroughness, I thought it would be nice to write a program to implement the calculations.  Not only does the program simplify things and minimize errors, but it writes a nice data file that one can print and carry to the shop for reference.  It's another good example of the computer helping to save time and avoid mistakes.

Operation of the program should be self-explanatory.  It's programmed with a set of defaults that correspond to the example that John used in his article.  For those of you who may not completely comprehend all the values computed, John has provided a most explanatory diagram on pg. 11 of the article.  Your shop notebook should definitely contain a copy of this article!

```text
DP = diametral pitch = teeth/pitch diameter (in)
Mod(ule) = pitch diameter (mm)/teeth
```

Therefore:

```text
DP = 25.4/Mod
```
