# Sine-bar style protractor

Set or read a hinged protractor with a caliper across two pins.

A protractor with the accuracy of a sine bar. Two bars are hinged together and each carries a precision pin at the
same radius from the hinge. Measure between the pins with a caliper to find the angle, or set the caliper to
set an angle.

## How it works

With pins of diameter `d` at radius `R`, and a gap `g` between them when the bars are closed:

* angle between pins when closed: `Z = 2 asin((d + g) / 2R)`
* protractor angle for a gap `D`: `2 asin((d + D) / 2R) - Z`

![Hinged protractor](protrac.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Radius on which pins are mounted | 3 in | `r` |
| Pin diameter | 0.25 in | `d` |
| Gap between pins when closed | 0.22 in | `delta` |
| Find | Angle from gap between pins<br>*choices: Angle from gap between pins (`a`), Gap between pins from angle (`d`)* | `find` |
| Gap between pins | 1 in | `D` |
| Angle *(not always shown)* | 15 deg | `theta` |

## Example

With the starting values above:

```text
Protractor angle                          = 15.0639 deg
                                          = 15° 03' 50"
Gap between pins                          = 1.0000 in
Measurement over the pins                 = 1.5000 in
Angle between pins when closed            = 8.9855 deg
Angle error for 0.001 in error in the gap = 0.0195 deg
```

## Running it

Choose it in the Windows program, or run `python protrac.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python protrac.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

A sinebar is the preferred way to accurately set or measure an angle.  On the other hand, a protractor is a very handy tool in a number of applications - not only metalworking but woodworking as well.  Wouldn't it be nice if we could combine the accuracy of the sinebar approach with the convenience of the protractor?

As an experiment, I tried doing this and it worked out well for my purposes. Some of you may want to explore the idea further and the included program will be helpful if you do.

I hinged two bars together with an offset, half-lap hinge such that when fully "closed" the edges of the two bars were parallel and in contact along their length.  With this sort of hinge, the measuring surfaces of the two bars are always in the same plane - unlike the case where two bars are hinged together by simply drilling a hole through both and dropping in a hinge pin.

```text
 _   _           _         _
| | | |         | |      / /
 .   .           .      .
| | | |         | |   / /
| | | |         | |  / /
|    o|         |    o          o =  half-lap hinge pivot
 -----           -----
closed          partially opened
```

I made a high quality hinge consisting of reamed holes in the bars with a close fitting pin that had a protruding threaded section.  A lock nut on the threaded part clamps the two (half-lapped) bars together when tightened.  The hinge pin is also centerdrilled so that locating the hinge axis with a center finder is done easily.

At a fixed radius from the hinge axis, I drilled the bars and mounted two precision pins - denoted by the '.'s in the crude ascii diagram above. Although it's not clear from this crude diagram the distance from the hinge axis to the center of *each* pin is the *same* (known) radius.  The included protrac.jpg diagram will make this clearer.

Now, the idea is that, by measuring the distance between the two pins (say with a vernier caliper) we can set or calculate the angle formed between the two bars.  The process is analogous to hinging a sinebar in the middle and setting the included angle by adjusting the distance between the two sinebar rolls.

On my experimental model the pin diameter was small enough (i.e., less than the bar width) that the pins did not touch when the protractor is fully closed.  At a zero angle, there is a finite gap between the two pins.  This gap must be accounted for in the calculations.

![Marv's original drawing](protrac.png)
