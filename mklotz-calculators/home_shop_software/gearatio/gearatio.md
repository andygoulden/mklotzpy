# Gear ratio from available gears

Find which of the gears you own give a required ratio.

Which of the gears *you already have* will give a wanted ratio? List your gears in the data block,
then set the ratio, how close it must be and how many pairs you are prepared to use.

Start with one pair. If nothing suits, try two, then three; the time taken goes up steeply.

## How it works

Every combination of the gears in the list is tried, using each gear only once. A train is written
`driver:driven - driver:driven`, and its ratio is the product of the drivers divided by the product of the
driven gears.

![Best train](gearatio.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Required ratio | 0.5 | `ratio` |
| Allowable ratio error | 0.01 % | `err` |
| Maximum gear pairs to examine | 1 | `pairs` |
| Gears available (teeth) | data in `GEARATIO.DAT` | `data` |

## Example

With the starting values above:

```text
Gears available              = 11
Required ratio               = 0.500000
Solutions found              = 3
Best gears (driver : driven) = 24:48
Ratio they give              = 0.500000
Error                        = 0.000000 %

1 pair of gears
Gears     Ratio  Error %
-----  --------  ---------
24:48  0.500000  +0.000000
28:56  0.500000  +0.000000
32:64  0.500000  +0.000000
```

## Running it

Choose it in the Windows program, or run `python gearatio.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gearatio.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Lots of people manage to acquire or scrounge a set of gears - many have them by virtue of the change gears for threading on their lathes.

Wouldn't it be nice to have a program to figure out which of these gears to use to obtain some step-up/down ratio for a project?  That's what this program does for you.

The calculation is closely related to that used in CHANGE and its variants - which, no surprise, compute required gear sets for various threading ratios on a lathe.  I adopted the code used there for this stand-alone program.

You enter the available gears in the data file and then specify as input:

```text
the required ratio
how accurately you want that ratio matched
how many gear pairs to examine
```

and it does its job.  The more pairs you choose to examine, the longer it takes (a bailout option is supplied if you become impatient).  Start by examining one pair.  If you don't get your desired ratio within the specified accuracy, increment the number of pairs to be examined in steps of one.
