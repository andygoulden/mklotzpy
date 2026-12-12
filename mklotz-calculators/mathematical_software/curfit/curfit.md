# Curve fitting

Fit a polynomial, logarithmic, exponential or power curve to data.

Fit a curve to your own measurements. List pairs of `x, y` in the data block and choose one of four types of curve:

* polynomial: `Y = A0 + A1 X + A2 X² + A3 X³ + ...`
* logarithmic: `Y = A + B ln(X)`
* exponential: `Y = A exp(B X)`
* power: `Y = A X^B`

A summary shows the error at each point and how good the fit is. `R²` is close to 1 for a good fit. Use the lowest order of polynomial that does the job, because a high order can wiggle wildly between
your points.

## How it works

Ordinary least squares. The exponential and power curves are fitted to the logarithms of the data, as in the original, but the quality figures here are all measured on `Y` itself.

![Data and fitted curve](curfit.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Type of fit | Polynomial<br>*choices: Polynomial (`poly`), Logarithmic (`log`), Exponential (`exp`), Power (`pow`)* | `kind` |
| Order of polynomial | 3 | `deg` |
| Data: x, y | data in `CURFIT.DAT` | `data` |

## Example

With the starting values above:

```text
Best fit                     = Y = 4 + 3 X + 2 X² + 1 X³
A0                           = 4
A1                           = 3
A2                           = 2
A3                           = 1
R² (1 is a perfect fit)      = 1.000000
Adjusted for number of terms = 1.000000
Largest error                = 0

Data and fitted curve
No  x   y     Fitted y  Error  Error %
--  --  ----  --------  -----  -------
 1  0   4     4         0      0.000
 2  1   10    10        0      0.000
 3  2   26    26        0      0.000
 4  3   58    58        0      0.000
 5  4   112   112       0      0.000
 6  5   194   194       0      0.000
 7  6   310   310       0      0.000
 8  7   466   466       0      0.000
 9  8   668   668       0      0.000
10  9   922   922       0      0.000
11  10  1234  1234      0      0.000
12  11  1610  1610      0      0.000
13  12  2056  2056      0      0.000
14  13  2578  2578      0      0.000
15  14  3182  3182      0      0.000
16  15  3874  3874      0      0.000
17  16  4660  4660      0      0.000
18  17  5546  5546      0      0.000
19  18  6538  6538      0      0.000
20  19  7642  7642      0      0.000
```

## Running it

Choose it in the Windows program, or run `python curfit.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python curfit.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

This is a handy tool to calculate various types of curve fits to a set of bivarate data.  Enter data pairs into the data file in the form:

x,y

where:

```text
x = independent variable
y = dependent variable
```

and then run the program.  You may choose from four types of fits.

```text
polynomial  fit: Y = A0 + A1*X + A2*X^2 + A3*X^3 + ...
logarithmic fit: Y = A + B * ln(X)
exponential fit: Y = A * exp (B * X)
power       fit: Y = A * X^B
```

The program will then provide the best least squares estimate of the parameters (A,B) needed to fit the curve.  A summary showing the error of the fit at each value of x is printed as is the correlation coefficient, a measure of how good the fit is.

Use care.  The program does not check for obvious idiocies, e.g., logarithmic fits to data that is \<= zero will cause crashes.
