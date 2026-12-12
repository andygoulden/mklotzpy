# Two-plate angular vernier

Divide a circle with two drilled plates and a pin.

Divide a circle into many parts with two drilled plates and a pin. One plate is fixed, and the other turns on the same centre with the work. Because
the plates have different numbers of holes, lining up different pairs of holes gives many more positions than there are holes: 360 divisions need a
36-hole plate and a 40-hole plate.

The table says which pair to pin for each division. Holes in one plate are lettered (A-Z, then a-z, then A' and so on) and those in the
other are numbered. Start with A and 1 aligned. Change *Show division* to see any position on the drawing.

## How it works

The plates have `n1` and `n2` holes with `1/n1 - 1/n2 = 1/N`, as nearly as whole numbers allow, so that every one of the `N` divisions can be reached. Of
all such pairs, the one with the fewest holes is chosen. Not every hole in the lettered plate is actually used, so the number you need to drill is
also given.

![Division 1: pin B to 2](vernier.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of divisions required | 360 | `n` |
| Show division | 1 | `show` |

## Example

With the starting values above:

```text
Factors                               = 360 = 2^3 · 3^2 · 5
Holes in lettered plate               = 36
Holes in numbered plate               = 40
Holes actually needed, lettered plate = 9
Holes actually needed, numbered plate = 40
Reverse direction                     = read the list backwards

Settings
Division  Angle (deg)  Holes to align
--------  -----------  --------------
       0       0.0000  A1
       1       1.0000  B2
       2       2.0000  C3
       3       3.0000  D4
       4       4.0000  E5
       5       5.0000  F6
       6       6.0000  G7
       7       7.0000  H8
       8       8.0000  I9
       9       9.0000  A40
      10      10.0000  B1
      11      11.0000  C2
      12      12.0000  D3
      13      13.0000  E4
      14      14.0000  F5
      15      15.0000  G6
      16      16.0000  H7
      17      17.0000  I8
      18      18.0000  A39
      19      19.0000  B40
      20      20.0000  C1
      21      21.0000  D2
      22      22.0000  E3
      23      23.0000  F4
      24      24.0000  G5
      25      25.0000  H6
      26      26.0000  I7
      27      27.0000  A38
      28      28.0000  B39
      29      29.0000  C40
...
```

## Running it

Choose it in the Windows program, or run `python vernier.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python vernier.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

For less than super-critical applications, one of the easiest way to divide a circle into N parts is to make a two plate vernier.  Suppose you need N=12 divisions.  Imagine two circular plates, one with three equally spaced holes and the other with four equally spaced holes.  Now if one of these plates is held fixed and the other is rotated so that various combinations of the holes in the two plates come into alignment, each of the twelve divisions (30 degrees) of the workpiece attached to the movable plate can be achieved. In this simple case, we would need to drill only seven holes whereas a single plate would need twelve holes - not a major saving but consider that we can get 360 divisions by drilling only 76 holes.

The advantages of two-plate verniers:

### Fewer holes to drill

```text
Since there are fewer holes to drill, the required plates
can be smaller - making for a more compact structure.

Once you have a collection of same sized plates, you may get
lucky and already have one of the plates you need for some
dividing project.
```

The disadvantages:

```text
Deciding which combination of plates to use can be
mathematically tedious.

Deciding which holes to align to achieve a given angular
placement can be confusing - mistakes are VERY easy.

For good accuracy, you may still need some dividing equipment
to space out the holes in the plates.  In an emergency however,
you can mark out the plates by hand.  To divide a circle of
diameter D into N divisions, set your dividers to a length of
D*SIN(180/N) and mark off the circumference.
```

This program computes the best two plate vernier combination for the input number of subdivisions of a circle. When a two plate combination is possible, the combination that requires drilling the minimum number of holes consistent with obtaining the required number of subdivisions is found.  It may happen that the best combination involves drilling *more* holes than would be required for a single plate.  This is detected and the user is alerted to make the simpler single plate.

When found, the hole pairs needed to obtain each subdivision are printed in sequential order and written to a data file that you can print for reference. The lettered holes are labeled first with the upper case alphabet and then with the lower case alphabet.  If more than 52 holes are required in the lettered plate, primes (') are used as indicators.

The limit on the number of subdivisions is 4,294,967,295 but, unless you have an unnatural affection for your drill press, you'll never get anywhere near that number.
