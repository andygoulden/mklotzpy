# Simultaneous equations

Solve up to 50 linear equations in as many unknowns.

Solve a set of simultaneous linear equations, such as `x + y = 3` and `x - y = 1`.

Write each equation with its unknowns in the same order. The first line of the data says how many unknowns there are. Then each line holds one equation's coefficients and its constant, separated by commas. If an unknown does not appear in an equation, enter zero for it.

So `3y - 2z + 7.5w = 34.25` with unknowns x, y, z and w is entered as `0, 3, -2, 7.5, 34.25`.

You need as many *independent* equations as there are unknowns: `x + y = 3` and `2x + 2y = 6` are really the same equation.

## How it works

Gaussian elimination with exact fractions, so there are no rounding errors to worry about.

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of unknowns, then one equation per line | data in `SIMUL.DAT` | `data` |

## Example

With the starting values above:

```text
x1          = 1.500000
x2          = 2.500000
x3          = 3.500000
x4          = 4.500000

Equations
---------
+3·x2 -2·x3 +7.5·x4 = 34.25
+4.25·x1 +5·x2 +6·x3 +3·x4 = 53.375
+1·x1 +3.75·x2 +5·x3 +7·x4 = 59.875
+4·x1 -3·x2 +2.5·x3 +5·x4 = 29.75
Determinant = -1435.2031
```

## Running it

Choose it in the Windows program, or run `python simul.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python simul.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

I needed to solve some simultaneous (linear) equations and realized I'd never ported my ancient Fortran routine to C.  I did and this is the result.

We'll assume that your unknowns are labeled xi (i=1,2,3,...,N). If you have N unknowns you must have N *independent* equations.  Note that:

```text
x + y = 3
2*x + 2*y = 6
```

are not independent equations since the second can be formed from the first by multiplying both sides by two.  An independent equation (such as x - y = 1) is needed before a solution can be found.

Arrange your equations in the standard canonical form, e.g.:

```text
0    * x1 + 3    * x2 - 2   * x3 + 7.5 * x4 = 34.25
4.25 * x1 + 5    * x2 + 6   * x3 + 3   * x4 = 53.375
1    * x1 + 3.75 * x2 + 5   * x3 + 7   * x4 = 59.875
4    * x1 - 3    * x2 + 2.5 * x3 + 5   * x4 = 29.75
```

Then the entries for the data file are formed very simply:

```text
0    , 3    ,-2    , 7.5 , 34.25
4.25 , 5    , 6    , 3   , 53.375
1    , 3.75 , 5    , 7   , 59.875
4    ,-3    , 2.5  , 5   , 29.75
```

Each line must consist of N coefficients separated by commas and followed by a constant term.  Note that if a given unknown does not occur in an equation (e.g., x1 does not occur in the first equation), a zero entry must still be made in the data file.

The program uses the Gauss-Jordan technique to solve the system of equations. If a solution is found, it is printed to the screen.  Some input checking is done but no attempt is made to find all the errors a resourceful idiot could introduce.  The program currently handles a maximum of fifty variables but that could probably be extended if someone really has a problem bigger than that.
