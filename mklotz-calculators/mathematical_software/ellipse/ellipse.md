# Ellipse

Perimeter, area and foci of an ellipse.

The perimeter of an ellipse has no simple formula. This gives an exact figure and shows how close some well-known approximations come, along with the area, eccentricity and
foci.

## How it works

The exact perimeter is `4 a E(e)`, where `E` is the complete elliptic integral of the second kind, worked out here by the arithmetic-geometric mean. The approximations are:

* root mean square: `2 PI sqrt((a² + b²) / 2)`, which can be several percent out
* Ramanujan's first: `PI (3(a + b) - sqrt((3a + b)(a + 3b)))`
* Ramanujan's second: `PI (a + b) (1 + 3x² / (10 + sqrt(4 - 3x²)))`, where `x = (a - b) / (a + b)`

![Ellipse](ellipse.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Semi-major axis | 10 | `a` |
| Semi-minor axis | 3 | `b` |

## Example

With the starting values above:

```text
Perimeter            = 43.8591
Area                 = 94.2478
Eccentricity         = 0.9539
Flattening           = 0.7000
Centre to each focus = 9.5394

Approximations to the perimeter
Approximation     Perimeter    Error %
----------------  ---------  ---------
Root mean square    46.3851  -5.759258
Ramanujan 1         43.8567   0.005397
Ramanujan 2         43.8591   0.000007
```

## Running it

Choose it in the Windows program, or run `python ellipse.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ellipse.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Most regular geometric figures have simple rational expressions for their perimeters, e.g. 2\*(l+w) for a rectangle or 2\*pi\*r for a circle.  Unfortunately, this is not true for an ellipse.  The perimeter of an ellipse is found using a complete elliptical integral of the second kind.  Typically this involves looking up values in tables of this integral and then laboriously interpolating to get accurate values.

In this program, a high accuracy (2E-8) approximation to this integral is implemented to find the perimeter.  This value is then used as a reference to test the accuracy of several algebraic approximations to the perimeter.

The rms approximation to the perimeter, P, is found in many math handbooks and is given by:

```text
P = 2*PI*sqrt(0.5*(a*a+b*b))
```

Not particularly accurate, it's error (relative to the elliptic integral reference value) can be as high as 5%.

Ramanujuan, the genius Indiam mathematician, derived a much better algebraic approximation given by:

```text
P = PI*(3.*(a+b)-sqrt((3.*a+b)*(a+3.*b)))
```

which is listed as the "Ramanujuan1" approximation in the program output.

Ultimately, he derived an even better, though slightly more complicated, rational approximation given by:

```text
P = PI*(a+b)*(1+3*x*x/(10+sqrt(4-3*x*x)))
```

where x is given by:

```text
x=(a-b)/(a+b)
```

and a and b are the semi-major and semi-minor axes of the ellipse, respectively.
