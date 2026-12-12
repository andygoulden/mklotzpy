# Change gears for threading

Find change-gear trains that cut a wanted thread pitch from your own set of gears.

Choose lathe change gears to cut a thread that is not on the chart, or to get a particular feed, from
the gears you actually own.

The data block holds, in this order: the largest number of gear pairs to try, the pitch of your
leadscrew in threads per inch (several values if a quick-change box gives you a choice), a line with
`-1`, and then the tooth counts of your change gears.

## How it works

The train must make the leadscrew turn `leadscrew tpi / wanted tpi` times per spindle turn. Every set
of drivers and driven gears is tried and those inside the tolerance are listed, best first. In a pair
such as `20:50` the first gear is the driver. Pairs can be rearranged to suit your banjo, since
`20:50 35:80` and `35:50 20:80` give the same ratio. The original listed such rearrangements
separately and could miss some trains; this version lists each distinct set once.

![Best gear train found](change.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Thread to cut | Imperial<br>*choices: Imperial (`i`), Metric (`m`)* | `units` |
| Thread pitch to cut | 21 tpi | `tpi` |
| Thread pitch to cut *(not always shown)* | 1 mm | `pmm` |
| Allowable thread pitch error | 0.01 % | `acc` |
| Lathe data: max pairs, leadscrew tpi, -1, gears | data in `CHANGE.DAT` | `data` |

## Example

With the starting values above:

```text
Thread to cut                      = 21.000 tpi
                                   = 1.2095 mm pitch

Effective leadscrew pitch 8 tpi
-------------------------------
Required ratio (leadscrew/spindle) = 0.380952
The leadscrew turns slower than the spindle.
No solutions with 1 gear pair.

Solutions with 2 gear pairs
Driver:driven     Ratio  Error %    Thread tpi
-------------  --------  ---------  ----------
20:35  30:45   0.380952  +0.00E+00     21.0000
20:30  40:70   0.380952  +0.00E+00     21.0000
20:35  40:60   0.380952  +0.00E+00     21.0000
20:35  50:75   0.380952  +0.00E+00     21.0000
20:35  60:90   0.380952  +0.00E+00     21.0000
20:45  60:70   0.380952  +0.00E+00     21.0000
20:60  80:70   0.380952  +0.00E+00     21.0000
20:70  100:75  0.380952  +0.00E+00     21.0000
25:35  40:75   0.380952  +0.00E+00     21.0000
25:70  80:75   0.380952  +0.00E+00     21.0000
30:35  40:90   0.380952  +0.00E+00     21.0000
30:45  40:70   0.380952  +0.00E+00     21.0000
30:70  80:90   0.380952  +0.00E+00     21.0000
40:70  50:75   0.380952  +0.00E+00     21.0000
40:70  60:90   0.380952  +0.00E+00     21.0000
```

## Running it

Choose it in the Windows program, or run `python change.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python change.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Some time ago I wrote a change gear program.  I don't use change gears and, as a result, a number of users were able to suggest changes and improvements that would make the program more useful.  Incorporating these changes led me to reconsider the program logic and completely rewrite the program to take advantage of their suggestions.

(For those of you who wish to see or use the old version, it's included in this archive with the name CHANGEX, not to be confused with CHANGE, the newly rewritten version.  Even if you don't intend to do anything with CHANGEX, you probably should read CHANGEX.TXT to understand the program logic.  Please note that CHANGEX.DAT and CHANGE.DAT are *not* interchangeable - the data file format has changed with the newer version.)

Let's say that we have four change gears set up to produce a required ratio of leadscrew motion to spindle motion.  In the notation of the program, such a ratio would be represented as:

```text
A:B - C:D
```

which denotes:

```text
spindle drives gear A
A drives B
B is keyed to C
C drives D
D drives the leadscrew
```

Thus the effective drive ratio:

```text
R = leadscrew rotations/spindle rotations = (A/B)*(C/D) = AC/BD
```

Note that only the driver-driven association is important.  The configuration:

```text
A:D - C:B
```

leads to the same R = AC/BD.  Placement of the pairs on the banjo doesn't affect the ratio (although it may help to solve interference problems determined by the lathe/banjo geometry).

```text
C:D - A:B               R = AC/BD
C:B - A:D               R = AC/BD
```

The old program, CHANGEX, was reporting each of these geometric variants as a separate solution.  This produced a lot of redundant output.  I thought of another way of arranging the logic that automatically eliminates these redundant cases.

The old version kept increasing the number of gear pairs in the chain until it found a satisfactory solution, then quit without examining any higher number of pairs.  Users expressed a wish to be able to determine how many pairs to examine so they might see if, with a greater number of pairs, they might get a more accurate ratio.  With the new logic, this was easy to implement and the user can now set (in CHANGE.DAT) the maximum number of pairs to explore.

Of course, setting this value to a large number will increase execution time exponentially - be prepared to demonstrate some patience if you want to explore this feature.  For conventional users, the recommendation is to start out with a maximum of two pairs and see if you get a satisfactory solution. If not, increase to three and rerun, then four, etc..  (Chances are, you can't fit more than four pairs on your banjo, anyway).  Because of the possibly long run times with larger values, the program checks for a keypress on each iteration. If your patience is exhausted, bang on the keyboard and the program will abort, leaving a message indicating your action in the output file so that you'll know that the data there is not complete.

The program has checks to ensure that no gear in the input list is used twice in a given gear train.  That only makes sense.  If you have two (or more) gears with the same number of teeth, enter them *all* in the data list, so the program will recognize them as separate gears and use multiples in a train if that provides a solution.

I had hoped to implement a scheme that would sort the output with all the zero error solutions first, then the non-zero error solutions.  That turns out to be a task better accomplished with a post-processor, which hasn't yet been written.  To get a list of zero error solutions (if any exist for your data), simply set the "Allowable thread pitch accuracy" input to zero.
