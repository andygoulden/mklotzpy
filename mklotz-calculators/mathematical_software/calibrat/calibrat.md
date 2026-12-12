# Calibrate a linear scale

Best straight line through calibration points, with conversion table.

Calibrate anything with a linear scale, such as a thermometer, dial or home-made gauge, from a few known points. List pairs of *true value, measured value*
and the best straight line through them is found. A table then converts readings to true values and the other way round.

Two points are enough to fix a line, but use more: they average out reading errors and show whether the scale really is linear.

## How it works

An ordinary least-squares fit to `measured = A × true + B`, so `true = (measured - B) / A`.

![Calibration](calibrat.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Table starts at | 0 | `start` |
| Table ends at | 100 | `stop` |
| Table increment | 10 | `step` |
| True value, measured value | data in `CALIBRAT.DAT` | `data` |

## Example

With the starting values above:

```text
Data pairs = 3
Slope A    = 1.000000
Offset B   = 1.666667
measured = 1 × true + 1.66667

How well the line fits
    True  Measured      Line    Error
--------  --------  --------  -------
  0.0000    2.0000    1.6667   0.3333
 50.0000   51.0000   51.6667  -0.6667
100.0000  102.0000  101.6667   0.3333

Calibration table
   Value  If measured, true is  If true, measured is
--------  --------------------  --------------------
  0.0000               -1.6667                1.6667
 10.0000                8.3333               11.6667
 20.0000               18.3333               21.6667
 30.0000               28.3333               31.6667
 40.0000               38.3333               41.6667
 50.0000               48.3333               51.6667
 60.0000               58.3333               61.6667
 70.0000               68.3333               71.6667
 80.0000               78.3333               81.6667
 90.0000               88.3333               91.6667
100.0000               98.3333              101.6667
```

## Running it

Choose it in the Windows program, or run `python calibrat.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python calibrat.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

If you tinker long enough, eventually you'll find yourself faced with the prospect of calibrating a linear scale.  Let's say you acquire a Celsius thermometer of unknown provenance and want to calibrate it.  You stick it in ice water and it reads 2 deg.  In boiling water, it reads 102.

I don't need any fancy math, he says.  The damn thing reads 2 deg high.  Well, mathophobe, just keep reading.

Calibration of a linear scale involves a simple equation:

```text
y = A*x + B
```

here y is the measured value (2 or 102 in our example) and x is the "truth" value (0 and 100 in our case).  A and B are tbd constants that specify the linear relationship between truth and what's measured.  If we substitute our observations we get two equations in A and B

```text
102 = A*100 + B
  2 = A*0 + B
```

Two equations, two unknowns.  Piece of cake.  Solve them and we find:

```text
A = 1
B = 2
```

so our calibration equation is:

```text
y = x + 2
```

or:

```text
x = y - 2
```

Just like you said, the math shows that the damn thing reads two degrees high.

But, you're smart enough to realize that basing a calibration on just two points is a bit iffy so you take it to your friend's lab and he sticks it in a precise, calibrated oven set to 50 deg.  Your thermometer reads 51 deg (!) What do you do now?

Can't use the procedure above.  Now you've got three equations in two unknowns. What the mathematicians call an "overdetermined system".

One of the most famous and prolific mathematicians, Karl Gauss, worked this problem.  His genius was to develop a procedure to minimize the square of the error, known unsurprisingly as the "least squares" solution.  I'm not going to try to explain it to you - it's in any decent math textbook.  Suffice it to say that it's what we need when we have a number of checkpoints on a linear scale and want the best fit straight line to that data.  It's what this program does.

The default case in the data file already contains the data I described.  When we run it, we get a program output that looks like:

---

### Calibrate a linear scale

3 data pairs read

Calibration Equations:

```text
x=truth value, y=measured value
y = A*x + B  or x = (y-B)/A
A = 1.000000
B = 1.666667
```

Using a B of 1.666667 "smears" the offset over the whole data interval in an optimum, least squares way.

The program also asks if we want a calibration table for our thermometer.

```text
Do you want to construct a calibration table [Y]/N ?
Table starting truth value [0] ?
Table ending truth value [100] ? 102
Table increment [34] ? 51

Your data is on: CALIBRAT.OUT

and produces:

Calibration Table

First entry is measured, second is truth value

0.000000 <=> -1.666667
50.000000 <=> 48.333333
100.000000 <=> 98.333333

First entry is truth, second is measured value

0.000000 <=> 1.666667
50.000000 <=> 51.666667
100.000000 <=> 101.666667
```

Note that one effect of distributing the error in an optimal fashion means that the calibration doesn't exactly reproduce our observed data.  When truth is 100, the calibrated value is 101.666667, not the 102 we observed.  The best fit, least squares line doesn't necessarily pass through *any* of the data points.  What it does is minimize the error between the best fit and the data over *all* the points.

Of course, if you're smart, you'll calibrate using a number of check points along the scale.  If your instrument is really linear, the calibration equation will get better and better as you give it more data.  If your instrument is non-linear, no amount of linear calibration will ever set things right.  (Email me about calibrating instruments with *known* non-linear responses that can be modelled mathematically.)

The program can accommodate 400 data pairs.  If you have the patience to take more than that number, let me know and I'll expand it.

mklotz@alum.mit.edu

PS:  If you only have two data pairs and you're too lazy to solve the simultaneous equations, the least squares approach used in this program will still give you the correct answer.  Try it by commenting out the 50,51 entry in the default data file.
